# Devirtualized pseudocode — chain driver_1403e95a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e95a6` |
| seed | `0x7302f04caa630c11` |
| insns_emulated | `3975` |
| expected_insns | `2577` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceef0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1330 |
| raw mem_writes | 6197 |
| stmts after lifting | 2557 |
| constant-only writes before fold | 1370 |
| constant-only writes after fold  | 1370 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 862 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceef2
```

## CSE common sub-expressions

```
    t1 = (v3528 * v3468)
    t2 = (v3534 & v3530)
    t3 = (v3543 & v3545)
    t4 = (v3561 >> 0x23)
    t5 = zext<?>(v3578)
    t6 = (v3579 << 0x23)
    t7 = (v3547 - v2954)
    t8 = (v3594 + v3587)
    t9 = (v3602 - v3524)
   t10 = (v4147 & v4138)
   t11 = zext<?>(v4177)
   t12 = (v4178 << 0x23)
   t13 = (v4155 - v4083)
   t14 = (v4193 + v4186)
   t15 = (v5342 * v3468)
   t16 = (v5350 ^ v5348)
   t17 = (v5354 * v5348)
   t18 = (v5365 >> 0x3c)
   t19 = (v5374 >> 0x20)
   t20 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t21 = (v5383 ^ v5361)
   t22 = (v5400 * v5348)
   t23 = (v5413 ^ v5411)
   t24 = (v5417 * v5411)
   t25 = (v5428 >> 0x3c)
   t26 = (v5437 >> 0x20)
   t27 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t28 = (v5446 ^ v5424)
   t29 = (v5453 * v5411)
   t30 = (v5407 ^ v5460)
   t31 = concat(0x0, ((v5494 == 1) ? 0x1 : 0x0))
   t32 = (v5500 ^ v5498)
   t33 = (v5513 * v5498)
   t34 = (v5524 >> 0x3c)
   t35 = (v5533 >> 0x20)
   t36 = (v5535 >> (zext<64>(extract<7:0>(v5526)) & 0x3f))
   t37 = (v5542 ^ v5520)
   t38 = (v5549 * v5498)
   t39 = (v5556 ^ v5477)
   t40 = concat(0x0, ((v5593 == 1) ? 0x1 : 0x0))
   t41 = (v5599 ^ v5597)
   t42 = (v5601 * v5597)
   t43 = (v5612 >> 0x3c)
   t44 = (v5621 >> 0x20)
   t45 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
   t46 = zext<?>(v5648)
   t47 = (v5630 ^ v5608)
   t48 = (v5663 * v5597)
   t49 = (v5670 ^ v5477)
   t50 = concat(0x0, ((v5689 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5704)
   t52 = (v5705 * v5392)
   t53 = (v5720 + v5712)
   t54 = (v5728 - v5466)
   t55 = (v5744 + v5736)
   t56 = (v5968 ^ v5964)
   t57 = (v5970 * v5964)
   t58 = (v5981 >> 0x3c)
   t59 = (v5990 >> 0x20)
   t60 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t61 = (v6008 ^ v6006)
   t62 = (v6010 * v6006)
   t63 = (v6021 >> 0x3c)
   t64 = (v6030 >> 0x20)
   t65 = (v6032 >> (zext<64>(extract<7:0>(v6023)) & 0x3f))
   t66 = (v5999 ^ v5977)
   t67 = (v6039 ^ v6017)
   t68 = (v6053 * v6006)
   t69 = (v6046 * v5964)
   t70 = (v6064 ^ v6060)
   t71 = (v6075 + v6068)
   t72 = (v6087 ^ v6085)
   t73 = (v6089 * v6085)
   t74 = (v6100 >> 0x3c)
   t75 = (v6109 >> 0x20)
   t76 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
   t77 = (v6118 ^ v6096)
   t78 = (v6125 * v6085)
   t79 = (v6132 ^ v6060)
   t80 = (v6143 ^ v6136)
   t81 = (v6154 ^ v6152)
   t82 = (v6156 * v6152)
   t83 = (v6167 >> 0x3c)
   t84 = (v6176 >> 0x20)
   t85 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
   t86 = (v6185 ^ v6163)
   t87 = (v6192 * v6152)
   t88 = (v6199 ^ v6060)
   t89 = (v6210 ^ v6203)
   t90 = (v6212 | v6145)
   t91 = concat(0x0, ((v6231 == 1) ? 0x1 : 0x0))
   t92 = (v6237 ^ v6235)
   t93 = (v6239 * v6235)
   t94 = (v6250 >> 0x3c)
   t95 = (v6259 >> 0x20)
   t96 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
   t97 = (v6268 ^ v6246)
   t98 = (v6275 * v6235)
   t99 = (v6282 ^ v6060)
  t100 = concat(0x0, ((v6301 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6307)
  t102 = (v6332 ^ v6328)
  t103 = (v6334 * v6328)
  t104 = (v6345 >> 0x3c)
  t105 = (v6354 >> 0x20)
  t106 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
  t107 = (v6363 ^ v6341)
  t108 = (v6379 ^ v6377)
  t109 = (v6381 * v6377)
  t110 = (v6392 >> 0x3c)
  t111 = (v6401 >> 0x20)
  t112 = (v6403 >> (zext<64>(extract<7:0>(v6394)) & 0x3f))
  t113 = (v6370 * v6328)
  t114 = (v6410 ^ v6388)
  t115 = (v6421 * v6377)
  t116 = (v6428 ^ v6417)
  t117 = (v6441 ^ v6439)
  t118 = (v6443 * v6439)
  t119 = (v6454 >> 0x3c)
  t120 = (v6463 >> 0x20)
  t121 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
  t122 = (v6479 ^ v6432)
  t123 = (v6472 ^ v6450)
  t124 = (v6488 * v6439)
  t125 = (v6495 ^ v6417)
  t126 = (v6506 ^ v6499)
  t127 = (v6508 | v6481)
  t128 = (v6524 ^ v6522)
  t129 = (v6526 * v6522)
  t130 = (v6537 >> 0x3c)
  t131 = (v6546 >> 0x20)
  t132 = (v6548 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
  t133 = (v6555 ^ v6533)
  t134 = (v6562 * v6522)
  t135 = (v6569 ^ v6417)
  t136 = (v6580 ^ v6573)
  t137 = (v6077 * v6315)
  t138 = (v6606 - v6589)
  t139 = (v6582 | v6515)
  t140 = concat(0x0, ((v6638 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6644)
  t142 = (v6667 ^ v6665)
  t143 = (v6669 * v6665)
  t144 = (v6680 >> 0x3c)
  t145 = (v6689 >> 0x20)
  t146 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
  t147 = (v6698 ^ v6676)
  t148 = (v6705 * v6665)
  t149 = (v6712 ^ v6417)
  t150 = (v6629 + v6589)
  t151 = (v6742 - v6734)
  t152 = (v6752 + v6744)
  t153 = (v6764 ^ v6762)
  t154 = (v6766 * v6762)
  t155 = (v6777 >> 0x3c)
  t156 = (v6786 >> 0x20)
  t157 = (v6788 >> (zext<64>(extract<7:0>(v6779)) & 0x3f))
  t158 = (v6754 * v6652)
  t159 = (v6802 + v6734)
  t160 = (v6795 ^ v6773)
  t161 = (v6814 * v6762)
  t162 = (v6827 ^ v6825)
  t163 = (v6829 * v6825)
  t164 = (v6840 >> 0x3c)
  t165 = (v6849 >> 0x20)
  t166 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
  t167 = (v6858 ^ v6836)
  t168 = (v6865 * v6825)
  t169 = (v6872 ^ v6821)
  t170 = (v6885 ^ v6883)
  t171 = (v6887 * v6883)
  t172 = (v6898 >> 0x3c)
  t173 = (v6907 >> 0x20)
  t174 = (v6909 >> (zext<64>(extract<7:0>(v6900)) & 0x3f))
  t175 = (v6923 ^ v6876)
  t176 = (v6916 ^ v6894)
  t177 = (v6932 * v6883)
  t178 = (v6939 ^ v6821)
  t179 = (v6952 ^ v6950)
  t180 = (v6954 * v6950)
  t181 = (v6965 >> 0x3c)
  t182 = (v6974 >> 0x20)
  t183 = (v6976 >> (zext<64>(extract<7:0>(v6967)) & 0x3f))
  t184 = (v6990 ^ v6943)
  t185 = (v6992 | v6925)
  t186 = (v6983 ^ v6961)
  t187 = (v7006 * v6950)
  t188 = (v7013 ^ v6821)
  t189 = (v7024 ^ v7017)
  t190 = (v7044 - v6806)
  t191 = (v7026 | v6999)
  t192 = concat(0x624925f090a44d, (0x1 | ((v7076 == 1) ? 0x1 : 0x0)))
  t193 = zext<?>(v7421)
  t194 = zext<?>(v7424)
  t195 = (v7494 - v6806)
  t196 = (v7501 - v7067)
  t197 = (v7517 + v7509)
  t198 = (v7519 * v7432)
  t199 = (v7067 + v7784)
  t200 = (v7799 + v6806)
  t201 = (v7809 - v7801)
  t202 = (v7890 ^ v7888)
  t203 = (v7892 * v7888)
  t204 = (v7903 >> 0x3c)
  t205 = (v7912 >> 0x20)
  t206 = (v7914 >> (zext<64>(extract<7:0>(v7905)) & 0x3f))
  t207 = (v7921 ^ v7899)
  t208 = (v7928 * v7888)
  t209 = (v7935 ^ v5477)
  t210 = (v7939 - v6806)
  t211 = (v7946 - v7067)
  t212 = (v7954 - v7784)
  t213 = (v7978 + v7970)
  t214 = (v7801 + v3390)
  t215 = (v8018 - v8016)
  t216 = (v8030 * v8020)
  t217 = (v8016 + v8032)
  t218 = (v8038 - v8036)
  t219 = (v8032 + v8050)
  t220 = -(v8054)
  t221 = (v8064 - v8016)
  t222 = (v8080 * v8028)
  t223 = (v8086 + v8082)
  t224 = (v8082 - v8096)
  t225 = (v8130 + v8111)
  t226 = (v8132 * v8140)
  t227 = (v8140 | v7054)
  t228 = (v8020 - v8054)
  t229 = (v8172 * v8157)
  t230 = (v8072 - v8174)
  t231 = (v8178 * v8186)
  t232 = (v8164 - v8174)
  t233 = (v8194 - v8188)
  t234 = (v8210 - v8016)
  t235 = (v8212 + v8220)
  t236 = (v8230 - v8054)
  t237 = (v8240 + v8036)
  t238 = (v8232 - v8174)
  t239 = (v8242 + v8174)
  t240 = (v8272 - v8192)
  t241 = (v8258 + v8192)
  t242 = (v8318 + v8008)
  t243 = (v8320 + 0x1f92b)
  t244 = (v8382 - v8375)
  t245 = (v8392 + v8384)
  t246 = (v8402 | v8028)
  t247 = (v8409 | v8157)
  t248 = (v8416 | v8186)
  t249 = (v8423 * v8394)
  t250 = (v8443 - v8430)
  t251 = (v8459 + v8451)
  t252 = (v8430 + v8375)
  t253 = (v8477 + v8469)
  t254 = (v8647 ^ v8643)
  t255 = (v8649 * v8643)
  t256 = (v8660 >> 0x3c)
  t257 = (v8669 >> 0x20)
  t258 = (v8671 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
  t259 = zext<?>(v8685)
  t260 = (v8645 ^ v8693)
  t261 = (v8695 * v8693)
  t262 = (v8706 >> 0x3c)
  t263 = (v8715 >> 0x20)
  t264 = (v8717 >> (zext<64>(extract<7:0>(v8708)) & 0x3f))
  t265 = zext<?>(v8731)
  t266 = zext<?>(v8736)
  t267 = zext<?>(v8744)
  t268 = zext<?>(v8749)
  t269 = concat(extract<63:8>(v8757), (extract<7:0>(v8749) ^ 0xe3))
  t270 = concat(extract<63:8>(v8757), ((extract<7:0>(v8749) ^ 0xe3) + 0x5d))
  t271 = concat(extract<63:8>(v8804), (extract<7:0>(v8749) ^ 0x19))
  t272 = concat(extract<63:8>(v8804), ((extract<7:0>(v8749) ^ 0x19) + 0xb9))
  t273 = concat(extract<63:8>(v8750), (extract<7:0>(v8749) ^ 0xd7))
  t274 = concat(extract<63:8>(v8750), ((extract<7:0>(v8749) ^ 0xd7) + 0x6f))
  t275 = zext<?>(v8856)
  t276 = concat(extract<63:8>(v8837), (extract<7:0>(v8749) ^ 0x1b))
  t277 = concat(extract<63:8>(v8837), ((extract<7:0>(v8749) ^ 0x1b) + 0xcf))
  t278 = zext<?>(v8926)
  t279 = zext<?>(v8931)
  t280 = zext<?>(v8954)
  t281 = (v9057 - v9047)
  t282 = (v9067 + v9059)
  t283 = (v9137 * v9139)
  t284 = (v9145 - v8892)
  t285 = (v9147 + v9155)
  t286 = (v9139 * v9157)
  t287 = (v8892 + v9165)
  t288 = -(v9169)
  t289 = (v9179 + v9155)
  t290 = (v9165 + v9195)
  t291 = (v9157 - v9199)
  t292 = (v8157 * v9207)
  t293 = (v8901 - v9169)
  t294 = (v9219 - v9195)
  t295 = (v9227 - v9215)
  t296 = (v9243 + v9235)
  t297 = (v9245 * v9253)
  t298 = (v9207 - v9215)
  t299 = (v9259 - v9255)
  t300 = (v8883 - v9169)
  t301 = (v9279 - v9195)
  t302 = (v9287 - v9215)
  t303 = (v9295 - v9255)
  t304 = (v9319 + v9311)
  t305 = (v9195 + v9169)
  t306 = (v9329 + v9215)
  t307 = (v9337 + v9255)
  t308 = (v9361 + v9353)
  t309 = (v9394 - v9396)
  t310 = (v9408 + v9396)
  t311 = (v9420 - v9412)
  t312 = (v9412 + v3390)
  t313 = (v9438 + v9430)
  t314 = (v9471 - v9473)
  t315 = (v9483 + v9475)
  t316 = (v9475 - v9493)
  t317 = (v9505 + v9497)
  t318 = (v9507 * v9253)
  t319 = (v9497 - v9515)
  t320 = (v9527 + v9519)
  t321 = (v9553 + v9551)
  t322 = (v9141 + v3455)
  t323 = (v9567 + v8096)
  t324 = (v9575 + v9473)
  t325 = (v9583 + v9493)
  t326 = (v9591 + v9515)
  t327 = (v9623 + v9615)
  t328 = (v9625 + v8328)
  t329 = (v9797 * v9795)
  t330 = (v9803 >> 0x20)
  t331 = (v9812 >> 0x3c)
  t332 = (v9805 >> (zext<64>(extract<7:0>(v9814)) & 0x3f))
  t333 = (v9821 ^ v9799)
  t334 = (v9828 * v9795)
  t335 = (v9835 ^ v9793)
  t336 = (v9846 * v9839)
  t337 = (v9852 ^ v9793)
  t338 = (v9854 ^ v9848)
  t339 = (v9868 * v9839)
  t340 = (v9874 ^ v9870)
  t341 = (v9883 * v9839)
  t342 = (v9889 - v9885)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v3403)
  t428 = extract<55:48>(v3403)
  t429 = extract<47:40>(v3403)
  t430 = extract<39:32>(v3403)
  t431 = extract<31:24>(v3403)
  t432 = extract<23:16>(v3403)
  t433 = extract<15:8>(v3403)
  t434 = extract<63:56>(v3416)
  t435 = extract<55:48>(v3416)
  t436 = extract<47:40>(v3416)
  t437 = extract<39:32>(v3416)
  t438 = extract<31:24>(v3416)
  t439 = extract<23:16>(v3416)
  t440 = extract<15:8>(v3416)
  t441 = extract<63:56>(v3429)
  t442 = extract<55:48>(v3429)
  t443 = extract<47:40>(v3429)
  t444 = extract<39:32>(v3429)
  t445 = extract<31:24>(v3429)
  t446 = extract<23:16>(v3429)
  t447 = extract<15:8>(v3429)
  t448 = extract<63:56>(v3442)
  t449 = extract<55:48>(v3442)
  t450 = extract<47:40>(v3442)
  t451 = extract<39:32>(v3442)
  t452 = extract<31:24>(v3442)
  t453 = extract<23:16>(v3442)
  t454 = extract<15:8>(v3442)
  t455 = extract<63:56>(v3468)
  t456 = extract<55:48>(v3468)
  t457 = extract<47:40>(v3468)
  t458 = extract<39:32>(v3468)
  t459 = extract<31:24>(v3468)
  t460 = extract<23:16>(v3468)
  t461 = extract<15:8>(v3468)
  t462 = extract<63:56>(v3481)
  t463 = extract<55:48>(v3481)
  t464 = extract<47:40>(v3481)
  t465 = extract<39:32>(v3481)
  t466 = extract<31:24>(v3481)
  t467 = extract<23:16>(v3481)
  t468 = extract<15:8>(v3481)
  t469 = extract<63:56>(v3494)
  t470 = extract<55:48>(v3494)
  t471 = extract<47:40>(v3494)
  t472 = extract<39:32>(v3494)
  t473 = extract<31:24>(v3494)
  t474 = extract<23:16>(v3494)
  t475 = extract<15:8>(v3494)
  t476 = extract<63:56>(v3507)
  t477 = extract<55:48>(v3507)
  t478 = extract<47:40>(v3507)
  t479 = extract<39:32>(v3507)
  t480 = extract<31:24>(v3507)
  t481 = extract<23:16>(v3507)
  t482 = extract<15:8>(v3507)
  t483 = (v3547 - v3536)
  t484 = (extract<31:0>(v3563) + zext<?>(v3572))
  t485 = (extract<31:0>(v3563) + zext<?>(v4171))
  t486 = extract<63:56>(v4201)
  t487 = extract<55:48>(v4201)
  t488 = extract<47:40>(v4201)
  t489 = extract<39:32>(v4201)
  t490 = extract<31:24>(v4201)
  t491 = extract<23:16>(v4201)
  t492 = extract<15:8>(v4201)
  t493 = (v5470 - v5479)
  t494 = extract<63:56>(v5415)
  t495 = extract<55:48>(v5415)
  t496 = extract<47:40>(v5415)
  t497 = extract<39:32>(v5415)
  t498 = extract<31:24>(v5415)
  t499 = extract<23:16>(v5415)
  t500 = extract<15:8>(v5415)
  t501 = extract<63:56>(v5477)
  t502 = extract<55:48>(v5477)
  t503 = extract<47:40>(v5477)
  t504 = extract<39:32>(v5477)
  t505 = extract<31:24>(v5477)
  t506 = extract<23:16>(v5477)
  t507 = extract<15:8>(v5477)
  t508 = (v5560 - v5578)
  t509 = (extract<31:0>(v5595) & extract<31:0>(v5496))
  t510 = extract<31:24>(v5648)
  t511 = extract<23:16>(v5648)
  t512 = extract<15:8>(v5648)
  t513 = extract<7:0>(v5648)
  t514 = (v5674 - v5681)
  t515 = ((v5689 == 1) ? 0x1 : 0x0)
  t516 = extract<31:0>(v5693)
  t517 = (v5648 & extract<31:0>(v5693))
  t518 = (v6286 - v6293)
  t519 = (extract<31:0>(v6305) & extract<31:0>(v6233))
  t520 = extract<63:56>(v6308)
  t521 = extract<55:48>(v6308)
  t522 = extract<47:40>(v6308)
  t523 = extract<39:32>(v6308)
  t524 = extract<31:24>(v6307)
  t525 = extract<23:16>(v6307)
  t526 = extract<15:8>(v6307)
  t527 = (extract<31:0>(v6642) & 0x1)
  t528 = extract<63:56>(v6645)
  t529 = extract<55:48>(v6645)
  t530 = extract<47:40>(v6645)
  t531 = extract<39:32>(v6645)
  t532 = extract<31:24>(v6644)
  t533 = extract<23:16>(v6644)
  t534 = extract<15:8>(v6644)
  t535 = extract<63:56>(v6716)
  t536 = extract<55:48>(v6716)
  t537 = extract<47:40>(v6716)
  t538 = extract<39:32>(v6716)
  t539 = extract<31:24>(v6716)
  t540 = extract<23:16>(v6716)
  t541 = extract<15:8>(v6716)
  t542 = (0x1 | ((v7076 == 1) ? 0x1 : 0x0))
  t543 = zext<?>(v7420)
  t544 = (v7421 & 0x1)
  t545 = extract<63:56>(v7425)
  t546 = extract<55:48>(v7425)
  t547 = extract<47:40>(v7425)
  t548 = extract<39:32>(v7425)
  t549 = extract<31:24>(v7424)
  t550 = extract<23:16>(v7424)
  t551 = extract<15:8>(v7424)
  t552 = extract<63:56>(v8096)
  t553 = extract<55:48>(v8096)
  t554 = extract<47:40>(v8096)
  t555 = extract<39:32>(v8096)
  t556 = extract<31:24>(v8096)
  t557 = extract<23:16>(v8096)
  t558 = extract<15:8>(v8096)
  t559 = extract<63:56>(v8111)
  t560 = extract<55:48>(v8111)
  t561 = extract<47:40>(v8111)
  t562 = extract<39:32>(v8111)
  t563 = extract<31:24>(v8111)
  t564 = extract<23:16>(v8111)
  t565 = extract<15:8>(v8111)
  t566 = extract<63:56>(v8142)
  t567 = extract<55:48>(v8142)
  t568 = extract<47:40>(v8142)
  t569 = extract<39:32>(v8142)
  t570 = extract<31:24>(v8142)
  t571 = extract<23:16>(v8142)
  t572 = extract<15:8>(v8142)
  t573 = extract<63:56>(v8328)
  t574 = extract<55:48>(v8328)
  t575 = extract<47:40>(v8328)
  t576 = extract<39:32>(v8328)
  t577 = extract<31:24>(v8328)
  t578 = extract<23:16>(v8328)
  t579 = extract<15:8>(v8328)
  t580 = extract<63:56>(v8310)
  t581 = extract<55:48>(v8310)
  t582 = extract<47:40>(v8310)
  t583 = extract<39:32>(v8310)
  t584 = extract<31:24>(v8310)
  t585 = extract<23:16>(v8310)
  t586 = extract<15:8>(v8310)
  t587 = extract<63:56>(v8554)
  t588 = extract<55:48>(v8554)
  t589 = extract<47:40>(v8554)
  t590 = extract<39:32>(v8554)
  t591 = extract<31:24>(v8554)
  t592 = extract<23:16>(v8554)
  t593 = extract<15:8>(v8554)
  t594 = (extract<31:0>(v8656) ^ extract<31:0>(v8678))
  t595 = (0x1d5d6cb5 * v8685)
  t596 = (extract<31:0>(v8702) ^ extract<31:0>(v8724))
  t597 = (0x96a44b67 * v8736)
  t598 = (v8744 ^ v8731)
  t599 = extract<31:0>(v8846)
  t600 = ((extract<7:0>(v8749) ^ 0x1b) + 0xcf)
  t601 = zext<?>(v8925)
  t602 = (v8926 & 0x1f)
  t603 = (0xb68ad4c3 * v8931)
  t604 = extract<63:56>(v9095)
  t605 = extract<55:48>(v9095)
  t606 = extract<47:40>(v9095)
  t607 = extract<39:32>(v9095)
  t608 = extract<31:24>(v9095)
  t609 = extract<23:16>(v9095)
  t610 = extract<15:8>(v9095)
  t611 = extract<63:56>(v9118)
  t612 = extract<55:48>(v9118)
  t613 = extract<47:40>(v9118)
  t614 = extract<39:32>(v9118)
  t615 = extract<31:24>(v9118)
  t616 = extract<23:16>(v9118)
  t617 = extract<15:8>(v9118)
  t618 = extract<63:56>(v9375)
  t619 = extract<55:48>(v9375)
  t620 = extract<47:40>(v9375)
  t621 = extract<39:32>(v9375)
  t622 = extract<31:24>(v9375)
  t623 = extract<23:16>(v9375)
  t624 = extract<15:8>(v9375)
  t625 = extract<63:56>(v9452)
  t626 = extract<55:48>(v9452)
  t627 = extract<47:40>(v9452)
  t628 = extract<39:32>(v9452)
  t629 = extract<31:24>(v9452)
  t630 = extract<23:16>(v9452)
  t631 = extract<15:8>(v9452)
  t632 = extract<63:56>(v9689)
  t633 = extract<55:48>(v9689)
  t634 = extract<47:40>(v9689)
  t635 = extract<39:32>(v9689)
  t636 = extract<31:24>(v9689)
  t637 = extract<23:16>(v9689)
  t638 = extract<15:8>(v9689)
  t639 = extract<63:56>(v9721)
  t640 = extract<55:48>(v9721)
  t641 = extract<47:40>(v9721)
  t642 = extract<39:32>(v9721)
  t643 = extract<31:24>(v9721)
  t644 = extract<23:16>(v9721)
  t645 = extract<15:8>(v9721)
  t646 = extract<63:56>(v9719)
  t647 = extract<55:48>(v9719)
  t648 = extract<47:40>(v9719)
  t649 = extract<39:32>(v9719)
  t650 = extract<31:24>(v9719)
  t651 = extract<23:16>(v9719)
  t652 = extract<15:8>(v9719)
  t653 = extract<7:0>(v9885)
  t654 = (0x2 * extract<7:0>(v9885))
  t655 = (0x3 * extract<7:0>(v9885))
  t656 = (0x4 * extract<7:0>(v9885))
  t657 = (0x5 * extract<7:0>(v9885))
  t658 = (0x6 * extract<7:0>(v9885))
  t659 = (0x7 * extract<7:0>(v9885))
  t660 = (0x8 * extract<7:0>(v9885))
  t661 = (0x9 * extract<7:0>(v9885))
  t662 = (0xa * extract<7:0>(v9885))
  t663 = (0xb * extract<7:0>(v9885))
  t664 = (0xc * extract<7:0>(v9885))
  t665 = (0xd * extract<7:0>(v9885))
  t666 = (0xe * extract<7:0>(v9885))
  t667 = (0xf * extract<7:0>(v9885))
  t668 = (0x10 * extract<7:0>(v9885))
  t669 = (0x11 * extract<7:0>(v9885))
  t670 = (0x12 * extract<7:0>(v9885))
  t671 = (0x13 * extract<7:0>(v9885))
  t672 = (0x14 * extract<7:0>(v9885))
  t673 = (0x15 * extract<7:0>(v9885))
  t674 = (0x16 * extract<7:0>(v9885))
  t675 = (0x17 * extract<7:0>(v9885))
  t676 = (0x18 * extract<7:0>(v9885))
  t677 = (0x19 * extract<7:0>(v9885))
  t678 = (0x1a * extract<7:0>(v9885))
  t679 = (0x1b * extract<7:0>(v9885))
  t680 = (0x1c * extract<7:0>(v9885))
  t681 = (0x1d * extract<7:0>(v9885))
  t682 = (0x1e * extract<7:0>(v9885))
  t683 = (0x1f * extract<7:0>(v9885))
  t684 = (0x20 * extract<7:0>(v9885))
  t685 = (0x21 * extract<7:0>(v9885))
  t686 = (0x22 * extract<7:0>(v9885))
  t687 = (0x23 * extract<7:0>(v9885))
  t688 = (0x24 * extract<7:0>(v9885))
  t689 = (0x25 * extract<7:0>(v9885))
  t690 = (0x26 * extract<7:0>(v9885))
  t691 = (0x27 * extract<7:0>(v9885))
  t692 = (0x28 * extract<7:0>(v9885))
  t693 = (0x29 * extract<7:0>(v9885))
  t694 = (0x2a * extract<7:0>(v9885))
  t695 = (0x2b * extract<7:0>(v9885))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14121adcd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14072130c: mov rbp, rsp
    rbp = v2770;

    // 0x140721316: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14072131e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140721338: mov rsi, rcx
    rsi = v2813;

    // 0x140721346: mov r9, rdi
    r9 = v2792;

    // 0x1407213a9: imul r10, rsi
    r10 = v2942;

    // 0x1407213df: mov rdx, rdi
    rdx = v2792;

    // 0x1407213f9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140721415: mov r14, r11
    r14 = v3066;

    // 0x140721418: xor r14, rbx
    r14 = v3068;

    // 0x14072141f: mov rcx, r14
    rcx = v3079;

    // 0x140721426: mov r9, r14
    r9 = v3079;

    // 0x14072143a: mov r8, r12
    r8 = v2673;

    // 0x14072143d: mov r12, r11
    r12 = v3066;

    // 0x140721440: xor r12, r15
    r12 = v3108;

    // 0x140721447: mov rcx, r12
    rcx = v3121;

    // 0x14072144e: mov rdi, r12
    rdi = v3121;

    // 0x140721480: mov rbx, r11
    rbx = v3066;

    // 0x140721483: xor rbx, r9
    rbx = v3188;

    // 0x14072148a: mov rcx, rbx
    rcx = v3199;

    // 0x140721491: mov r15, rbx
    r15 = v3199;

    // 0x1407214b4: or rcx, r14
    rcx = v3181;

    // 0x1407214c4: mov r14, r11
    r14 = v3066;

    // 0x1407214c7: xor r14, r9
    r14 = v3271;

    // 0x1407214ce: mov rcx, r14
    rcx = v3282;

    // 0x1407214d5: mov r15, r14
    r15 = v3282;

    // 0x1407214fe: imul rdi, rsi
    rdi = v3045;

    // 0x140721509: mov rcx, r15
    rcx = v3359;

    // 0x140721519: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x140721523: mov rsi, qword ptr [r8 + 8]
    rsi = v2048;

    // 0x14072152b: mov rsi, qword ptr [r8 + 0x30]
    rsi = v2050;

    // 0x140721536: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2054;

    // 0x140721541: mov rsi, qword ptr [r8 + 0x88]
    rsi = v2058;

    // 0x14072154c: mov rsi, qword ptr [r8 + 0xc0]
    rsi = v2390;

    // 0x14072155a: mov rdi, qword ptr [r8 + 0xf8]
    rdi = v2053;

    // 0x140721568: mov rsi, qword ptr [r8 + 0x100]
    rsi = v2055;

    // 0x140721576: mov rdx, qword ptr [r8 + 0x150]
    rdx = v2403;

    // 0x140721581: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x14072159a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3371;

    // 0x1407215a9: imul r9, rdi
    r9 = t1;

    // 0x1407215b7: and rbx, r9
    rbx = t2;

    // 0x1407215ba: lea r14, [rsi + r9]
    r14 = v3530;

    // 0x1407215c8: and r14, rax
    r14 = t3;

    // 0x1407215cf: mov r8, r9
    r8 = v3530;

    // 0x1407215d2: shr r8, 0x23
    r8 = t4;

    // 0x1407215d9: adc esi, r8d
    rsi = t5;

    // 0x1407215dc: shl rsi, 0x23
    rsi = t6;

    // 0x1407215e0: sub r14, r10
    r14 = t7;

    // 0x1407215e3: add r14, rsi
    r14 = t8;

    // 0x1407215ea: sub r14, rcx
    r14 = t9;

    // 0x140721603: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2792;

    // 0x140721607: mov rcx, r15
    rcx = v3359;

    // 0x140721635: or rax, r11
    rax = v3066;

    // 0x140721642: mov r15, rax
    r15 = v3714;

    // 0x140721645: xor r15, rsi
    r15 = v3721;

    // 0x14072164c: mov rcx, r15
    rcx = v3732;

    // 0x140721653: mov r11, r15
    r11 = v3732;

    // 0x140721667: mov r14, rax
    r14 = v3714;

    // 0x14072166a: xor r14, r12
    r14 = v3761;

    // 0x140721671: mov rcx, r14
    rcx = v3772;

    // 0x140721678: mov r13, r14
    r13 = v3772;

    // 0x1407216ae: mov r14, rax
    r14 = v3714;

    // 0x1407216b1: xor r14, rsi
    r14 = v3842;

    // 0x1407216b8: mov rcx, r14
    rcx = v3853;

    // 0x1407216bf: mov r12, r14
    r12 = v3853;

    // 0x1407216f1: xor rax, r14
    rax = v3919;

    // 0x1407216f8: mov rcx, rax
    rcx = v3928;

    // 0x1407216ff: mov r12, rax
    r12 = v3928;

    // 0x140721748: add rcx, r10
    rcx = v3997;

    // 0x14072174b: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4043;

    // 0x140721792: mov rax, rcx
    rax = v4123;

    // 0x1407217a2: add r9, rcx
    r9 = v3530;

    // 0x1407217a5: and r9, rdx
    r9 = t10;

    // 0x1407217af: adc ecx, r8d
    rcx = t11;

    // 0x1407217b2: shl rcx, 0x23
    rcx = t12;

    // 0x1407217b6: sub r9, rsi
    r9 = t13;

    // 0x1407217b9: add r9, rcx
    r9 = t14;

    // 0x1407217d2: mov rdx, r10
    rdx = v4222;

    // 0x1407217e0: mov rbx, r10
    rbx = v4222;

    // 0x1407217e7: mov r11, r10
    r11 = v4222;

    // 0x1407217ee: mov r15, r10
    r15 = v4222;

    // 0x140721833: mov r13, r10
    r13 = v4222;

    // 0x14072183a: mov rsi, r10
    rsi = v4222;

    // 0x140721872: mov rax, qword ptr [rbp - 0x40]
    rax = v3624;

    // 0x1407218b3: mov r12, r10
    r12 = v4222;

    // 0x1407218fa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3624;

    // 0x140721905: mov rax, qword ptr [rbp - 0x28]
    rax = v4201;

    // 0x14072195f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4222;

    // 0x140721993: mov r8, qword ptr [rbp - 0x40]
    r8 = v3624;

    // 0x140721a07: mov r14, qword ptr [rbp - 0x50]
    r14 = v2794;

    // 0x140721a38: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3639;

    // 0x140721a51: mov r13, qword ptr [rbp - 0x60]
    r13 = v2910;

    // 0x140721a55: imul r8, r13
    r8 = v5233;

    // 0x140721a70: add rax, rdi
    rax = v5309;

    // 0x140721a8e: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t15;

    // 0x140721aa0: mov r8, rcx
    r8 = v5344;

    // 0x140721aa3: mov rbx, rcx
    rbx = v5344;

    // 0x140721aa6: xor r8, rdi
    r8 = t16;

    // 0x140721aa9: imul r8, rdi
    r8 = t17;

    // 0x140721aad: mov rcx, r8
    rcx = v5361;

    // 0x140721ab0: shr rcx, 0x3c
    rcx = t18;

    // 0x140721ab4: mov r11, r8
    r11 = v5361;

    // 0x140721ab7: shr r11, 0x20
    r11 = t19;

    // 0x140721abb: shr r11, cl
    r11 = t20;

    // 0x140721acb: xor r11, r8
    r11 = t21;

    // 0x140721ace: imul r11, rdi
    r11 = t22;

    // 0x140721adc: mov rdi, rbx
    rdi = v5352;

    // 0x140721adf: mov r12, rbx
    r12 = v5352;

    // 0x140721ae2: xor rdi, rsi
    rdi = t23;

    // 0x140721ae5: imul rdi, rsi
    rdi = t24;

    // 0x140721ae9: mov rcx, rdi
    rcx = v5424;

    // 0x140721aec: shr rcx, 0x3c
    rcx = t25;

    // 0x140721af0: mov r8, rdi
    r8 = v5424;

    // 0x140721af3: shr r8, 0x20
    r8 = t26;

    // 0x140721af7: shr r8, cl
    r8 = t27;

    // 0x140721afa: xor r8, rdi
    r8 = t28;

    // 0x140721afd: imul r8, rsi
    r8 = t29;

    // 0x140721b01: mov r15, qword ptr [rbp - 0x20]
    r15 = v2979;

    // 0x140721b05: imul rax, r15
    rax = v5317;

    // 0x140721b09: xor r11, r8
    r11 = t30;

    // 0x140721b0c: mov rbx, r8
    rbx = v5460;

    // 0x140721b1e: sete sil
    rsi = t31;

    // 0x140721b2c: mov r8, r12
    r8 = v5415;

    // 0x140721b33: xor r8, rdi
    r8 = t32;

    // 0x140721b36: imul r8, rdi
    r8 = t33;

    // 0x140721b3a: mov rcx, r8
    rcx = v5520;

    // 0x140721b3d: shr rcx, 0x3c
    rcx = t34;

    // 0x140721b41: mov r11, r8
    r11 = v5520;

    // 0x140721b44: shr r11, 0x20
    r11 = t35;

    // 0x140721b48: shr r11, cl
    r11 = t36;

    // 0x140721b4b: xor r11, r8
    r11 = t37;

    // 0x140721b4e: imul r11, rdi
    r11 = t38;

    // 0x140721b52: xor r11, rbx
    r11 = t39;

    // 0x140721b69: sete r9b
    r9 = t40;

    // 0x140721b77: mov r8, r12
    r8 = v5415;

    // 0x140721b7a: xor r8, rdi
    r8 = t41;

    // 0x140721b7d: imul r8, rdi
    r8 = t42;

    // 0x140721b81: mov rcx, r8
    rcx = v5608;

    // 0x140721b84: shr rcx, 0x3c
    rcx = t43;

    // 0x140721b88: mov r11, r8
    r11 = v5608;

    // 0x140721b8b: shr r11, 0x20
    r11 = t44;

    // 0x140721b8f: shr r11, cl
    r11 = t45;

    // 0x140721b99: mov r12, qword ptr [rbp - 0x28]
    r12 = v4769;

    // 0x140721ba1: and r9d, esi
    r9 = t46;

    // 0x140721ba8: xor r11, r8
    r11 = t47;

    // 0x140721bab: imul r11, rdi
    r11 = t48;

    // 0x140721baf: xor r11, rbx
    r11 = t49;

    // 0x140721bc4: sete dl
    rdx = t50;

    // 0x140721bcd: mov ecx, r9d
    rcx = t46;

    // 0x140721bd0: and ecx, edx
    rcx = t51;

    // 0x140721bd2: imul rcx, r10
    rcx = t52;

    // 0x140721bd6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3639;

    // 0x140721bda: mov rsi, qword ptr [rbp - 8]
    rsi = v5280;

    // 0x140721be1: add rdx, rcx
    rdx = t53;

    // 0x140721be4: sub rdx, rax
    rdx = t54;

    // 0x140721bf1: add rcx, rdx
    rcx = t55;

    // 0x140721bf4: mov rdx, rsi
    rdx = v5718;

    // 0x140721bfe: mov r8, qword ptr [rbp - 0x10]
    r8 = v2813;

    // 0x140721c06: add rdx, rcx
    rdx = v5764;

    // 0x140721c37: imul rax, r13
    rax = v5825;

    // 0x140721c3b: mov r12, r13
    r12 = v5274;

    // 0x140721c5e: imul rdx, r15
    rdx = v5866;

    // 0x140721c62: mov r13, r15
    r13 = v5464;

    // 0x140721ca0: add rcx, rdi
    rcx = v5933;

    // 0x140721cb4: mov r15, qword ptr [rbp - 0x70]
    r15 = v3494;

    // 0x140721cb8: mov rax, r15
    rax = v5966;

    // 0x140721cbb: xor rax, rsi
    rax = t56;

    // 0x140721cbe: imul rax, rsi
    rax = t57;

    // 0x140721cc2: mov rcx, rax
    rcx = v5977;

    // 0x140721cc5: shr rcx, 0x3c
    rcx = t58;

    // 0x140721cc9: mov rdi, rax
    rdi = v5977;

    // 0x140721ccc: shr rdi, 0x20
    rdi = t59;

    // 0x140721cd0: shr rdi, cl
    rdi = t60;

    // 0x140721cdd: mov r10, r15
    r10 = v5966;

    // 0x140721ce0: xor r10, r8
    r10 = t61;

    // 0x140721ce3: imul r10, r8
    r10 = t62;

    // 0x140721ce7: mov rcx, r10
    rcx = v6017;

    // 0x140721cea: shr rcx, 0x3c
    rcx = t63;

    // 0x140721cee: mov rdx, r10
    rdx = v6017;

    // 0x140721cf1: shr rdx, 0x20
    rdx = t64;

    // 0x140721cf5: shr rdx, cl
    rdx = t65;

    // 0x140721cf8: xor rdi, rax
    rdi = t66;

    // 0x140721cfb: xor rdx, r10
    rdx = t67;

    // 0x140721cfe: imul rdx, r8
    rdx = t68;

    // 0x140721d02: imul rdi, rsi
    rdi = t69;

    // 0x140721d06: xor rdi, rdx
    rdi = t70;

    // 0x140721d13: add rax, rdi
    rax = t71;

    // 0x140721d20: mov r8, r15
    r8 = v5966;

    // 0x140721d23: xor r8, rdi
    r8 = t72;

    // 0x140721d26: imul r8, rdi
    r8 = t73;

    // 0x140721d2a: mov rcx, r8
    rcx = v6096;

    // 0x140721d2d: shr rcx, 0x3c
    rcx = t74;

    // 0x140721d31: mov r10, r8
    r10 = v6096;

    // 0x140721d34: shr r10, 0x20
    r10 = t75;

    // 0x140721d38: shr r10, cl
    r10 = t76;

    // 0x140721d3b: xor r10, r8
    r10 = t77;

    // 0x140721d3e: imul r10, rdi
    r10 = t78;

    // 0x140721d42: xor r10, rdx
    r10 = t79;

    // 0x140721d4f: xor r8, r10
    r8 = t80;

    // 0x140721d5c: mov r10, r15
    r10 = v5966;

    // 0x140721d5f: xor r10, rdi
    r10 = t81;

    // 0x140721d62: imul r10, rdi
    r10 = t82;

    // 0x140721d66: mov rcx, r10
    rcx = v6163;

    // 0x140721d69: shr rcx, 0x3c
    rcx = t83;

    // 0x140721d6d: mov r11, r10
    r11 = v6163;

    // 0x140721d70: shr r11, 0x20
    r11 = t84;

    // 0x140721d74: shr r11, cl
    r11 = t85;

    // 0x140721d77: xor r11, r10
    r11 = t86;

    // 0x140721d7a: imul r11, rdi
    r11 = t87;

    // 0x140721d7e: xor r11, rdx
    r11 = t88;

    // 0x140721d8b: xor rcx, r11
    rcx = t89;

    // 0x140721d90: or rcx, r8
    rcx = t90;

    // 0x140721d93: sete dil
    rdi = t91;

    // 0x140721da1: mov r11, r15
    r11 = v5966;

    // 0x140721da4: xor r11, r8
    r11 = t92;

    // 0x140721da7: imul r11, r8
    r11 = t93;

    // 0x140721dab: mov rcx, r11
    rcx = v6246;

    // 0x140721dae: shr rcx, 0x3c
    rcx = t94;

    // 0x140721db2: mov r10, r11
    r10 = v6246;

    // 0x140721db5: shr r10, 0x20
    r10 = t95;

    // 0x140721db9: shr r10, cl
    r10 = t96;

    // 0x140721dbc: xor r10, r11
    r10 = t97;

    // 0x140721dbf: imul r10, r8
    r10 = t98;

    // 0x140721dc3: xor r10, rdx
    r10 = t99;

    // 0x140721dd8: sete cl
    rcx = t100;

    // 0x140721ddb: and ecx, edi
    rcx = t101;

    // 0x140721ddd: mov rsi, rcx
    rsi = v6308;

    // 0x140721dee: mov r15, qword ptr [rbp - 0x68]
    r15 = v3442;

    // 0x140721df2: mov r8, r15
    r8 = v6330;

    // 0x140721df5: xor r8, rdi
    r8 = t102;

    // 0x140721df8: imul r8, rdi
    r8 = t103;

    // 0x140721dfc: mov rcx, r8
    rcx = v6341;

    // 0x140721dff: shr rcx, 0x3c
    rcx = t104;

    // 0x140721e03: mov rdx, r8
    rdx = v6341;

    // 0x140721e06: shr rdx, 0x20
    rdx = t105;

    // 0x140721e0a: shr rdx, cl
    rdx = t106;

    // 0x140721e0d: xor rdx, r8
    rdx = t107;

    // 0x140721e1a: mov r11, r15
    r11 = v6330;

    // 0x140721e1d: xor r11, r10
    r11 = t108;

    // 0x140721e20: imul r11, r10
    r11 = t109;

    // 0x140721e24: mov rcx, r11
    rcx = v6388;

    // 0x140721e27: shr rcx, 0x3c
    rcx = t110;

    // 0x140721e2b: mov r8, r11
    r8 = v6388;

    // 0x140721e2e: shr r8, 0x20
    r8 = t111;

    // 0x140721e32: shr r8, cl
    r8 = t112;

    // 0x140721e35: imul rdx, rdi
    rdx = t113;

    // 0x140721e39: xor r8, r11
    r8 = t114;

    // 0x140721e3c: imul r8, r10
    r8 = t115;

    // 0x140721e40: xor r8, rdx
    r8 = t116;

    // 0x140721e4d: mov r10, r15
    r10 = v6330;

    // 0x140721e50: xor r10, rdi
    r10 = t117;

    // 0x140721e53: imul r10, rdi
    r10 = t118;

    // 0x140721e57: mov rcx, r10
    rcx = v6450;

    // 0x140721e5a: shr rcx, 0x3c
    rcx = t119;

    // 0x140721e5e: mov r11, r10
    r11 = v6450;

    // 0x140721e61: shr r11, 0x20
    r11 = t120;

    // 0x140721e65: shr r11, cl
    r11 = t121;

    // 0x140721e72: xor rcx, r8
    rcx = t122;

    // 0x140721e75: xor r11, r10
    r11 = t123;

    // 0x140721e78: imul r11, rdi
    r11 = t124;

    // 0x140721e7c: xor r11, rdx
    r11 = t125;

    // 0x140721e89: xor rdi, r11
    rdi = t126;

    // 0x140721e8c: or rdi, rcx
    rdi = t127;

    // 0x140721e99: mov r10, r15
    r10 = v6330;

    // 0x140721e9c: xor r10, r8
    r10 = t128;

    // 0x140721e9f: imul r10, r8
    r10 = t129;

    // 0x140721ea3: mov rcx, r10
    rcx = v6533;

    // 0x140721ea6: shr rcx, 0x3c
    rcx = t130;

    // 0x140721eaa: mov r11, r10
    r11 = v6533;

    // 0x140721ead: shr r11, 0x20
    r11 = t131;

    // 0x140721eb1: shr r11, cl
    r11 = t132;

    // 0x140721eb4: xor r11, r10
    r11 = t133;

    // 0x140721eb7: imul r11, r8
    r11 = t134;

    // 0x140721ebb: xor r11, rdx
    r11 = t135;

    // 0x140721ec8: xor rcx, r11
    rcx = t136;

    // 0x140721ecb: imul rax, rsi
    rax = t137;

    // 0x140721ecf: mov r11, r12
    r11 = v5837;

    // 0x140721ed8: mov r9, r14
    r9 = v5205;

    // 0x140721ee5: sub r8, rax
    r8 = t138;

    // 0x140721ef0: imul r8, rsi
    r8 = v6608;

    // 0x140721ef4: or rcx, rdi
    rcx = t139;

    // 0x140721efc: sete cl
    rcx = t140;

    // 0x140721eff: and ecx, r11d
    rcx = t141;

    // 0x140721f02: mov r14, rcx
    r14 = v6645;

    // 0x140721f13: mov r10, r15
    r10 = v6330;

    // 0x140721f16: xor r10, rdi
    r10 = t142;

    // 0x140721f19: imul r10, rdi
    r10 = t143;

    // 0x140721f1d: mov rcx, r10
    rcx = v6676;

    // 0x140721f20: shr rcx, 0x3c
    rcx = t144;

    // 0x140721f24: mov r11, r10
    r11 = v6676;

    // 0x140721f27: shr r11, 0x20
    r11 = t145;

    // 0x140721f2b: shr r11, cl
    r11 = t146;

    // 0x140721f2e: xor r11, r10
    r11 = t147;

    // 0x140721f31: imul r11, rdi
    r11 = t148;

    // 0x140721f35: xor r11, rdx
    r11 = t149;

    // 0x140721f3c: add r8, rax
    r8 = t150;

    // 0x140721f3f: mov rcx, r11
    rcx = v6716;

    // 0x140721f42: sub rcx, r8
    rcx = t151;

    // 0x140721f4f: add rbx, rcx
    rbx = t152;

    // 0x140721f5c: mov r10, r15
    r10 = v6330;

    // 0x140721f5f: xor r10, rdi
    r10 = t153;

    // 0x140721f62: imul r10, rdi
    r10 = t154;

    // 0x140721f66: mov rcx, r10
    rcx = v6773;

    // 0x140721f69: shr rcx, 0x3c
    rcx = t155;

    // 0x140721f6d: mov rdx, r10
    rdx = v6773;

    // 0x140721f70: shr rdx, 0x20
    rdx = t156;

    // 0x140721f74: shr rdx, cl
    rdx = t157;

    // 0x140721f77: imul rbx, r14
    rbx = t158;

    // 0x140721f7b: add rbx, r8
    rbx = t159;

    // 0x140721f7e: xor rdx, r10
    rdx = t160;

    // 0x140721f81: imul rdx, rdi
    rdx = t161;

    // 0x140721f8f: mov r10, r15
    r10 = v6330;

    // 0x140721f92: xor r10, rdi
    r10 = t162;

    // 0x140721f95: imul r10, rdi
    r10 = t163;

    // 0x140721f99: mov rcx, r10
    rcx = v6836;

    // 0x140721f9c: shr rcx, 0x3c
    rcx = t164;

    // 0x140721fa0: mov r8, r10
    r8 = v6836;

    // 0x140721fa3: shr r8, 0x20
    r8 = t165;

    // 0x140721fa7: shr r8, cl
    r8 = t166;

    // 0x140721faa: xor r8, r10
    r8 = t167;

    // 0x140721fad: imul r8, rdi
    r8 = t168;

    // 0x140721fb1: xor r8, rdx
    r8 = t169;

    // 0x140721fbe: mov r11, r15
    r11 = v6330;

    // 0x140721fc1: xor r11, r10
    r11 = t170;

    // 0x140721fc4: imul r11, r10
    r11 = t171;

    // 0x140721fc8: mov rcx, r11
    rcx = v6894;

    // 0x140721fcb: shr rcx, 0x3c
    rcx = t172;

    // 0x140721fcf: mov rdi, r11
    rdi = v6894;

    // 0x140721fd2: shr rdi, 0x20
    rdi = t173;

    // 0x140721fd6: shr rdi, cl
    rdi = t174;

    // 0x140721fe3: xor r14, r8
    r14 = t175;

    // 0x140721fe6: xor rdi, r11
    rdi = t176;

    // 0x140721fe9: imul rdi, r10
    rdi = t177;

    // 0x140721fed: xor rdi, rdx
    rdi = t178;

    // 0x140721ffa: mov r11, r15
    r11 = v6330;

    // 0x140721ffd: xor r11, r8
    r11 = t179;

    // 0x140722000: imul r11, r8
    r11 = t180;

    // 0x140722004: mov rcx, r11
    rcx = v6961;

    // 0x140722007: shr rcx, 0x3c
    rcx = t181;

    // 0x14072200b: mov r10, r11
    r10 = v6961;

    // 0x14072200e: shr r10, 0x20
    r10 = t182;

    // 0x140722012: shr r10, cl
    r10 = t183;

    // 0x14072201f: xor rcx, rdi
    rcx = t184;

    // 0x140722022: or rcx, r14
    rcx = t185;

    // 0x140722025: xor r10, r11
    r10 = t186;

    // 0x140722028: imul r10, r8
    r10 = t187;

    // 0x14072202c: xor r10, rdx
    r10 = t188;

    // 0x140722039: xor rdi, r10
    rdi = t189;

    // 0x14072203c: mov rsi, r13
    rsi = v5878;

    // 0x14072204f: sub rdx, rbx
    rdx = t190;

    // 0x14072205a: imul rdx, r8
    rdx = v7046;

    // 0x14072205e: or rdi, rcx
    rdi = t191;

    // 0x140722065: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3053;

    // 0x140722070: add rcx, qword ptr [rbp - 0xe0]
    rcx = v3689;

    // 0x14072208e: mov r12, rdi
    r12 = v7101;

    // 0x140722091: xor r12, r15
    r12 = v7108;

    // 0x140722098: mov rcx, r12
    rcx = v7119;

    // 0x14072209f: mov r14, r12
    r14 = v7119;

    // 0x1407220b3: mov r13, rdi
    r13 = v7101;

    // 0x1407220b6: xor r13, r10
    r13 = v7148;

    // 0x1407220bd: mov rcx, r13
    rcx = v7159;

    // 0x1407220c4: mov r11, r13
    r11 = v7159;

    // 0x1407220f0: mov r10, rdi
    r10 = v7101;

    // 0x1407220fd: xor r10, rax
    r10 = v7231;

    // 0x140722104: mov rcx, r10
    rcx = v7240;

    // 0x14072210b: mov r15, r10
    r15 = v7240;

    // 0x14072211c: mov rax, qword ptr [rbp - 0x40]
    rax = v3624;

    // 0x140722145: mov r12, rdi
    r12 = v7101;

    // 0x140722148: xor r12, r15
    r12 = v7312;

    // 0x14072214f: mov rcx, r12
    rcx = v7323;

    // 0x140722156: mov r13, r12
    r13 = v7323;

    // 0x14072216a: mov r9, qword ptr [rbp - 8]
    r9 = v5778;

    // 0x14072216e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5945;

    // 0x140722199: or cl, byte ptr [rbp - 0x68]
    rcx = t192;

    // 0x14072219c: movzx ecx, cl
    rcx = t193;

    // 0x14072219f: and ecx, esi
    rcx = t194;

    // 0x1407221a1: mov r15, rcx
    r15 = v7425;

    // 0x1407221b2: xor rdi, rsi
    rdi = v7445;

    // 0x1407221b9: mov rcx, rdi
    rcx = v7454;

    // 0x1407221c0: mov r8, rdi
    r8 = v7454;

    // 0x1407221d4: sub r8, rbx
    r8 = t195;

    // 0x1407221d7: sub r8, rdx
    r8 = t196;

    // 0x1407221e4: add rsi, r8
    rsi = t197;

    // 0x1407221f1: mov rdi, rax
    rdi = v7280;

    // 0x1407221f4: xor rdi, r9
    rdi = v7527;

    // 0x1407221fb: mov rcx, rdi
    rcx = v7538;

    // 0x140722202: mov r8, rdi
    r8 = v7538;

    // 0x140722209: shr r8, cl
    r8 = v7553;

    // 0x140722219: mov r11, rax
    r11 = v7280;

    // 0x14072221c: xor r11, r10
    r11 = v7574;

    // 0x140722223: mov rcx, r11
    rcx = v7585;

    // 0x14072222a: mov rdi, r11
    rdi = v7585;

    // 0x14072224c: mov r10, rax
    r10 = v7280;

    // 0x14072224f: xor r10, r9
    r10 = v7636;

    // 0x140722256: mov rcx, r10
    rcx = v7647;

    // 0x14072225d: mov r11, r10
    r11 = v7647;

    // 0x140722298: xor rax, r9
    rax = v7719;

    // 0x14072229f: mov rcx, rax
    rcx = v7728;

    // 0x1407222a6: mov r11, rax
    r11 = v7728;

    // 0x1407222c7: imul rsi, r15
    rsi = t198;

    // 0x1407222cb: mov r10, qword ptr [rbp - 0x10]
    r10 = v2813;

    // 0x1407222d6: lea r13, [rdx + rsi]
    r13 = t199;

    // 0x1407222da: add r13, rbx
    r13 = t200;

    // 0x1407222e7: sub rdi, r13
    rdi = t201;

    // 0x1407222fe: mov rcx, r10
    rcx = v7788;

    // 0x14072230c: mov r11, rax
    r11 = v7868;

    // 0x14072231d: mov r9, qword ptr [rbp - 0x48]
    r9 = v5415;

    // 0x140722321: xor r9, r8
    r9 = t202;

    // 0x140722324: imul r9, r8
    r9 = t203;

    // 0x140722328: mov rcx, r9
    rcx = v7899;

    // 0x14072232b: shr rcx, 0x3c
    rcx = t204;

    // 0x14072232f: mov r10, r9
    r10 = v7899;

    // 0x140722332: shr r10, 0x20
    r10 = t205;

    // 0x140722336: shr r10, cl
    r10 = t206;

    // 0x140722339: xor r10, r9
    r10 = t207;

    // 0x14072233c: imul r10, r8
    r10 = t208;

    // 0x140722340: xor r10, qword ptr [rbp - 0x58]
    r10 = t209;

    // 0x140722344: sub r10, rbx
    r10 = t210;

    // 0x140722347: sub r10, rdx
    r10 = t211;

    // 0x14072234a: sub r10, rsi
    r10 = t212;

    // 0x14072234d: sub r10, rdi
    r10 = v7962;

    // 0x14072235a: add rax, r10
    rax = t213;

    // 0x14072235d: add r13, qword ptr [rbp - 0xc8]
    r13 = t214;

    // 0x140722364: add r13, rdi
    r13 = v7988;

    // 0x14072236b: add r13, rax
    r13 = v7996;

    // 0x14072236e: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3481;

    // 0x140722375: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3403;

    // 0x140722379: sub rdi, r8
    rdi = t215;

    // 0x14072237c: mov r12, qword ptr [rbp - 0x38]
    r12 = v6308;

    // 0x140722380: mov rax, r12
    rax = v8028;

    // 0x140722383: imul rax, rdi
    rax = t216;

    // 0x140722387: lea rcx, [r8 + rax]
    rcx = t217;

    // 0x14072238b: mov r10, qword ptr [rbp - 0x88]
    r10 = v3429;

    // 0x140722392: sub r10, rcx
    r10 = t218;

    // 0x140722395: mov r15, qword ptr [rbp - 0x30]
    r15 = v6616;

    // 0x140722399: imul r10, r15
    r10 = v8040;

    // 0x14072239d: add rax, r10
    rax = t219;

    // 0x1407223a0: mov r11, qword ptr [rbp - 0x78]
    r11 = v4123;

    // 0x1407223a4: sub r11, rax
    r11 = t220;

    // 0x1407223a7: sub r11, r8
    r11 = t221;

    // 0x1407223b4: imul rsi, r12
    rsi = t222;

    // 0x1407223c2: add rdx, rsi
    rdx = t223;

    // 0x1407223c5: imul rdx, r15
    rdx = v8088;

    // 0x1407223d0: sub rsi, rdx
    rsi = t224;

    // 0x1407223e1: add rdx, rsi
    rdx = t225;

    // 0x1407223e4: mov r14, qword ptr [rbp - 0x60]
    r14 = v6645;

    // 0x1407223e8: imul rdx, r14
    rdx = t226;

    // 0x1407223f0: or r14, qword ptr [rbp - 0x28]
    r14 = t227;

    // 0x1407223f4: sub rdi, rax
    rdi = t228;

    // 0x1407223f7: mov rdx, rdi
    rdx = v8164;

    // 0x1407223fa: imul rdx, r14
    rdx = t229;

    // 0x1407223fe: sub r11, rdx
    r11 = t230;

    // 0x140722401: mov r9, qword ptr [rbp - 0x20]
    r9 = v7425;

    // 0x140722405: imul r11, r9
    r11 = t231;

    // 0x140722409: mov rbx, r11
    rbx = v8188;

    // 0x14072240c: sub rdi, rdx
    rdi = t232;

    // 0x14072240f: sub rdi, r11
    rdi = t233;

    // 0x140722412: mov r11, qword ptr [rbp - 0x90]
    r11 = v4064;

    // 0x140722419: sub r11, r8
    r11 = t234;

    // 0x140722426: add r11, rsi
    r11 = t235;

    // 0x140722429: mov rsi, r11
    rsi = v8222;

    // 0x14072242c: sub rsi, rax
    rsi = t236;

    // 0x14072242f: mov rax, r10
    rax = v8050;

    // 0x140722432: add rax, rcx
    rax = t237;

    // 0x140722435: sub rsi, rdx
    rsi = t238;

    // 0x140722438: add rax, rdx
    rax = t239;

    // 0x14072243b: mov r8, qword ptr [rbp - 8]
    r8 = v7819;

    // 0x140722443: sub rsi, rdi
    rsi = v8250;

    // 0x140722446: sub rsi, rbx
    rsi = t240;

    // 0x140722449: add rax, rbx
    rax = t241;

    // 0x14072244c: add rax, rdi
    rax = v8288;

    // 0x14072244f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7868;

    // 0x140722457: add rax, rsi
    rax = v8296;

    // 0x140722464: add rcx, r13
    rcx = t242;

    // 0x140722467: add rcx, 0x1f92b
    rcx = t243;

    // 0x140722475: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3110;

    // 0x14072248d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2794;

    // 0x140722494: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3416;

    // 0x14072249b: sub rdx, rax
    rdx = t244;

    // 0x1407224a8: add rcx, rdx
    rcx = t245;

    // 0x1407224ab: or r15, r8
    r15 = v8048;

    // 0x1407224ae: or r15, r12
    r15 = t246;

    // 0x1407224b1: or r15, r14
    r15 = t247;

    // 0x1407224b4: or r15, r9
    r15 = t248;

    // 0x1407224b7: imul r15, rcx
    r15 = t249;

    // 0x1407224cb: sub rcx, r15
    rcx = t250;

    // 0x1407224d8: add rsi, rcx
    rsi = t251;

    // 0x1407224db: add r15, rax
    r15 = t252;

    // 0x1407224e8: add rax, r15
    rax = t253;

    // 0x1407224ef: mov r8, rdi
    r8 = v8304;

    // 0x1407224fa: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4222;

    // 0x140722515: add rax, rsi
    rax = v8479;

    // 0x14072251f: mov rax, rbx
    rax = v8373;

    // 0x140722535: mov r9, rbx
    r9 = v8373;

    // 0x14072254e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5415;

    // 0x140722552: mov rdx, rbx
    rdx = v8645;

    // 0x140722555: xor rdx, rax
    rdx = t254;

    // 0x140722558: imul rdx, rax
    rdx = t255;

    // 0x14072255c: mov rcx, rdx
    rcx = v8656;

    // 0x14072255f: shr rcx, 0x3c
    rcx = t256;

    // 0x140722563: mov rsi, rdx
    rsi = v8656;

    // 0x140722566: shr rsi, 0x20
    rsi = t257;

    // 0x14072256a: shr rsi, cl
    rsi = t258;

    // 0x14072256d: xor edx, esi
    rdx = t259;

    // 0x140722579: xor rbx, r13
    rbx = t260;

    // 0x14072257c: imul rbx, r13
    rbx = t261;

    // 0x140722580: mov rcx, rbx
    rcx = v8702;

    // 0x140722583: shr rcx, 0x3c
    rcx = t262;

    // 0x140722587: mov rsi, rbx
    rsi = v8702;

    // 0x14072258a: shr rsi, 0x20
    rsi = t263;

    // 0x14072258e: shr rsi, cl
    rsi = t264;

    // 0x140722591: imul eax, edx
    rax = t265;

    // 0x140722594: xor ebx, esi
    rbx = t266;

    // 0x140722596: imul r13d, ebx
    r13 = t267;

    // 0x14072259a: xor r13d, eax
    r13 = t268;

    // 0x14072259d: mov ecx, r13d
    rcx = t268;

    // 0x1407225a0: xor cl, 0xe3
    rcx = t269;

    // 0x1407225a3: add cl, 0x5d
    rcx = t270;

    // 0x1407225b3: mov ecx, r13d
    rcx = t268;

    // 0x1407225b6: xor cl, 0x19
    rcx = t271;

    // 0x1407225b9: add cl, 0xb9
    rcx = t272;

    // 0x1407225c2: mov ebx, r13d
    rbx = t268;

    // 0x1407225c5: xor r13b, 0xd7
    r13 = t273;

    // 0x1407225c9: add r13b, 0x6f
    r13 = t274;

    // 0x1407225cf: mov ecx, r13d
    rcx = t275;

    // 0x1407225ee: mov rcx, r9
    rcx = v8617;

    // 0x140722610: xor bl, 0x1b
    rbx = t276;

    // 0x140722613: add bl, 0xcf
    rbx = t277;

    // 0x140722616: movzx ecx, bl
    rcx = t278;

    // 0x140722619: mov ebx, ecx
    rbx = t278;

    // 0x14072261b: and ebx, 0x1f
    rbx = t279;

    // 0x140722627: imul edx, ebx
    rdx = t280;

    // 0x14072262a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3053;

    // 0x140722631: sub rsi, rdi
    rsi = v8868;

    // 0x140722638: mov ecx, edx
    rcx = t280;

    // 0x14072263c: mov r9, qword ptr [rbp - 8]
    r9 = v7819;

    // 0x140722644: add rsi, rdi
    rsi = v8959;

    // 0x140722649: sub rax, rsi
    rax = v9001;

    // 0x14072264c: mov rbx, r8
    rbx = v8491;

    // 0x140722653: add rax, rsi
    rax = v8993;

    // 0x14072266b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3468;

    // 0x140722672: add rax, rdx
    rax = v9047;

    // 0x140722675: mov rcx, r15
    rcx = v8883;

    // 0x140722678: sub rcx, rdx
    rcx = t281;

    // 0x140722685: add rdx, rcx
    rdx = t282;

    // 0x140722696: add rdx, rcx
    rdx = v9069;

    // 0x14072269d: add rdx, rax
    rdx = v9049;

    // 0x1407226ab: add r11, qword ptr [rbp - 0xb8]
    r11 = v3481;

    // 0x1407226c3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6308;

    // 0x1407226c7: imul rax, rcx
    rax = t283;

    // 0x1407226cb: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3507;

    // 0x1407226d2: sub rsi, r12
    rsi = t284;

    // 0x1407226df: add rsi, rdx
    rsi = t285;

    // 0x1407226e2: imul rcx, rsi
    rcx = t286;

    // 0x1407226e6: add r12, rcx
    r12 = t287;

    // 0x1407226e9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3624;

    // 0x1407226ed: sub rdi, r12
    rdi = t288;

    // 0x1407226f0: add rdi, rdx
    rdi = t289;

    // 0x1407226f3: imul rdi, qword ptr [rbp - 0x30]
    rdi = v9187;

    // 0x1407226f8: add rcx, rdi
    rcx = t290;

    // 0x1407226fb: sub rsi, rcx
    rsi = t291;

    // 0x1407226fe: imul r14, rsi
    r14 = t292;

    // 0x140722702: sub r13, r12
    r13 = t293;

    // 0x140722705: sub r13, rdi
    r13 = t294;

    // 0x140722708: sub r13, r14
    r13 = t295;

    // 0x140722715: add rcx, r13
    rcx = t296;

    // 0x140722718: mov r11, qword ptr [rbp - 0x20]
    r11 = v7425;

    // 0x14072271c: imul rcx, r11
    rcx = t297;

    // 0x140722720: sub rsi, r14
    rsi = t298;

    // 0x140722723: sub rsi, rcx
    rsi = t299;

    // 0x14072272a: sub r15, r12
    r15 = t300;

    // 0x14072272d: sub r15, rdi
    r15 = t301;

    // 0x140722730: sub r15, r14
    r15 = t302;

    // 0x140722733: sub r15, rcx
    r15 = t303;

    // 0x140722736: sub r15, rsi
    r15 = v9303;

    // 0x140722743: add rdx, r15
    rdx = t304;

    // 0x140722746: add rdi, r12
    rdi = t305;

    // 0x140722749: add rdi, r14
    rdi = t306;

    // 0x14072274c: add rdi, rcx
    rdi = t307;

    // 0x14072274f: add rdi, rsi
    rdi = v9345;

    // 0x14072275c: add rcx, rdi
    rcx = t308;

    // 0x140722763: add rcx, rdx
    rcx = v9363;

    // 0x140722777: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6716;

    // 0x14072277b: sub rcx, rdx
    rcx = t309;

    // 0x14072277e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7054;

    // 0x140722782: imul rcx, rdi
    rcx = v9398;

    // 0x140722786: add rcx, rdx
    rcx = t310;

    // 0x140722793: sub rdx, rcx
    rdx = t311;

    // 0x140722796: add rcx, qword ptr [rbp - 0xc8]
    rcx = t312;

    // 0x1407227a7: add rsi, rcx
    rsi = t313;

    // 0x1407227ae: add rsi, rdx
    rsi = v9440;

    // 0x1407227b8: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8111;

    // 0x1407227bc: mov r8, qword ptr [rbp - 0x78]
    r8 = v8142;

    // 0x1407227c0: sub rsi, r8
    rsi = t314;

    // 0x1407227cd: add rcx, rsi
    rcx = t315;

    // 0x1407227d0: imul rcx, rdi
    rcx = v9485;

    // 0x1407227d4: sub rsi, rcx
    rsi = t316;

    // 0x1407227e1: add rdx, rsi
    rdx = t317;

    // 0x1407227e4: imul rdx, r11
    rdx = t318;

    // 0x1407227e8: sub rsi, rdx
    rsi = t319;

    // 0x1407227f5: add rdi, rsi
    rdi = t320;

    // 0x1407227fc: sub rsi, rdi
    rsi = v9519;

    // 0x1407227ff: mov r9, rdi
    r9 = v9537;

    // 0x140722802: mov rdi, rsi
    rdi = v9541;

    // 0x14072280f: add rsi, rdi
    rsi = t321;

    // 0x140722816: add rax, qword ptr [rbp - 0xd0]
    rax = t322;

    // 0x14072281d: add rax, qword ptr [rbp - 0x88]
    rax = t323;

    // 0x140722824: add rax, r8
    rax = t324;

    // 0x140722827: add rax, rcx
    rax = t325;

    // 0x14072282a: add rax, rdx
    rax = t326;

    // 0x14072282d: add rax, r9
    rax = v9599;

    // 0x140722830: add rax, rsi
    rax = v9607;

    // 0x14072283d: add rcx, rax
    rcx = t327;

    // 0x140722840: add rcx, qword ptr [rbp - 0x90]
    rcx = t328;

    // 0x140722847: mov r12, r10
    r12 = v8347;

    // 0x140722851: pop rbp
    rbp = v2057;

    // 0x1404896a9: mov rsp, r12
    rsp = v9641;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8310;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8554;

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
    rax = v9022;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9095;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9118;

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
    rdx = v9375;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9725;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9669;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9669;

    // 0x1401b0898: imul rdx, rax
    rdx = t329;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9799;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t330;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9799;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t331;

    // 0x1401b08aa: shr rbx, cl
    rbx = t332;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t333;

    // 0x1401b08b0: imul rbx, rax
    rbx = t334;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t335;

    // 0x1401b08c1: imul rax, rbx
    rax = t336;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t337;

    // 0x1401b08d2: xor rcx, rax
    rcx = t338;

    // 0x1401b08df: imul rax, rbx
    rax = t339;

    // 0x1401b08ed: xor r8, rax
    r8 = t340;

    // 0x1401b08fa: imul rax, rbx
    rax = t341;

    // 0x1401b0905: sub r9, rax
    r9 = t342;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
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
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x1403e95bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14121adde: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14121adef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14072130b: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140721332: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcfc4197c9a53c312;

    // 0x14072133b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2813;

    // 0x140721349: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140721360: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2843;

    // 0x140721381: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3b46a022d16101ae;

    // 0x140721388: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2910;

    // 0x1407213bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xab756511a21057e;

    // 0x1407213c3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2979;

    // 0x1407213d4: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x7d;
    *(uint8_t*)0x7fff001fede6 = 0xc8;
    *(uint8_t*)0x7fff001fede5 = 0x33;
    *(uint8_t*)0x7fff001fede4 = 0xfd;
    *(uint8_t*)0x7fff001fede3 = 0x7d;
    *(uint8_t*)0x7fff001fede2 = 0xc8;
    *(uint8_t*)0x7fff001fede1 = 0x9a;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1407213e5: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3016;

    // 0x140721401: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3053;

    // 0x1407214f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140721512: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v3110;

    // 0x14072151c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x24;
    *(uint8_t*)0x7fff001fed6e = 0x85;
    *(uint8_t*)0x7fff001fed6d = 0xcb;
    *(uint8_t*)0x7fff001fed6c = 0x54;
    *(uint8_t*)0x7fff001fed6b = 0x72;
    *(uint8_t*)0x7fff001fed6a = 0x1d;
    *(uint8_t*)0x7fff001fed69 = 0xb1;
    *(uint64_t*)0x7fff001fed68 = v3390;

    // 0x140721527: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v3403;

    // 0x14072152f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t434;
    *(uint8_t*)0x7fff001fed46 = t435;
    *(uint8_t*)0x7fff001fed45 = t436;
    *(uint8_t*)0x7fff001fed44 = t437;
    *(uint8_t*)0x7fff001fed43 = t438;
    *(uint8_t*)0x7fff001fed42 = t439;
    *(uint8_t*)0x7fff001fed41 = t440;
    *(uint64_t*)0x7fff001fed40 = v3416;

    // 0x14072153a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t441;
    *(uint8_t*)0x7fff001fedae = t442;
    *(uint8_t*)0x7fff001fedad = t443;
    *(uint8_t*)0x7fff001fedac = t444;
    *(uint8_t*)0x7fff001fedab = t445;
    *(uint8_t*)0x7fff001fedaa = t446;
    *(uint8_t*)0x7fff001feda9 = t447;
    *(uint64_t*)0x7fff001feda8 = v3429;

    // 0x140721548: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t452;
    *(uint8_t*)0x7fff001fedca = t453;
    *(uint8_t*)0x7fff001fedc9 = t454;
    *(uint64_t*)0x7fff001fedc8 = v3442;

    // 0x140721553: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3455;

    // 0x140721561: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t455;
    *(uint8_t*)0x7fff001fed76 = t456;
    *(uint8_t*)0x7fff001fed75 = t457;
    *(uint8_t*)0x7fff001fed74 = t458;
    *(uint8_t*)0x7fff001fed73 = t459;
    *(uint8_t*)0x7fff001fed72 = t460;
    *(uint8_t*)0x7fff001fed71 = t461;
    *(uint64_t*)0x7fff001fed70 = v3468;

    // 0x14072156f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t462;
    *(uint8_t*)0x7fff001fed7e = t463;
    *(uint8_t*)0x7fff001fed7d = t464;
    *(uint8_t*)0x7fff001fed7c = t465;
    *(uint8_t*)0x7fff001fed7b = t466;
    *(uint8_t*)0x7fff001fed7a = t467;
    *(uint8_t*)0x7fff001fed79 = t468;
    *(uint64_t*)0x7fff001fed78 = v3481;

    // 0x14072157d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t469;
    *(uint8_t*)0x7fff001fedc6 = t470;
    *(uint8_t*)0x7fff001fedc5 = t471;
    *(uint8_t*)0x7fff001fedc4 = t472;
    *(uint8_t*)0x7fff001fedc3 = t473;
    *(uint8_t*)0x7fff001fedc2 = t474;
    *(uint8_t*)0x7fff001fedc1 = t475;
    *(uint64_t*)0x7fff001fedc0 = v3494;

    // 0x140721588: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t476;
    *(uint8_t*)0x7fff001fed3e = t477;
    *(uint8_t*)0x7fff001fed3d = t478;
    *(uint8_t*)0x7fff001fed3c = t479;
    *(uint8_t*)0x7fff001fed3b = t480;
    *(uint8_t*)0x7fff001fed3a = t481;
    *(uint8_t*)0x7fff001fed39 = t482;
    *(uint64_t*)0x7fff001fed38 = v3507;

    // 0x1407215d6: cmp r14, rbx
    *(bytes<0>*)<sym> = t483;

    // 0x1407215d9: adc esi, r8d
    *(bytes<0>*)<sym> = t484;

    // 0x14072160d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3639;

    // 0x140721623: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3624;

    // 0x14072162a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3689;

    // 0x14072169d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407216e0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072171d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140721740: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4021;

    // 0x140721761: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4064;

    // 0x14072178e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4123;

    // 0x1407217ac: cmp r9, rax
    *(bytes<0>*)<sym> = v4155;

    // 0x1407217af: adc ecx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x1407217bc: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t486;
    *(uint8_t*)0x7fff001fee0e = t487;
    *(uint8_t*)0x7fff001fee0d = t488;
    *(uint8_t*)0x7fff001fee0c = t489;
    *(uint8_t*)0x7fff001fee0b = t490;
    *(uint8_t*)0x7fff001fee0a = t491;
    *(uint8_t*)0x7fff001fee09 = t492;
    *(uint64_t*)0x7fff001fee08 = v4201;

    // 0x1407217fa: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1407218b6: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4222;

    // 0x14072190e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4769;

    // 0x140721936: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140721940: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407219a7: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407219b3: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407219c5: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407219d4: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140721a5c: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5280;

    // 0x140721b1b: cmp r11, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x140721b2f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v5415;

    // 0x140721b55: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t501;
    *(uint8_t*)0x7fff001fedde = t502;
    *(uint8_t*)0x7fff001feddd = t503;
    *(uint8_t*)0x7fff001feddc = t504;
    *(uint8_t*)0x7fff001feddb = t505;
    *(uint8_t*)0x7fff001fedda = t506;
    *(uint8_t*)0x7fff001fedd9 = t507;
    *(uint64_t*)0x7fff001fedd8 = v5477;

    // 0x140721b66: cmp r11, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x140721b9d: mov dword ptr [r12 + rcx], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140721ba1: and r9d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x140721ba4: mov dword ptr [rbp - 0x14], r9d
    *(uint8_t*)0x7fff001fee1f = t510;
    *(uint8_t*)0x7fff001fee1e = t511;
    *(uint8_t*)0x7fff001fee1d = t512;
    *(uint8_t*)0x7fff001fee1c = t513;
    *(uint32_t*)0x7fff001fee1c = v5648;

    // 0x140721bbc: cmp r11, rcx
    *(bytes<0>*)<sym> = t514;

    // 0x140721bc7: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint32_t*)0x7fff001fed8c = t516;

    // 0x140721bd0: and ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x140721c09: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5778;

    // 0x140721ca3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x1b;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v5945;

    // 0x140721dd0: cmp r10, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x140721ddb: and ecx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x140721de0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v6308;

    // 0x140721eec: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6616;

    // 0x140721eff: and ecx, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x140721f05: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t528;
    *(uint8_t*)0x7fff001fedd6 = t529;
    *(uint8_t*)0x7fff001fedd5 = t530;
    *(uint8_t*)0x7fff001fedd4 = t531;
    *(uint8_t*)0x7fff001fedd3 = t532;
    *(uint8_t*)0x7fff001fedd2 = t533;
    *(uint8_t*)0x7fff001fedd1 = t534;
    *(uint64_t*)0x7fff001fedd0 = v6645;

    // 0x140721f38: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t535;
    *(uint8_t*)0x7fff001fedc6 = t536;
    *(uint8_t*)0x7fff001fedc5 = t537;
    *(uint8_t*)0x7fff001fedc4 = t538;
    *(uint8_t*)0x7fff001fedc3 = t539;
    *(uint8_t*)0x7fff001fedc2 = t540;
    *(uint8_t*)0x7fff001fedc1 = t541;
    *(uint64_t*)0x7fff001fedc0 = v6716;

    // 0x140722056: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7054;

    // 0x1407220e9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140722134: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140722175: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7356;

    // 0x14072218d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072219c: movzx ecx, cl
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x14072219f: and ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1407221a4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v7425;

    // 0x1407222ee: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7819;

    // 0x14072230f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7868;

    // 0x1407223c9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t552;
    *(uint8_t*)0x7fff001fedae = t553;
    *(uint8_t*)0x7fff001fedad = t554;
    *(uint8_t*)0x7fff001fedac = t555;
    *(uint8_t*)0x7fff001fedab = t556;
    *(uint8_t*)0x7fff001fedaa = t557;
    *(uint8_t*)0x7fff001feda9 = t558;
    *(uint64_t*)0x7fff001feda8 = v8096;

    // 0x1407223d3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t559;
    *(uint8_t*)0x7fff001fedb6 = t560;
    *(uint8_t*)0x7fff001fedb5 = t561;
    *(uint8_t*)0x7fff001fedb4 = t562;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v8111;

    // 0x1407223ec: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t566;
    *(uint8_t*)0x7fff001fedbe = t567;
    *(uint8_t*)0x7fff001fedbd = t568;
    *(uint8_t*)0x7fff001fedbc = t569;
    *(uint8_t*)0x7fff001fedbb = t570;
    *(uint8_t*)0x7fff001fedba = t571;
    *(uint8_t*)0x7fff001fedb9 = t572;
    *(uint64_t*)0x7fff001fedb8 = v8142;

    // 0x14072246e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t573;
    *(uint8_t*)0x7fff001feda6 = t574;
    *(uint8_t*)0x7fff001feda5 = t575;
    *(uint8_t*)0x7fff001feda4 = t576;
    *(uint8_t*)0x7fff001feda3 = t577;
    *(uint8_t*)0x7fff001feda2 = t578;
    *(uint8_t*)0x7fff001feda1 = t579;
    *(uint64_t*)0x7fff001feda0 = v8328;

    // 0x14072247c: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t573;
    *(uint8_t*)0x7fff001fee46 = t574;
    *(uint8_t*)0x7fff001fee45 = t575;
    *(uint8_t*)0x7fff001fee44 = t576;
    *(uint8_t*)0x7fff001fee43 = t577;
    *(uint8_t*)0x7fff001fee42 = t578;
    *(uint8_t*)0x7fff001fee41 = t579;
    *(uint64_t*)0x7fff001fee40 = v8328;

    // 0x14072247f: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v8310;

    // 0x140722518: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v8554;

    // 0x14072256d: xor edx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x140722591: imul eax, edx
    *(bytes<0>*)<sym> = t595;

    // 0x140722594: xor ebx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x140722596: imul r13d, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x14072259a: xor r13d, eax
    *(bytes<0>*)<sym> = t598;

    // 0x1407225cf: mov ecx, r13d
    *(bytes<0>*)<sym> = t599;

    // 0x140722616: movzx ecx, bl
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x14072261b: and ebx, 0x1f
    *(bytes<0>*)<sym> = t602;

    // 0x140722627: imul edx, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x140722656: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9022;

    // 0x1407226a0: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t604;
    *(uint8_t*)0x7fff001fef3e = t605;
    *(uint8_t*)0x7fff001fef3d = t606;
    *(uint8_t*)0x7fff001fef3c = t607;
    *(uint8_t*)0x7fff001fef3b = t608;
    *(uint8_t*)0x7fff001fef3a = t609;
    *(uint8_t*)0x7fff001fef39 = t610;
    *(uint64_t*)0x7fff001fef38 = v9095;

    // 0x1407226b2: mov qword ptr [r10 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t611;
    *(uint8_t*)0x7fff001fef46 = t612;
    *(uint8_t*)0x7fff001fef45 = t613;
    *(uint8_t*)0x7fff001fef44 = t614;
    *(uint8_t*)0x7fff001fef43 = t615;
    *(uint8_t*)0x7fff001fef42 = t616;
    *(uint8_t*)0x7fff001fef41 = t617;
    *(uint64_t*)0x7fff001fef40 = v9118;

    // 0x140722766: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t618;
    *(uint8_t*)0x7fff001fefb6 = t619;
    *(uint8_t*)0x7fff001fefb5 = t620;
    *(uint8_t*)0x7fff001fefb4 = t621;
    *(uint8_t*)0x7fff001fefb3 = t622;
    *(uint8_t*)0x7fff001fefb2 = t623;
    *(uint8_t*)0x7fff001fefb1 = t624;
    *(uint64_t*)0x7fff001fefb0 = v9375;

    // 0x1407227b1: mov qword ptr [r10 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t625;
    *(uint8_t*)0x7fff001fefde = t626;
    *(uint8_t*)0x7fff001fefdd = t627;
    *(uint8_t*)0x7fff001fefdc = t628;
    *(uint8_t*)0x7fff001fefdb = t629;
    *(uint8_t*)0x7fff001fefda = t630;
    *(uint8_t*)0x7fff001fefd9 = t631;
    *(uint64_t*)0x7fff001fefd8 = v9452;

    // 0x1404896ac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1404896b1;

    // 0x1404896b9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1404896bd;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v9689;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v9721;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v9719;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;
```

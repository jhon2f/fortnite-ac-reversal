# Devirtualized pseudocode — chain driver_14045884b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045884b` |
| seed | `0xa10a22e6808c09b0` |
| insns_emulated | `4000` |
| expected_insns | `1535` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b3f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1435 |
| raw mem_writes | 6238 |
| stmts after lifting | 2947 |
| constant-only writes before fold | 1681 |
| constant-only writes after fold  | 1681 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1009 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b3f9
```

## CSE common sub-expressions

```
    t1 = (v3399 + v2051)
    t2 = (v4351 * v4051)
    t3 = (v4359 & v4357)
    t4 = (v4381 & v4357)
    t5 = (v4399 >> 0x24)
    t6 = zext<?>(v4430)
    t7 = concat(0x0, (((~(v4448) & ~(v4452)) == 1) ? 0x1 : 0x0))
    t8 = (v4456 + 0xc)
    t9 = (v4458 & v4357)
   t10 = zext<?>(v4481)
   t11 = (v4482 << 0x24)
   t12 = (v4490 | v4466)
   t13 = concat(extract<63:8>(v4431), 0x1)
   t14 = (v4513 - v4497)
   t15 = concat(extract<63:8>(v4536), 0x0)
   t16 = (v5634 + v5647)
   t17 = (v5649 & v5651)
   t18 = (v5647 + v5634)
   t19 = (v5660 + 0xc)
   t20 = (v5668 & v5651)
   t21 = zext<?>(v5690)
   t22 = concat(0x0, (((~(v5708) & ~(v5712)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v5724)
   t24 = (v5725 << 0x24)
   t25 = (v5733 | v5676)
   t26 = (v5620 - v5740)
   t27 = zext<?>(v5789)
   t28 = concat(extract<63:8>(v5790), 0x0)
   t29 = zext<?>(v5799)
   t30 = zext<?>(v5806)
   t31 = concat(extract<63:8>(v5800), -(extract<7:0>((v5792 + v5792))))
   t32 = zext<?>(v5817)
   t33 = concat(extract<63:8>(v5818), 0x0)
   t34 = concat(extract<63:8>(v5804), 0x0)
   t35 = zext<?>(v5859)
   t36 = concat(extract<63:8>(v5860), 0x0)
   t37 = zext<?>(v5891)
   t38 = concat(extract<63:8>(v5800), (-(extract<7:0>((v5792 + v5792))) & 0x7))
   t39 = concat(0x0, (((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0))
   t40 = concat(extract<63:8>(v5892), 0x0)
   t41 = zext<?>(v5936)
   t42 = concat(extract<63:8>(v5892), -((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)))
   t43 = zext<?>(v5955)
   t44 = concat(extract<63:8>(v5892), (-((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) << 0x3))
   t45 = concat(extract<63:8>(v5892), ((-((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) << 0x3) | (-(extract<7:0>((v5792 + v5792))) & 0x7)))
   t46 = concat(extract<63:8>(v5937), 0x0)
   t47 = concat(extract<63:8>(v5956), (-((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) & 0x7))
   t48 = concat(extract<63:8>(v5956), (((~(v6056) & ~(v6060)) == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, -((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)))
   t50 = concat(0x6aef2683a7517c, ((v6085 == 1) ? 0x1 : 0x0))
   t51 = concat(0x6aef2683a7517c, (((v6085 == 1) ? 0x1 : 0x0) & (((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)))
   t52 = concat(0x6aef2683a7517c, ((((v6085 == 1) ? 0x1 : 0x0) & (((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) | (((~(v6056) & ~(v6060)) == 1) ? 0x1 : 0x0)))
   t53 = (v6216 ^ v6212)
   t54 = (v6218 * v6212)
   t55 = (v6229 >> 0x3c)
   t56 = (v6247 >> 0x20)
   t57 = zext<?>(v6258)
   t58 = (v6251 >> (zext<64>(extract<7:0>(v6231)) & 0x3f))
   t59 = (v6289 ^ v6287)
   t60 = (v6291 * v6287)
   t61 = (v6302 >> 0x3c)
   t62 = (v6311 >> 0x20)
   t63 = zext<?>(v6322)
   t64 = (v6315 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
   t65 = (v6261 ^ v6225)
   t66 = (v6332 * v6212)
   t67 = (v6325 ^ v6298)
   t68 = (v6343 * v6287)
   t69 = (v6358 ^ v6356)
   t70 = (v6360 * v6356)
   t71 = (v6371 >> 0x3c)
   t72 = (v6380 >> 0x20)
   t73 = zext<?>(v6391)
   t74 = (v6384 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
   t75 = (v6394 ^ v6367)
   t76 = (v6401 * v6356)
   t77 = (v6408 ^ v6339)
   t78 = (v6419 ^ v6412)
   t79 = (v6430 ^ v6428)
   t80 = (v6432 * v6428)
   t81 = (v6443 >> 0x3c)
   t82 = (v6452 >> 0x20)
   t83 = zext<?>(v6463)
   t84 = (v6456 >> (zext<64>(extract<7:0>(v6445)) & 0x3f))
   t85 = (v6466 ^ v6439)
   t86 = (v6473 * v6428)
   t87 = (v6480 ^ v6339)
   t88 = (v6491 ^ v6484)
   t89 = concat(0x0, -(((((v6085 == 1) ? 0x1 : 0x0) & (((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) | (((~(v6056) & ~(v6060)) == 1) ? 0x1 : 0x0))))
   t90 = concat(0x0, (-(((((v6085 == 1) ? 0x1 : 0x0) & (((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) | (((~(v6056) & ~(v6060)) == 1) ? 0x1 : 0x0))) << 0x6))
   t91 = concat(extract<63:8>(v5892), (((-((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) << 0x3) | (-(extract<7:0>((v5792 + v5792))) & 0x7)) & 0x3f))
   t92 = concat(extract<63:8>(v5892), ((((-((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) << 0x3) | (-(extract<7:0>((v5792 + v5792))) & 0x7)) & 0x3f) | (-(((((v6085 == 1) ? 0x1 : 0x0) & (((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) | (((~(v6056) & ~(v6060)) == 1) ? 0x1 : 0x0))) << 0x6)))
   t93 = (v6354 ^ v6339)
   t94 = (v6572 + v6554)
   t95 = (v6493 | v6421)
   t96 = concat(0x0, ((v6594 == 1) ? 0x1 : 0x0))
   t97 = (v6600 ^ v6598)
   t98 = (v6602 * v6598)
   t99 = (v6613 >> 0x3c)
  t100 = (v6622 >> 0x20)
  t101 = zext<?>(v6633)
  t102 = (v6626 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
  t103 = (v6636 ^ v6609)
  t104 = (v6643 * v6598)
  t105 = (v6650 ^ v6339)
  t106 = concat(0x0, ((v6676 == 1) ? 0x1 : 0x0))
  t107 = (v6684 ^ v6682)
  t108 = (v6688 * v6682)
  t109 = (v6699 >> 0x3c)
  t110 = (v6727 >> 0x1e)
  t111 = zext<?>(v6738)
  t112 = (v6731 >> (zext<64>(extract<7:0>(v6701)) & 0x3f))
  t113 = zext<?>(v6748)
  t114 = (v6741 ^ v6695)
  t115 = (v6769 * v6682)
  t116 = (v6782 ^ v6780)
  t117 = (v6784 * v6780)
  t118 = (v6795 >> 0x3c)
  t119 = (v6804 >> 0x1e)
  t120 = zext<?>(v6815)
  t121 = (v6808 >> (zext<64>(extract<7:0>(v6797)) & 0x3f))
  t122 = (v6818 ^ v6791)
  t123 = (v6825 * v6780)
  t124 = (v6776 ^ v6832)
  t125 = (v6843 ^ v6836)
  t126 = (v6854 ^ v6852)
  t127 = (v6856 * v6852)
  t128 = (v6867 >> 0x3c)
  t129 = (v6876 >> 0x1e)
  t130 = zext<?>(v6887)
  t131 = (v6880 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t132 = (v6890 ^ v6863)
  t133 = (v6897 * v6852)
  t134 = (v6904 ^ v6832)
  t135 = (v6915 ^ v6908)
  t136 = (v6574 * v6756)
  t137 = (v6939 - v6924)
  t138 = (v6917 | v6845)
  t139 = concat(extract<63:8>(v6845), ((v6971 == 1) ? 0x1 : 0x0))
  t140 = (v6977 ^ v6975)
  t141 = (v6979 * v6975)
  t142 = (v6990 >> 0x3c)
  t143 = (v6999 >> 0x1e)
  t144 = zext<?>(v7010)
  t145 = (v7003 >> (zext<64>(extract<7:0>(v6992)) & 0x3f))
  t146 = (v7013 ^ v6986)
  t147 = (v7028 * v6975)
  t148 = concat(extract<63:8>(v6845), 0x0)
  t149 = (v7035 ^ v6832)
  t150 = concat(0x0, ((v7068 == 1) ? 0x1 : 0x0))
  t151 = (v6686 ^ v7074)
  t152 = (v7076 * v7074)
  t153 = (v7087 >> 0x3c)
  t154 = (v7096 >> 0x1e)
  t155 = zext<?>(v7107)
  t156 = (v7100 >> (zext<64>(extract<7:0>(v7089)) & 0x3f))
  t157 = (v7110 ^ v7083)
  t158 = (v7139 * v7074)
  t159 = (v7146 ^ v6832)
  t160 = (v7176 - v7168)
  t161 = (v7186 + v7178)
  t162 = (v7200 ^ v7196)
  t163 = (v7202 * v7196)
  t164 = (v7213 >> 0x3c)
  t165 = (v7222 >> 0x1e)
  t166 = zext<?>(v7233)
  t167 = (v7226 >> (zext<64>(extract<7:0>(v7215)) & 0x3f))
  t168 = (v7236 ^ v7209)
  t169 = (v7252 ^ v7250)
  t170 = (v7254 * v7250)
  t171 = (v7265 >> 0x3c)
  t172 = (v7274 >> 0x1e)
  t173 = zext<?>(v7285)
  t174 = (v7278 >> (zext<64>(extract<7:0>(v7267)) & 0x3f))
  t175 = (v7243 * v7196)
  t176 = (v7288 ^ v7261)
  t177 = (v7299 * v7250)
  t178 = (v7295 ^ v7306)
  t179 = (v7319 ^ v7317)
  t180 = (v7321 * v7317)
  t181 = (v7332 >> 0x3c)
  t182 = (v7341 >> 0x1e)
  t183 = zext<?>(v7352)
  t184 = (v7345 >> (zext<64>(extract<7:0>(v7334)) & 0x3f))
  t185 = (v7362 ^ v7310)
  t186 = (v7355 ^ v7328)
  t187 = (v7371 * v7317)
  t188 = (v7378 ^ v7306)
  t189 = (v7389 ^ v7382)
  t190 = (v7391 | v7364)
  t191 = concat(extract<63:8>(v7310), ((v7407 == 1) ? 0x1 : 0x0))
  t192 = (v7413 ^ v7411)
  t193 = (v7415 * v7411)
  t194 = (v7426 >> 0x3c)
  t195 = (v7435 >> 0x1e)
  t196 = zext<?>(v7446)
  t197 = (v7439 >> (zext<64>(extract<7:0>(v7428)) & 0x3f))
  t198 = concat(extract<63:8>(v7310), 0x0)
  t199 = (v7449 ^ v7422)
  t200 = (v7463 * v7411)
  t201 = (v7470 ^ v7306)
  t202 = concat(0x0, ((v7496 == 1) ? 0x1 : 0x0))
  t203 = (v7504 ^ v7502)
  t204 = (v7506 * v7502)
  t205 = (v7517 >> 0x3c)
  t206 = (v7526 >> 0x1e)
  t207 = zext<?>(v7537)
  t208 = (v7530 >> (zext<64>(extract<7:0>(v7519)) & 0x3f))
  t209 = (v7540 ^ v7513)
  t210 = (v7567 * v7502)
  t211 = (v7574 ^ v7306)
  t212 = (v7604 - v7596)
  t213 = (v7614 + v7606)
  t214 = (v7643 - v7641)
  t215 = (v7756 - v7596)
  t216 = (v7787 + v7779)
  t217 = (v7870 - v7596)
  t218 = (v7910 + v7902)
  t219 = (v7920 + v4038)
  t220 = (v7999 - v7997)
  t221 = -(v8009)
  t222 = (v8019 * v8001)
  t223 = (v8001 - v8021)
  t224 = (v8033 - v8021)
  t225 = (v8021 + v7997)
  t226 = (v8053 + v8025)
  t227 = (v8067 + v8035)
  t228 = (v7989 + v8077)
  t229 = (v8035 + v8115)
  t230 = (v8117 + v4876)
  t231 = (v8315 - v8317)
  t232 = (v8327 + v8317)
  t233 = (v8354 - v8051)
  t234 = (v8366 + v8358)
  t235 = (v8376 - v8051)
  t236 = (v8378 + v8388)
  t237 = (v8415 + v8407)
  t238 = (v8838 + v8427)
  t239 = (v8888 + v8872)
  t240 = (v8927 * v6749)
  t241 = (v8917 + v8929)
  t242 = -(v8963)
  t243 = (v8919 - v8989)
  t244 = (v9023 - v9005)
  t245 = (v9550 - v9500)
  t246 = (v9552 + v9560)
  t247 = (v9595 * v9562)
  t248 = (0x2b34c + (v9701 + v9703))
  t249 = (v9500 + v9602)
  t250 = (v9855 - v9862)
  t251 = (v9870 + v9878)
  t252 = (v9880 + v9890)
  t253 = (v9562 - v9602)
  t254 = (v9933 + v9925)
  t255 = (v10040 - v10042)
  t256 = -(v10066)
  t257 = (v10076 - v10078)
  t258 = (v10088 + v10080)
  t259 = (v10098 + v7578)
  t260 = (v10100 + v10114)
  t261 = (v10146 + v10138)
  t262 = (v10114 + v7852)
  t263 = (v10186 + v10178)
  t264 = (v10058 + v10078)
  t265 = (v10228 + v10220)
  t266 = (v10263 + v7150)
  t267 = (v10290 * v10292)
  t268 = (v10298 * v10292)
  t269 = (v9701 + v10300)
  t270 = (v10324 + v10316)
  t271 = (v10346 + v10338)
  t272 = (v10360 + v10368)
  t273 = (v10384 + v10376)
  t274 = (v10398 + v10368)
  t275 = (v10294 + v4090)
  t276 = (v10474 + v10466)
  t277 = (v10476 + v9705)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2403)
  t342 = extract<55:48>(v2403)
  t343 = extract<47:40>(v2403)
  t344 = extract<39:32>(v2403)
  t345 = extract<31:24>(v2403)
  t346 = extract<23:16>(v2403)
  t347 = extract<15:8>(v2403)
  t348 = extract<63:56>(v2059)
  t349 = extract<55:48>(v2059)
  t350 = extract<47:40>(v2059)
  t351 = extract<39:32>(v2059)
  t352 = extract<31:24>(v2059)
  t353 = extract<23:16>(v2059)
  t354 = extract<15:8>(v2059)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = extract<63:56>(v3409)
  t363 = extract<55:48>(v3409)
  t364 = extract<47:40>(v3409)
  t365 = extract<39:32>(v3409)
  t366 = extract<31:24>(v3409)
  t367 = extract<23:16>(v3409)
  t368 = extract<15:8>(v3409)
  t369 = extract<63:56>(v4051)
  t370 = extract<55:48>(v4051)
  t371 = extract<47:40>(v4051)
  t372 = extract<39:32>(v4051)
  t373 = extract<31:24>(v4051)
  t374 = extract<23:16>(v4051)
  t375 = extract<15:8>(v4051)
  t376 = extract<63:56>(v4064)
  t377 = extract<55:48>(v4064)
  t378 = extract<47:40>(v4064)
  t379 = extract<39:32>(v4064)
  t380 = extract<31:24>(v4064)
  t381 = extract<23:16>(v4064)
  t382 = extract<15:8>(v4064)
  t383 = extract<63:56>(v4077)
  t384 = extract<55:48>(v4077)
  t385 = extract<47:40>(v4077)
  t386 = extract<39:32>(v4077)
  t387 = extract<31:24>(v4077)
  t388 = extract<23:16>(v4077)
  t389 = extract<15:8>(v4077)
  t390 = extract<63:56>(v4103)
  t391 = extract<55:48>(v4103)
  t392 = extract<47:40>(v4103)
  t393 = extract<39:32>(v4103)
  t394 = extract<31:24>(v4103)
  t395 = extract<23:16>(v4103)
  t396 = extract<15:8>(v4103)
  t397 = extract<63:56>(v4142)
  t398 = extract<55:48>(v4142)
  t399 = extract<47:40>(v4142)
  t400 = extract<39:32>(v4142)
  t401 = extract<31:24>(v4142)
  t402 = extract<23:16>(v4142)
  t403 = extract<15:8>(v4142)
  t404 = extract<63:56>(v4361)
  t405 = extract<55:48>(v4361)
  t406 = extract<47:40>(v4361)
  t407 = extract<39:32>(v4361)
  t408 = extract<31:24>(v4361)
  t409 = extract<23:16>(v4361)
  t410 = extract<15:8>(v4361)
  t411 = extract<63:56>(v4353)
  t412 = extract<55:48>(v4353)
  t413 = extract<47:40>(v4353)
  t414 = extract<39:32>(v4353)
  t415 = extract<31:24>(v4353)
  t416 = extract<23:16>(v4353)
  t417 = extract<15:8>(v4353)
  t418 = extract<63:56>(v4412)
  t419 = extract<55:48>(v4412)
  t420 = extract<47:40>(v4412)
  t421 = extract<39:32>(v4412)
  t422 = extract<31:24>(v4412)
  t423 = extract<23:16>(v4412)
  t424 = extract<15:8>(v4412)
  t425 = extract<31:0>(v4412)
  t426 = (v4368 - v4383)
  t427 = (v4466 - 0xc)
  t428 = ((extract<31:0>(v4454) + v4430) + zext<?>(v4475))
  t429 = extract<63:56>(v4536)
  t430 = extract<55:48>(v4536)
  t431 = extract<47:40>(v4536)
  t432 = extract<39:32>(v4536)
  t433 = extract<31:24>(v4536)
  t434 = extract<23:16>(v4536)
  t435 = extract<15:8>(v4536)
  t436 = (0xa961487 + extract<31:0>(v4412))
  t437 = (v4361 - v5653)
  t438 = (v5676 - v5653)
  t439 = ((extract<31:0>(v5714) + v5690) + zext<?>(v5718))
  t440 = extract<63:56>(v5740)
  t441 = extract<55:48>(v5740)
  t442 = extract<47:40>(v5740)
  t443 = extract<39:32>(v5740)
  t444 = extract<31:24>(v5740)
  t445 = extract<23:16>(v5740)
  t446 = extract<15:8>(v5740)
  t447 = extract<63:56>(v5766)
  t448 = extract<55:48>(v5766)
  t449 = extract<47:40>(v5766)
  t450 = extract<39:32>(v5766)
  t451 = extract<31:24>(v5766)
  t452 = extract<23:16>(v5766)
  t453 = extract<15:8>(v5766)
  t454 = extract<31:0>(v5787)
  t455 = extract<31:0>((v5792 + v5792))
  t456 = extract<31:0>(v5862)
  t457 = (-(extract<7:0>((v5792 + v5792))) & 0x7)
  t458 = extract<31:0>(v5928)
  t459 = extract<31:0>(v5947)
  t460 = (-((((~(v5920) & ~(v5924)) == 1) ? 0x1 : 0x0)) & 0x7)
  t461 = extract<31:0>(v6231)
  t462 = extract<31:0>(v6304)
  t463 = extract<31:0>(v6373)
  t464 = extract<31:0>(v6445)
  t465 = extract<63:56>(v6554)
  t466 = extract<55:48>(v6554)
  t467 = extract<47:40>(v6554)
  t468 = extract<39:32>(v6554)
  t469 = extract<31:24>(v6554)
  t470 = extract<23:16>(v6554)
  t471 = extract<15:8>(v6554)
  t472 = extract<31:0>(v6615)
  t473 = (v6654 - v6661)
  t474 = extract<31:0>(v6701)
  t475 = (extract<31:0>(v6680) & extract<31:0>(v6596))
  t476 = extract<63:56>(v6749)
  t477 = extract<55:48>(v6749)
  t478 = extract<47:40>(v6749)
  t479 = extract<39:32>(v6749)
  t480 = extract<31:24>(v6748)
  t481 = extract<23:16>(v6748)
  t482 = extract<15:8>(v6748)
  t483 = extract<31:0>(v6797)
  t484 = extract<31:0>(v6869)
  t485 = extract<31:0>(v6992)
  t486 = (v7046 - v7053)
  t487 = extract<31:0>(v7089)
  t488 = extract<63:56>(v7150)
  t489 = extract<55:48>(v7150)
  t490 = extract<47:40>(v7150)
  t491 = extract<39:32>(v7150)
  t492 = extract<31:24>(v7150)
  t493 = extract<23:16>(v7150)
  t494 = extract<15:8>(v7150)
  t495 = extract<31:0>(v7215)
  t496 = extract<31:0>(v7267)
  t497 = extract<31:0>(v7334)
  t498 = extract<31:0>(v7428)
  t499 = (v7474 - v7481)
  t500 = extract<31:0>(v7519)
  t501 = extract<63:56>(v7578)
  t502 = extract<55:48>(v7578)
  t503 = extract<47:40>(v7578)
  t504 = extract<39:32>(v7578)
  t505 = extract<31:24>(v7578)
  t506 = extract<23:16>(v7578)
  t507 = extract<15:8>(v7578)
  t508 = extract<63:56>(v7959)
  t509 = extract<55:48>(v7959)
  t510 = extract<47:40>(v7959)
  t511 = extract<39:32>(v7959)
  t512 = extract<31:24>(v7959)
  t513 = extract<23:16>(v7959)
  t514 = extract<15:8>(v7959)
  t515 = extract<63:56>(v8269)
  t516 = extract<55:48>(v8269)
  t517 = extract<47:40>(v8269)
  t518 = extract<39:32>(v8269)
  t519 = extract<31:24>(v8269)
  t520 = extract<23:16>(v8269)
  t521 = extract<15:8>(v8269)
  t522 = extract<63:56>(v8331)
  t523 = extract<55:48>(v8331)
  t524 = extract<47:40>(v8331)
  t525 = extract<39:32>(v8331)
  t526 = extract<31:24>(v8331)
  t527 = extract<23:16>(v8331)
  t528 = extract<15:8>(v8331)
  t529 = extract<63:56>(v8896)
  t530 = extract<55:48>(v8896)
  t531 = extract<47:40>(v8896)
  t532 = extract<39:32>(v8896)
  t533 = extract<31:24>(v8896)
  t534 = extract<23:16>(v8896)
  t535 = extract<15:8>(v8896)
  t536 = extract<63:56>(v9191)
  t537 = extract<55:48>(v9191)
  t538 = extract<47:40>(v9191)
  t539 = extract<39:32>(v9191)
  t540 = extract<31:24>(v9191)
  t541 = extract<23:16>(v9191)
  t542 = extract<15:8>(v9191)
  t543 = extract<63:56>(v9705)
  t544 = extract<55:48>(v9705)
  t545 = extract<47:40>(v9705)
  t546 = extract<39:32>(v9705)
  t547 = extract<31:24>(v9705)
  t548 = extract<23:16>(v9705)
  t549 = extract<15:8>(v9705)
  t550 = extract<63:56>(v9731)
  t551 = extract<55:48>(v9731)
  t552 = extract<47:40>(v9731)
  t553 = extract<39:32>(v9731)
  t554 = extract<31:24>(v9731)
  t555 = extract<23:16>(v9731)
  t556 = extract<15:8>(v9731)
  t557 = extract<63:56>(v9744)
  t558 = extract<55:48>(v9744)
  t559 = extract<47:40>(v9744)
  t560 = extract<39:32>(v9744)
  t561 = extract<31:24>(v9744)
  t562 = extract<23:16>(v9744)
  t563 = extract<15:8>(v9744)
  t564 = extract<63:56>(v8864)
  t565 = extract<55:48>(v8864)
  t566 = extract<47:40>(v8864)
  t567 = extract<39:32>(v8864)
  t568 = extract<31:24>(v8864)
  t569 = extract<23:16>(v8864)
  t570 = extract<15:8>(v8864)
  t571 = extract<63:56>(v9768)
  t572 = extract<55:48>(v9768)
  t573 = extract<47:40>(v9768)
  t574 = extract<39:32>(v9768)
  t575 = extract<31:24>(v9768)
  t576 = extract<23:16>(v9768)
  t577 = extract<15:8>(v9768)
  t578 = extract<63:56>(v9781)
  t579 = extract<55:48>(v9781)
  t580 = extract<47:40>(v9781)
  t581 = extract<39:32>(v9781)
  t582 = extract<31:24>(v9781)
  t583 = extract<23:16>(v9781)
  t584 = extract<15:8>(v9781)
  t585 = extract<63:56>(v9949)
  t586 = extract<55:48>(v9949)
  t587 = extract<47:40>(v9949)
  t588 = extract<39:32>(v9949)
  t589 = extract<31:24>(v9949)
  t590 = extract<23:16>(v9949)
  t591 = extract<15:8>(v9949)
  t592 = extract<63:56>(v10242)
  t593 = extract<55:48>(v10242)
  t594 = extract<47:40>(v10242)
  t595 = extract<39:32>(v10242)
  t596 = extract<31:24>(v10242)
  t597 = extract<23:16>(v10242)
  t598 = extract<15:8>(v10242)
  t599 = extract<63:56>(v10271)
  t600 = extract<55:48>(v10271)
  t601 = extract<47:40>(v10271)
  t602 = extract<39:32>(v10271)
  t603 = extract<31:24>(v10271)
  t604 = extract<23:16>(v10271)
  t605 = extract<15:8>(v10271)
  t606 = extract<7:0>(v10550)
  t607 = (0x2 * extract<7:0>(v10550))
  t608 = (0x3 * extract<7:0>(v10550))
  t609 = (0x4 * extract<7:0>(v10550))
  t610 = (0x5 * extract<7:0>(v10550))
  t611 = (0x6 * extract<7:0>(v10550))
  t612 = (0x7 * extract<7:0>(v10550))
  t613 = (0x8 * extract<7:0>(v10550))
  t614 = (0x9 * extract<7:0>(v10550))
  t615 = (0xa * extract<7:0>(v10550))
  t616 = (0xb * extract<7:0>(v10550))
  t617 = (0xc * extract<7:0>(v10550))
  t618 = (0xd * extract<7:0>(v10550))
  t619 = (0xe * extract<7:0>(v10550))
  t620 = (0xf * extract<7:0>(v10550))
  t621 = (0x10 * extract<7:0>(v10550))
  t622 = (0x11 * extract<7:0>(v10550))
  t623 = (0x12 * extract<7:0>(v10550))
  t624 = (0x13 * extract<7:0>(v10550))
  t625 = (0x14 * extract<7:0>(v10550))
  t626 = (0x15 * extract<7:0>(v10550))
  t627 = (0x16 * extract<7:0>(v10550))
  t628 = (0x17 * extract<7:0>(v10550))
  t629 = (0x18 * extract<7:0>(v10550))
  t630 = (0x19 * extract<7:0>(v10550))
  t631 = (0x1a * extract<7:0>(v10550))
  t632 = (0x1b * extract<7:0>(v10550))
  t633 = (0x1c * extract<7:0>(v10550))
  t634 = (0x1d * extract<7:0>(v10550))
  t635 = (0x1e * extract<7:0>(v10550))
  t636 = (0x1f * extract<7:0>(v10550))
  t637 = (0x20 * extract<7:0>(v10550))
  t638 = (0x21 * extract<7:0>(v10550))
  t639 = (0x22 * extract<7:0>(v10550))
  t640 = (0x23 * extract<7:0>(v10550))
  t641 = (0x24 * extract<7:0>(v10550))
  t642 = (0x25 * extract<7:0>(v10550))
  t643 = (0x26 * extract<7:0>(v10550))
  t644 = (0x27 * extract<7:0>(v10550))
  t645 = (0x28 * extract<7:0>(v10550))
  t646 = (0x29 * extract<7:0>(v10550))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ba3062: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416c7bfa: mov rbp, rsp
    rbp = v2770;

    // 0x1416c7c0b: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1416c7c13: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1416c7c42: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1416c7c65: mov rax, r14
    rax = v2875;

    // 0x1416c7c89: mov r8, rax
    r8 = v2914;

    // 0x1416c7c8c: mov r11, rax
    r11 = v2914;

    // 0x1416c7c8f: xor r8, rsi
    r8 = v2916;

    // 0x1416c7c96: mov rax, r8
    rax = v2929;

    // 0x1416c7ca5: mov r9, r8
    r9 = v2929;

    // 0x1416c7caf: shr r9, cl
    r9 = v2963;

    // 0x1416c7cb5: mov r13, r9
    r13 = v2979;

    // 0x1416c7cc2: mov r10, r11
    r10 = v2920;

    // 0x1416c7cc5: xor r10, r9
    r10 = v2988;

    // 0x1416c7ccc: mov rax, r10
    rax = v2999;

    // 0x1416c7cd3: mov r8, r10
    r8 = v2999;

    // 0x1416c7cf8: mov r9, r11
    r9 = v2920;

    // 0x1416c7cff: xor r9, rsi
    r9 = v3054;

    // 0x1416c7d06: mov rax, r9
    rax = v3076;

    // 0x1416c7d0d: mov r10, r9
    r10 = v3076;

    // 0x1416c7d64: mov r8, r11
    r8 = v2920;

    // 0x1416c7d67: xor r8, rsi
    r8 = v3185;

    // 0x1416c7d6e: mov rax, r8
    rax = v3196;

    // 0x1416c7d75: mov r9, r8
    r9 = v3196;

    // 0x1416c7dab: mov rax, r15
    rax = v2803;

    // 0x1416c7dce: mov r10, rax
    r10 = v3316;

    // 0x1416c7dd5: add r11, r12
    r11 = v3306;

    // 0x1416c7dd8: mov r9, qword ptr [rbp - 0x10]
    r9 = v2838;

    // 0x1416c7dfe: mov rsi, rcx
    rsi = v3367;

    // 0x1416c7e08: mov rcx, rax
    rcx = v3376;

    // 0x1416c7e0e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2673;

    // 0x1416c7e15: add rcx, qword ptr [rdx + 0xe8]
    rcx = t1;

    // 0x1416c7e53: mov rdi, rdx
    rdi = v3468;

    // 0x1416c7e5a: mov rcx, r13
    rcx = v3273;

    // 0x1416c7e7b: mov rcx, rsi
    rcx = v3384;

    // 0x1416c7e81: sub rcx, rdx
    rcx = v3528;

    // 0x1416c7e98: add rsi, rax
    rsi = v3546;

    // 0x1416c7e9e: add r8, rdx
    r8 = v3574;

    // 0x1416c7ea5: add r8, rsi
    r8 = v3582;

    // 0x1416c7ea8: mov r14, qword ptr [rbp - 0x68]
    r14 = v2851;

    // 0x1416c7eac: mov rax, r14
    rax = v3602;

    // 0x1416c7ec4: mov rcx, rax
    rcx = v3617;

    // 0x1416c7ee4: mov rdi, rdx
    rdi = v3638;

    // 0x1416c7ee7: add rax, rcx
    rax = v3622;

    // 0x1416c7f16: mov r10, rax
    r10 = v3644;

    // 0x1416c7f1d: mov r9, rax
    r9 = v3644;

    // 0x1416c7f64: mov r12, rax
    r12 = v3644;

    // 0x1416c7fd2: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x1416c7fd9: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1416c7fe3: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x1416c7fee: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1416c7ff9: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1416c8007: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1416c8015: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1416c803c: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1416c807b: mov r10, qword ptr [rbp - 0x10]
    r10 = v2838;

    // 0x1416c8083: add rax, rsi
    rax = v4029;

    // 0x1416c809e: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2805;

    // 0x1416c80a5: mov r13, qword ptr [rbp - 0x38]
    r13 = v3277;

    // 0x1416c80c6: mov r9, qword ptr [rbp - 0x30]
    r9 = v2875;

    // 0x1416c80ca: mov rdx, r9
    rdx = v4271;

    // 0x1416c80e5: sub rcx, rax
    rcx = v4297;

    // 0x1416c80f5: mov r15, qword ptr [rbp - 0x50]
    r15 = v3316;

    // 0x1416c80fd: add rdx, rsi
    rdx = v4315;

    // 0x1416c8100: add rax, r14
    rax = v4181;

    // 0x1416c8115: imul rsi, rdi
    rsi = t2;

    // 0x1416c8123: mov rcx, rsi
    rcx = v4353;

    // 0x1416c8126: and rcx, r11
    rcx = t3;

    // 0x1416c8129: mov rdi, rcx
    rdi = v4361;

    // 0x1416c8130: lea rcx, [rax + rsi]
    rcx = v4353;

    // 0x1416c8134: and rcx, r11
    rcx = t4;

    // 0x1416c8137: mov rdx, rax
    rdx = v4349;

    // 0x1416c813e: mov r8, rsi
    r8 = v4353;

    // 0x1416c8145: shr r8, 0x24
    r8 = t5;

    // 0x1416c8150: add edx, r8d
    rdx = t6;

    // 0x1416c8159: seta r8b
    r8 = t7;

    // 0x1416c815d: lea rcx, [rax + rsi]
    rcx = v4353;

    // 0x1416c8161: add rcx, 0xc
    rcx = t8;

    // 0x1416c8165: and rcx, r11
    rcx = t9;

    // 0x1416c816c: adc r8d, edx
    r8 = t10;

    // 0x1416c816f: shl r8, 0x24
    r8 = t11;

    // 0x1416c8173: or r8, rcx
    r8 = t12;

    // 0x1416c8176: mov dl, byte ptr [rbp - 0x40]
    rdx = t13;

    // 0x1416c8179: or dl, r10b
    rdx = t13;

    // 0x1416c817c: mov rcx, r14
    rcx = v4181;

    // 0x1416c817f: sub rcx, r8
    rcx = t14;

    // 0x1416c818c: imul rcx, rdx
    rcx = v4515;

    // 0x1416c8190: mov cl, byte ptr [rcx + r8]
    rcx = t15;

    // 0x1416c81a5: mov rdi, r9
    rdi = v4271;

    // 0x1416c81a8: mov rdx, r9
    rdx = v4271;

    // 0x1416c81cf: add rdx, r8
    rdx = v4594;

    // 0x1416c81e7: mov rcx, r9
    rcx = v4271;

    // 0x1416c820e: add rcx, rdx
    rcx = v4668;

    // 0x1416c8228: mov rax, r9
    rax = v4271;

    // 0x1416c824f: add rax, rdx
    rax = v4733;

    // 0x1416c825f: mov rdx, r9
    rdx = v4271;

    // 0x1416c8286: add rdx, r8
    rdx = v4792;

    // 0x1416c8297: mov rsi, r10
    rsi = v4204;

    // 0x1416c82ad: mov r11, r9
    r11 = v4271;

    // 0x1416c82b0: mov r8, rdi
    r8 = v4562;

    // 0x1416c82db: add rcx, rdi
    rcx = v4876;

    // 0x1416c82ee: mov rdx, r9
    rdx = v4271;

    // 0x1416c8316: add rdx, r9
    rdx = v4952;

    // 0x1416c831d: mov rsi, r14
    rsi = v4181;

    // 0x1416c833f: mov rax, r11
    rax = v4852;

    // 0x1416c835f: mov r15, rdi
    r15 = v5035;

    // 0x1416c8362: xor r15, r11
    r15 = v5037;

    // 0x1416c8369: mov rax, r15
    rax = v5048;

    // 0x1416c8370: mov rdx, r15
    rdx = v5048;

    // 0x1416c8393: mov r15, rdi
    r15 = v5035;

    // 0x1416c8396: xor r15, r11
    r15 = v5094;

    // 0x1416c839d: mov rax, r15
    rax = v5105;

    // 0x1416c83a4: mov rbx, r15
    rbx = v5105;

    // 0x1416c83eb: mov r11, rdi
    r11 = v5035;

    // 0x1416c83ee: xor r11, rdx
    r11 = v5192;

    // 0x1416c83f5: mov rax, r11
    rax = v5214;

    // 0x1416c83fc: mov r15, r11
    r15 = v5214;

    // 0x1416c843e: xor rdi, rdx
    rdi = v5302;

    // 0x1416c8445: mov rax, rdi
    rax = v5311;

    // 0x1416c844c: mov r15, rdi
    r15 = v5311;

    // 0x1416c8457: shr r15, cl
    r15 = v5328;

    // 0x1416c8480: mov rdx, rcx
    rdx = v5396;

    // 0x1416c849a: mov r14, qword ptr [rbp - 0x50]
    r14 = v3316;

    // 0x1416c849e: or r14, rdx
    r14 = v5398;

    // 0x1416c84af: imul r10, r14
    r10 = v5027;

    // 0x1416c84d1: mov r11, qword ptr [rbp - 0x10]
    r11 = v2838;

    // 0x1416c84ee: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x1416c8512: mov r10, qword ptr [rbp - 0x30]
    r10 = v2875;

    // 0x1416c8516: mov r8, r10
    r8 = v5556;

    // 0x1416c8531: sub rcx, rax
    rcx = v5582;

    // 0x1416c8541: imul r9, r14
    r9 = v5570;

    // 0x1416c8548: mov rdx, rsi
    rdx = v5505;

    // 0x1416c854b: add rax, rsi
    rax = v5505;

    // 0x1416c8552: mov r8, qword ptr [r8 + rax]
    r8 = v5480;

    // 0x1416c855d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4353;

    // 0x1416c8561: lea rax, [r8 + rcx]
    rax = t16;

    // 0x1416c856f: and rax, rsi
    rax = t17;

    // 0x1416c8572: add rcx, r8
    rcx = t18;

    // 0x1416c8575: add rcx, 0xc
    rcx = t19;

    // 0x1416c8579: and rcx, rsi
    rcx = t20;

    // 0x1416c8580: add r8d, dword ptr [rbp - 0x98]
    r8 = t21;

    // 0x1416c858d: seta sil
    rsi = t22;

    // 0x1416c8594: adc esi, r8d
    rsi = t23;

    // 0x1416c8597: shl rsi, 0x24
    rsi = t24;

    // 0x1416c859b: or rsi, rcx
    rsi = t25;

    // 0x1416c85a5: sub rdx, rsi
    rdx = t26;

    // 0x1416c85a8: imul rdx, qword ptr [rbp - 0x88]
    rdx = v5758;

    // 0x1416c85c3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4540;

    // 0x1416c85c7: mov ecx, esi
    rcx = t27;

    // 0x1416c85c9: and cl, al
    rcx = t28;

    // 0x1416c85cb: lea edi, [rsi + rax]
    rdi = t29;

    // 0x1416c85ce: mov rdx, rax
    rdx = v5783;

    // 0x1416c85d1: mov eax, edi
    rax = t29;

    // 0x1416c85d3: lea r8d, [rcx + rcx]
    r8 = t30;

    // 0x1416c85d7: sub dil, r8b
    rdi = t31;

    // 0x1416c85da: mov r9d, esi
    r9 = t32;

    // 0x1416c85dd: shr r9b, 2
    r9 = t33;

    // 0x1416c85f2: and al, 7
    rax = t34;

    // 0x1416c85f4: mov r9d, esi
    r9 = t35;

    // 0x1416c85f7: shr r9b, 3
    r9 = t36;

    // 0x1416c85fe: mov rbx, rdx
    rbx = v5802;

    // 0x1416c860c: lea r13d, [r9 + r11]
    r13 = t37;

    // 0x1416c861b: and dil, 7
    rdi = t38;

    // 0x1416c8622: seta dl
    rdx = t39;

    // 0x1416c8625: add r13b, r12b
    r13 = t40;

    // 0x1416c8628: mov r15d, r13d
    r15 = t41;

    // 0x1416c862b: sub r13b, r8b
    r13 = t40;

    // 0x1416c862e: sub r13b, dl
    r13 = t42;

    // 0x1416c8631: mov eax, r13d
    rax = t43;

    // 0x1416c8634: shl r13b, 3
    r13 = t44;

    // 0x1416c8638: or r13b, dil
    r13 = t45;

    // 0x1416c863b: and r15b, 7
    r15 = t46;

    // 0x1416c863f: and al, 7
    rax = t47;

    // 0x1416c8641: shr sil, 6
    rsi = t15;

    // 0x1416c864b: shr cl, 5
    rcx = t28;

    // 0x1416c8655: add r9b, r12b
    r9 = t36;

    // 0x1416c866b: seta al
    rax = t48;

    // 0x1416c866e: add r8b, dl
    r8 = t39;

    // 0x1416c8671: neg r8b
    r8 = t49;

    // 0x1416c8678: sete r12b
    r12 = t50;

    // 0x1416c867c: and r12b, dl
    r12 = t51;

    // 0x1416c867f: or r12b, al
    r12 = t52;

    // 0x1416c8682: add r12b, cl
    r12 = t52;

    // 0x1416c8692: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x1416c86a9: imul rcx, r14
    rcx = v6140;

    // 0x1416c86cf: mov rcx, r8
    rcx = v6121;

    // 0x1416c86e6: mov r9, rax
    r9 = v6202;

    // 0x1416c86f3: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4103;

    // 0x1416c86f7: mov r15, rbx
    r15 = v6214;

    // 0x1416c86fa: xor r15, r10
    r15 = t53;

    // 0x1416c86fd: imul r15, r10
    r15 = t54;

    // 0x1416c8701: mov rdx, r15
    rdx = v6225;

    // 0x1416c8704: shr rdx, 0x3c
    rdx = t55;

    // 0x1416c870c: mov r8, r15
    r8 = v6225;

    // 0x1416c8711: shr r8, cl
    r8 = t56;

    // 0x1416c8714: mov ecx, edx
    rcx = t57;

    // 0x1416c8716: shr r8, cl
    r8 = t58;

    // 0x1416c872d: mov r11, rbx
    r11 = v6214;

    // 0x1416c8730: xor r11, r9
    r11 = t59;

    // 0x1416c8733: imul r11, r9
    r11 = t60;

    // 0x1416c8737: mov rsi, r11
    rsi = v6298;

    // 0x1416c873a: shr rsi, 0x3c
    rsi = t61;

    // 0x1416c873e: mov rdx, r11
    rdx = v6298;

    // 0x1416c8743: shr rdx, cl
    rdx = t62;

    // 0x1416c8746: mov ecx, esi
    rcx = t63;

    // 0x1416c8748: shr rdx, cl
    rdx = t64;

    // 0x1416c874b: xor r8, r15
    r8 = t65;

    // 0x1416c874e: imul r8, r10
    r8 = t66;

    // 0x1416c8752: xor rdx, r11
    rdx = t67;

    // 0x1416c8755: imul rdx, r9
    rdx = t68;

    // 0x1416c8759: mov r9, rdx
    r9 = v6350;

    // 0x1416c8766: mov r10, rbx
    r10 = v6214;

    // 0x1416c8769: xor r10, rsi
    r10 = t69;

    // 0x1416c876c: imul r10, rsi
    r10 = t70;

    // 0x1416c8770: mov rdx, r10
    rdx = v6367;

    // 0x1416c8773: shr rdx, 0x3c
    rdx = t71;

    // 0x1416c8777: mov r15, r10
    r15 = v6367;

    // 0x1416c877c: shr r15, cl
    r15 = t72;

    // 0x1416c877f: mov ecx, edx
    rcx = t73;

    // 0x1416c8781: shr r15, cl
    r15 = t74;

    // 0x1416c8784: xor r15, r10
    r15 = t75;

    // 0x1416c8787: imul r15, rsi
    r15 = t76;

    // 0x1416c878b: xor r15, r8
    r15 = t77;

    // 0x1416c8798: xor r11, r15
    r11 = t78;

    // 0x1416c87a5: mov r10, rbx
    r10 = v6214;

    // 0x1416c87a8: xor r10, rsi
    r10 = t79;

    // 0x1416c87ab: imul r10, rsi
    r10 = t80;

    // 0x1416c87af: mov rdx, r10
    rdx = v6439;

    // 0x1416c87b2: shr rdx, 0x3c
    rdx = t81;

    // 0x1416c87b6: mov r15, r10
    r15 = v6439;

    // 0x1416c87bb: shr r15, cl
    r15 = t82;

    // 0x1416c87be: mov ecx, edx
    rcx = t83;

    // 0x1416c87c0: shr r15, cl
    r15 = t84;

    // 0x1416c87c3: xor r15, r10
    r15 = t85;

    // 0x1416c87c6: imul r15, rsi
    r15 = t86;

    // 0x1416c87ca: xor r15, r8
    r15 = t87;

    // 0x1416c87d7: xor rcx, r15
    rcx = t88;

    // 0x1416c87de: sub dil, r12b
    rdi = t89;

    // 0x1416c87e1: shl dil, 6
    rdi = t90;

    // 0x1416c87e5: and r13b, 0x3f
    r13 = t91;

    // 0x1416c87e9: or r13b, dil
    r13 = t92;

    // 0x1416c87ec: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6170;

    // 0x1416c87f9: xor r9, r8
    r9 = t93;

    // 0x1416c880d: add r14, r9
    r14 = t94;

    // 0x1416c8813: or rcx, r11
    rcx = t95;

    // 0x1416c8816: sete r9b
    r9 = t96;

    // 0x1416c8824: mov r10, rbx
    r10 = v6214;

    // 0x1416c8827: xor r10, rsi
    r10 = t97;

    // 0x1416c882a: imul r10, rsi
    r10 = t98;

    // 0x1416c882e: mov rdx, r10
    rdx = v6609;

    // 0x1416c8831: shr rdx, 0x3c
    rdx = t99;

    // 0x1416c8835: mov r11, r10
    r11 = v6609;

    // 0x1416c883a: shr r11, cl
    r11 = t100;

    // 0x1416c883d: mov ecx, edx
    rcx = t101;

    // 0x1416c883f: shr r11, cl
    r11 = t102;

    // 0x1416c8842: xor r11, r10
    r11 = t103;

    // 0x1416c8845: imul r11, rsi
    r11 = t104;

    // 0x1416c8849: xor r11, r8
    r11 = t105;

    // 0x1416c885b: sete cl
    rcx = t106;

    // 0x1416c885e: mov r10, rcx
    r10 = v6678;

    // 0x1416c886b: mov r8, rbx
    r8 = v6214;

    // 0x1416c886e: mov rdi, rbx
    rdi = v6214;

    // 0x1416c8871: xor r8, rsi
    r8 = t107;

    // 0x1416c8874: imul r8, rsi
    r8 = t108;

    // 0x1416c8878: mov rdx, r8
    rdx = v6695;

    // 0x1416c887b: shr rdx, 0x3c
    rdx = t109;

    // 0x1416c887f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x1416c888a: mov r11, r8
    r11 = v6695;

    // 0x1416c888f: shr r11, cl
    r11 = t110;

    // 0x1416c8892: mov ecx, edx
    rcx = t111;

    // 0x1416c8894: shr r11, cl
    r11 = t112;

    // 0x1416c8897: and r10d, r9d
    r10 = t113;

    // 0x1416c889a: mov rbx, r10
    rbx = v6749;

    // 0x1416c88a1: xor r11, r8
    r11 = t114;

    // 0x1416c88a4: imul r11, rsi
    r11 = t115;

    // 0x1416c88b2: mov r9, rdi
    r9 = v6686;

    // 0x1416c88b5: xor r9, rsi
    r9 = t116;

    // 0x1416c88b8: imul r9, rsi
    r9 = t117;

    // 0x1416c88bc: mov rdx, r9
    rdx = v6791;

    // 0x1416c88bf: shr rdx, 0x3c
    rdx = t118;

    // 0x1416c88c3: mov r8, r9
    r8 = v6791;

    // 0x1416c88c8: shr r8, cl
    r8 = t119;

    // 0x1416c88cb: mov ecx, edx
    rcx = t120;

    // 0x1416c88cd: shr r8, cl
    r8 = t121;

    // 0x1416c88d0: xor r8, r9
    r8 = t122;

    // 0x1416c88d3: imul r8, rsi
    r8 = t123;

    // 0x1416c88d7: xor r11, r8
    r11 = t124;

    // 0x1416c88e4: xor r9, r11
    r9 = t125;

    // 0x1416c88f1: mov r10, rdi
    r10 = v6686;

    // 0x1416c88f4: xor r10, rsi
    r10 = t126;

    // 0x1416c88f7: imul r10, rsi
    r10 = t127;

    // 0x1416c88fb: mov rdx, r10
    rdx = v6863;

    // 0x1416c88fe: shr rdx, 0x3c
    rdx = t128;

    // 0x1416c8902: mov r11, r10
    r11 = v6863;

    // 0x1416c8907: shr r11, cl
    r11 = t129;

    // 0x1416c890a: mov ecx, edx
    rcx = t130;

    // 0x1416c890c: shr r11, cl
    r11 = t131;

    // 0x1416c890f: xor r11, r10
    r11 = t132;

    // 0x1416c8912: imul r11, rsi
    r11 = t133;

    // 0x1416c8916: xor r11, r8
    r11 = t134;

    // 0x1416c8923: xor rcx, r11
    rcx = t135;

    // 0x1416c8926: imul r14, rbx
    r14 = t136;

    // 0x1416c892a: mov r12, qword ptr [rbp - 0x28]
    r12 = v3468;

    // 0x1416c893e: sub r11, r14
    r11 = t137;

    // 0x1416c894c: or rcx, r9
    rcx = t138;

    // 0x1416c894f: sete r9b
    r9 = t139;

    // 0x1416c895d: mov r10, rdi
    r10 = v6686;

    // 0x1416c8960: xor r10, rsi
    r10 = t140;

    // 0x1416c8963: imul r10, rsi
    r10 = t141;

    // 0x1416c8967: mov rdx, r10
    rdx = v6986;

    // 0x1416c896a: shr rdx, 0x3c
    rdx = t142;

    // 0x1416c896e: mov r15, r10
    r15 = v6986;

    // 0x1416c8973: shr r15, cl
    r15 = t143;

    // 0x1416c8976: mov ecx, edx
    rcx = t144;

    // 0x1416c8978: shr r15, cl
    r15 = t145;

    // 0x1416c897b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5740;

    // 0x1416c8982: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5766;

    // 0x1416c898a: xor r15, r10
    r15 = t146;

    // 0x1416c898d: imul r15, rsi
    r15 = t147;

    // 0x1416c8991: and r9b, r12b
    r9 = t148;

    // 0x1416c8994: xor r15, r8
    r15 = t149;

    // 0x1416c89a6: sete dl
    rdx = t150;

    // 0x1416c89a9: mov r10, rdx
    r10 = v7070;

    // 0x1416c89b6: xor rdi, rsi
    rdi = t151;

    // 0x1416c89b9: imul rdi, rsi
    rdi = t152;

    // 0x1416c89bd: mov rdx, rdi
    rdx = v7083;

    // 0x1416c89c0: shr rdx, 0x3c
    rdx = t153;

    // 0x1416c89c4: mov rbx, rdi
    rbx = v7083;

    // 0x1416c89c9: shr rbx, cl
    rbx = t154;

    // 0x1416c89cc: mov ecx, edx
    rcx = t155;

    // 0x1416c89ce: shr rbx, cl
    rbx = t156;

    // 0x1416c89d8: mov r13, r10
    r13 = v7119;

    // 0x1416c89df: xor rbx, rdi
    rbx = t157;

    // 0x1416c89e2: imul rbx, rsi
    rbx = t158;

    // 0x1416c89e6: xor rbx, r8
    rbx = t159;

    // 0x1416c89f0: add r11, r14
    r11 = v6924;

    // 0x1416c89f3: mov rcx, rbx
    rcx = v7150;

    // 0x1416c89f6: sub rcx, r11
    rcx = t160;

    // 0x1416c8a03: add rdi, rcx
    rdi = t161;

    // 0x1416c8a10: mov r14, qword ptr [rbp - 0x60]
    r14 = v4353;

    // 0x1416c8a14: mov rsi, r14
    rsi = v7198;

    // 0x1416c8a17: xor rsi, r10
    rsi = t162;

    // 0x1416c8a1a: imul rsi, r10
    rsi = t163;

    // 0x1416c8a1e: mov rdx, rsi
    rdx = v7209;

    // 0x1416c8a21: shr rdx, 0x3c
    rdx = t164;

    // 0x1416c8a25: mov r9, rsi
    r9 = v7209;

    // 0x1416c8a2a: shr r9, cl
    r9 = t165;

    // 0x1416c8a2d: mov ecx, edx
    rcx = t166;

    // 0x1416c8a2f: shr r9, cl
    r9 = t167;

    // 0x1416c8a32: xor r9, rsi
    r9 = t168;

    // 0x1416c8a3f: mov rbx, r14
    rbx = v7198;

    // 0x1416c8a42: xor rbx, rsi
    rbx = t169;

    // 0x1416c8a45: imul rbx, rsi
    rbx = t170;

    // 0x1416c8a49: mov rdx, rbx
    rdx = v7261;

    // 0x1416c8a4c: shr rdx, 0x3c
    rdx = t171;

    // 0x1416c8a50: mov r8, rbx
    r8 = v7261;

    // 0x1416c8a55: shr r8, cl
    r8 = t172;

    // 0x1416c8a58: mov ecx, edx
    rcx = t173;

    // 0x1416c8a5a: shr r8, cl
    r8 = t174;

    // 0x1416c8a5d: imul r9, r10
    r9 = t175;

    // 0x1416c8a61: xor r8, rbx
    r8 = t176;

    // 0x1416c8a64: imul r8, rsi
    r8 = t177;

    // 0x1416c8a68: xor r9, r8
    r9 = t178;

    // 0x1416c8a75: mov r10, r14
    r10 = v7198;

    // 0x1416c8a78: xor r10, rsi
    r10 = t179;

    // 0x1416c8a7b: imul r10, rsi
    r10 = t180;

    // 0x1416c8a7f: mov rdx, r10
    rdx = v7328;

    // 0x1416c8a82: shr rdx, 0x3c
    rdx = t181;

    // 0x1416c8a86: mov rbx, r10
    rbx = v7328;

    // 0x1416c8a8b: shr rbx, cl
    rbx = t182;

    // 0x1416c8a8e: mov ecx, edx
    rcx = t183;

    // 0x1416c8a90: shr rbx, cl
    rbx = t184;

    // 0x1416c8a9d: xor rcx, r9
    rcx = t185;

    // 0x1416c8aa0: xor rbx, r10
    rbx = t186;

    // 0x1416c8aa3: imul rbx, rsi
    rbx = t187;

    // 0x1416c8aa7: xor rbx, r8
    rbx = t188;

    // 0x1416c8ab4: xor rdx, rbx
    rdx = t189;

    // 0x1416c8abb: or rdx, rcx
    rdx = t190;

    // 0x1416c8abe: sete r9b
    r9 = t191;

    // 0x1416c8acc: mov r10, r14
    r10 = v7198;

    // 0x1416c8acf: xor r10, rsi
    r10 = t192;

    // 0x1416c8ad2: imul r10, rsi
    r10 = t193;

    // 0x1416c8ad6: mov rdx, r10
    rdx = v7422;

    // 0x1416c8ad9: shr rdx, 0x3c
    rdx = t194;

    // 0x1416c8add: mov rbx, r10
    rbx = v7422;

    // 0x1416c8ae2: shr rbx, cl
    rbx = t195;

    // 0x1416c8ae5: mov ecx, edx
    rcx = t196;

    // 0x1416c8ae7: shr rbx, cl
    rbx = t197;

    // 0x1416c8aea: and r9b, r12b
    r9 = t198;

    // 0x1416c8aed: xor rbx, r10
    rbx = t199;

    // 0x1416c8af0: imul rbx, rsi
    rbx = t200;

    // 0x1416c8af4: xor rbx, r8
    rbx = t201;

    // 0x1416c8b06: sete dl
    rdx = t202;

    // 0x1416c8b09: mov rbx, rdx
    rbx = v7498;

    // 0x1416c8b16: mov r10, r14
    r10 = v7198;

    // 0x1416c8b19: xor r10, rsi
    r10 = t203;

    // 0x1416c8b1c: imul r10, rsi
    r10 = t204;

    // 0x1416c8b20: mov rdx, r10
    rdx = v7513;

    // 0x1416c8b23: shr rdx, 0x3c
    rdx = t205;

    // 0x1416c8b27: mov r15, r10
    r15 = v7513;

    // 0x1416c8b2c: shr r15, cl
    r15 = t206;

    // 0x1416c8b2f: mov ecx, edx
    rcx = t207;

    // 0x1416c8b31: shr r15, cl
    r15 = t208;

    // 0x1416c8b3e: xor r15, r10
    r15 = t209;

    // 0x1416c8b41: imul r15, rsi
    r15 = t210;

    // 0x1416c8b45: xor r15, r8
    r15 = t211;

    // 0x1416c8b4c: add rdi, r11
    rdi = v7168;

    // 0x1416c8b4f: mov rax, r15
    rax = v7578;

    // 0x1416c8b52: sub rax, rdi
    rax = t212;

    // 0x1416c8b5f: add r8, rax
    r8 = t213;

    // 0x1416c8b66: mov r13, qword ptr [rbp - 0x48]
    r13 = v2805;

    // 0x1416c8b6d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2838;

    // 0x1416c8b74: lea r15, [rdi + r8]
    r15 = v7596;

    // 0x1416c8b82: sub rdx, r15
    rdx = t214;

    // 0x1416c8b90: mov rax, qword ptr [rbp - 0x118]
    rax = v5378;

    // 0x1416c8bae: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5035;

    // 0x1416c8bb5: xor r9, rsi
    r9 = v7688;

    // 0x1416c8bbc: mov rax, r9
    rax = v7699;

    // 0x1416c8bc3: mov r10, r9
    r10 = v7699;

    // 0x1416c8bd8: mov r11, qword ptr [rbp - 0x40]
    r11 = v5173;

    // 0x1416c8bea: sub r10, rdi
    r10 = t215;

    // 0x1416c8bed: sub r10, r8
    r10 = v7763;

    // 0x1416c8bf0: sub r10, rdx
    r10 = v7771;

    // 0x1416c8bfd: add r9, r10
    r9 = t216;

    // 0x1416c8c0a: mov r10, qword ptr [rbp - 0x70]
    r10 = v2920;

    // 0x1416c8c0e: xor r10, rsi
    r10 = v7797;

    // 0x1416c8c15: mov rax, r10
    rax = v7808;

    // 0x1416c8c1c: mov rbx, r10
    rbx = v7808;

    // 0x1416c8c3f: mov rax, rbx
    rax = v7852;

    // 0x1416c8c42: sub rax, rdi
    rax = t217;

    // 0x1416c8c45: sub rax, r8
    rax = v7872;

    // 0x1416c8c4c: mov r12, r11
    r12 = v7738;

    // 0x1416c8c4f: sub rax, rdx
    rax = v7880;

    // 0x1416c8c52: sub rax, r9
    rax = v7894;

    // 0x1416c8c5f: add rcx, rax
    rcx = t218;

    // 0x1416c8c62: mov rsi, r15
    rsi = v7641;

    // 0x1416c8c65: add rsi, qword ptr [rbp - 0x100]
    rsi = t219;

    // 0x1416c8c6c: add rsi, rdx
    rsi = v7922;

    // 0x1416c8c6f: add rsi, r9
    rsi = v7930;

    // 0x1416c8c72: mov r15, qword ptr [rbp - 0x50]
    r15 = v3316;

    // 0x1416c8c7d: add rsi, rcx
    rsi = v7938;

    // 0x1416c8c9e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4077;

    // 0x1416c8ca5: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4051;

    // 0x1416c8cac: sub r10, rsi
    r10 = t220;

    // 0x1416c8caf: mov r14, rsi
    r14 = v7997;

    // 0x1416c8cb2: neg r14
    r14 = t221;

    // 0x1416c8cb5: mov rax, qword ptr [rbp - 0x38]
    rax = v6749;

    // 0x1416c8cb9: imul rax, r10
    rax = t222;

    // 0x1416c8cbd: sub r10, rax
    r10 = t223;

    // 0x1416c8cc0: mov rcx, r14
    rcx = v8011;

    // 0x1416c8cc3: sub rcx, rax
    rcx = t224;

    // 0x1416c8cc6: add rax, rsi
    rax = t225;

    // 0x1416c8cc9: mov r9, rsi
    r9 = v7997;

    // 0x1416c8cd6: add rdi, r10
    rdi = t226;

    // 0x1416c8cde: mov r11, qword ptr [rbp - 0x60]
    r11 = v4353;

    // 0x1416c8ce2: add r11, rcx
    r11 = t227;

    // 0x1416c8ce5: sub r11, rdi
    r11 = v8069;

    // 0x1416c8ce8: add rdx, r11
    rdx = t228;

    // 0x1416c8cf4: add rax, rsi
    rax = v8043;

    // 0x1416c8cf7: sub r10, rsi
    r10 = v8025;

    // 0x1416c8cfa: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2803;

    // 0x1416c8d01: add rcx, r8
    rcx = t229;

    // 0x1416c8d04: add rcx, qword ptr [rbp - 0x140]
    rcx = t230;

    // 0x1416c8d0b: sub rcx, rdi
    rcx = v8125;

    // 0x1416c8d0e: mov rdi, r11
    rdi = v8077;

    // 0x1416c8d11: sub rdi, rdx
    rdi = v8141;

    // 0x1416c8d14: sub rcx, rdx
    rcx = v8133;

    // 0x1416c8d1c: add rax, rdi
    rax = v8099;

    // 0x1416c8d1f: mov rsi, r10
    rsi = v8107;

    // 0x1416c8d22: sub rsi, rdi
    rsi = v8171;

    // 0x1416c8d25: sub rcx, rdi
    rcx = v8151;

    // 0x1416c8d28: mov rdx, rsi
    rdx = v8173;

    // 0x1416c8d2b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7653;

    // 0x1416c8d33: add rax, rdx
    rax = v8163;

    // 0x1416c8d36: sub rcx, rdx
    rcx = v8181;

    // 0x1416c8d39: sub rsi, rdx
    rsi = v8173;

    // 0x1416c8d40: mov rbx, r12
    rbx = v7892;

    // 0x1416c8d47: add rax, rcx
    rax = v8197;

    // 0x1416c8d4a: sub rsi, rcx
    rsi = v8213;

    // 0x1416c8d55: add rsi, rax
    rsi = v8238;

    // 0x1416c8d5f: mov rax, qword ptr [rbp - 0x138]
    rax = v5438;

    // 0x1416c8d6c: mov r11, r15
    r11 = v7948;

    // 0x1416c8d6f: or r11, qword ptr [rbp - 0xe8]
    r11 = v5396;

    // 0x1416c8d79: mov rax, qword ptr [rbp - 0xc0]
    rax = v4064;

    // 0x1416c8d80: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5634;

    // 0x1416c8d87: sub rax, rcx
    rax = t231;

    // 0x1416c8d8a: imul rax, r11
    rax = v8319;

    // 0x1416c8d8e: add rax, rcx
    rax = t232;

    // 0x1416c8da2: mov rax, r8
    rax = v8115;

    // 0x1416c8da9: sub rax, r9
    rax = t233;

    // 0x1416c8db6: add rcx, rax
    rcx = t234;

    // 0x1416c8db9: mov rax, r8
    rax = v8115;

    // 0x1416c8dbc: sub rax, r9
    rax = t235;

    // 0x1416c8dcc: add rax, rsi
    rax = t236;

    // 0x1416c8dd3: sub rax, rcx
    rax = v8395;

    // 0x1416c8de0: add r10, rax
    r10 = t237;

    // 0x1416c8de3: lea r12, [rcx + r9]
    r12 = v8051;

    // 0x1416c8de7: sub r14, rcx
    r14 = v8011;

    // 0x1416c8df4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2920;

    // 0x1416c8df8: mov r9, rdx
    r9 = v8437;

    // 0x1416c8dfb: xor r9, rdi
    r9 = v8435;

    // 0x1416c8e02: mov rax, r9
    rax = v8448;

    // 0x1416c8e09: mov rsi, r9
    rsi = v8448;

    // 0x1416c8e18: shr rsi, cl
    rsi = v8467;

    // 0x1416c8e2c: mov rcx, rdx
    rcx = v8437;

    // 0x1416c8e2f: xor rcx, rdi
    rcx = v8494;

    // 0x1416c8e36: mov rax, rcx
    rax = v8505;

    // 0x1416c8e3d: mov r9, rcx
    r9 = v8505;

    // 0x1416c8e40: mov rdx, rcx
    rdx = v8505;

    // 0x1416c8e76: add r12, r10
    r12 = v8425;

    // 0x1416c8e7e: mov rax, r8
    rax = v8115;

    // 0x1416c8e90: mov rbx, rax
    rbx = v8591;

    // 0x1416c8e93: mov r13, rax
    r13 = v8591;

    // 0x1416c8eaa: mov rsi, rdx
    rsi = v8569;

    // 0x1416c8eca: mov rax, r13
    rax = v8628;

    // 0x1416c8ecd: mov r9, r13
    r9 = v8628;

    // 0x1416c8eee: mov r15, qword ptr [rbp - 0x128]
    r15 = v6268;

    // 0x1416c8ef5: mov r13, qword ptr [rbp - 0x20]
    r13 = v6539;

    // 0x1416c8f34: add r8, r14
    r8 = t238;

    // 0x1416c8f37: sub r8, r10
    r8 = v8842;

    // 0x1416c8f3a: mov r14, qword ptr [rbp - 0x50]
    r14 = v7948;

    // 0x1416c8f42: add r8, r12
    r8 = v8581;

    // 0x1416c8f45: imul r11, qword ptr [rbp - 0x160]
    r11 = v3409;

    // 0x1416c8f4d: mov rax, qword ptr [rbp - 0x158]
    rax = v3367;

    // 0x1416c8f64: add rcx, r11
    rcx = t239;

    // 0x1416c8f6b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2851;

    // 0x1416c8f6f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4029;

    // 0x1416c8f79: mov rdx, rsi
    rdx = v8919;

    // 0x1416c8f7c: imul rdx, qword ptr [rbp - 0x38]
    rdx = t240;

    // 0x1416c8f81: mov r13, qword ptr [rbp - 0x48]
    r13 = v2805;

    // 0x1416c8f8e: mov r10, qword ptr [rbp - 0x88]
    r10 = v5802;

    // 0x1416c8f9a: add rdi, rdx
    rdi = t241;

    // 0x1416c8fab: sub rcx, rdi
    rcx = t242;

    // 0x1416c8fb3: add rdx, rcx
    rdx = v8929;

    // 0x1416c8fb6: sub rsi, rdx
    rsi = t243;

    // 0x1416c8fb9: mov rdx, rdi
    rdx = v8963;

    // 0x1416c8fbc: sub rax, rdi
    rax = t242;

    // 0x1416c8fbf: sub r10, rdi
    r10 = t242;

    // 0x1416c8fc2: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5480;

    // 0x1416c8fc9: sub rdi, rdx
    rdi = t244;

    // 0x1416c8fcc: add rdx, rcx
    rdx = v9005;

    // 0x1416c8fcf: sub rax, rcx
    rax = v9007;

    // 0x1416c8fd2: sub r10, rcx
    r10 = v9015;

    // 0x1416c8fd5: sub rdi, rcx
    rdi = v9025;

    // 0x1416c8fdd: add rdx, rax
    rdx = v9033;

    // 0x1416c8fe0: sub r10, rax
    r10 = v9049;

    // 0x1416c8fe3: mov rcx, rsi
    rcx = v8997;

    // 0x1416c8fe6: sub rcx, rax
    rcx = v9085;

    // 0x1416c8fe9: sub rdi, rax
    rdi = v9057;

    // 0x1416c8fec: mov rax, r10
    rax = v9077;

    // 0x1416c8fef: mov r12, qword ptr [rbp - 0x28]
    r12 = v7549;

    // 0x1416c8ff7: add rdx, rax
    rdx = v9069;

    // 0x1416c8ffa: sub rcx, rax
    rcx = v9087;

    // 0x1416c8ffd: sub rdi, rax
    rdi = v9095;

    // 0x1416c9000: mov rax, rcx
    rax = v9119;

    // 0x1416c9003: mov r9, qword ptr [rbp - 0x58]
    r9 = v7653;

    // 0x1416c900b: add rdx, rax
    rdx = v9111;

    // 0x1416c900e: sub rdi, rax
    rdi = v9127;

    // 0x1416c9011: sub rcx, rax
    rcx = v9119;

    // 0x1416c9019: add rdx, rdi
    rdx = v9143;

    // 0x1416c901c: sub rcx, rdi
    rcx = v9159;

    // 0x1416c9023: add rcx, rdx
    rcx = v9171;

    // 0x1416c9034: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4129;

    // 0x1416c903b: sub r10, rax
    r10 = v9214;

    // 0x1416c9043: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4116;

    // 0x1416c904a: sbb r11, rcx
    r11 = v9226;

    // 0x1416c905f: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5396;

    // 0x1416c9085: or r15, rdx
    r15 = v9297;

    // 0x1416c9088: mov rdx, r11
    rdx = v9228;

    // 0x1416c908f: mov rsi, r10
    rsi = v9216;

    // 0x1416c9096: add rsi, rax
    rsi = v9212;

    // 0x1416c90b4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5035;

    // 0x1416c90bb: mov r10, rdi
    r10 = v9358;

    // 0x1416c90be: xor r10, rsi
    r10 = v9356;

    // 0x1416c90c5: mov rax, r10
    rax = v9369;

    // 0x1416c90cc: mov rdx, r10
    rdx = v9369;

    // 0x1416c90ef: mov rcx, rdi
    rcx = v9358;

    // 0x1416c90f2: xor rcx, rsi
    rcx = v9415;

    // 0x1416c90f9: mov rax, rcx
    rax = v9426;

    // 0x1416c9100: mov r10, rcx
    r10 = v9426;

    // 0x1416c9103: mov rdi, rcx
    rdi = v9426;

    // 0x1416c914a: mov rax, qword ptr [rbp - 0xb8]
    rax = v2803;

    // 0x1416c9162: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4142;

    // 0x1416c9169: sub rsi, rdi
    rsi = t245;

    // 0x1416c9176: add rsi, rax
    rsi = t246;

    // 0x1416c9179: mov rax, r9
    rax = v9137;

    // 0x1416c917c: mov r13, qword ptr [rbp - 0x18]
    r13 = v6949;

    // 0x1416c9180: or rax, r13
    rax = v9572;

    // 0x1416c9183: or rax, qword ptr [rbp - 0x38]
    rax = v6749;

    // 0x1416c9187: or rax, qword ptr [rbp - 0x30]
    rax = v9581;

    // 0x1416c918b: or rax, r12
    rax = v9588;

    // 0x1416c918e: imul rax, rsi
    rax = t247;

    // 0x1416c919b: mov r14, rdx
    r14 = v9490;

    // 0x1416c91d3: mov r9, qword ptr [rbp - 0x78]
    r9 = v7959;

    // 0x1416c91d7: lea r9, [r11 + r9 + 0x2b34c]
    r9 = t248;

    // 0x1416c91e3: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1416c91ee: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8269;

    // 0x1416c91fa: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8331;

    // 0x1416c920e: mov r8, qword ptr [rbp - 0x20]
    r8 = v8896;

    // 0x1416c921a: mov r8, qword ptr [rbp - 0x68]
    r8 = v9191;

    // 0x1416c9226: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9337;

    // 0x1416c9235: mov r8, qword ptr [rbp - 0xc8]
    r8 = v9318;

    // 0x1416c9266: add rdi, rax
    rdi = t249;

    // 0x1416c9269: sub r10, rdi
    r10 = t250;

    // 0x1416c9276: add r10, rdx
    r10 = t251;

    // 0x1416c9280: add r10, rcx
    r10 = t252;

    // 0x1416c9283: sub rsi, rax
    rsi = t253;

    // 0x1416c928b: sub rsi, r10
    rsi = v9905;

    // 0x1416c928e: add r10, rdi
    r10 = v9862;

    // 0x1416c929b: add rax, r10
    rax = t254;

    // 0x1416c929e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7948;

    // 0x1416c92a6: add rax, rsi
    rax = v9935;

    // 0x1416c92bb: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4168;

    // 0x1416c92c2: sub rsi, rax
    rsi = v9972;

    // 0x1416c92ca: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4155;

    // 0x1416c92d1: sbb rdx, rcx
    rdx = v9984;

    // 0x1416c92dc: add rsi, rax
    rsi = v9970;

    // 0x1416c92fc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6554;

    // 0x1416c9303: sub rax, rcx
    rax = t255;

    // 0x1416c9306: mov rbx, r13
    rbx = v9572;

    // 0x1416c930d: add rax, rcx
    rax = v10042;

    // 0x1416c9310: mov rdx, rax
    rdx = v10058;

    // 0x1416c9313: neg rdx
    rdx = t256;

    // 0x1416c9316: mov rsi, rdx
    rsi = v10068;

    // 0x1416c9319: mov r10, qword ptr [rbp - 0x100]
    r10 = v4038;

    // 0x1416c9320: sub rsi, r10
    rsi = t257;

    // 0x1416c932d: add rcx, rsi
    rcx = t258;

    // 0x1416c933a: add rsi, qword ptr [rbp - 0x80]
    rsi = t259;

    // 0x1416c933e: mov r14, qword ptr [rbp - 0x30]
    r14 = v7119;

    // 0x1416c9346: sub rdx, rcx
    rdx = v10068;

    // 0x1416c9349: add rsi, rdx
    rsi = t260;

    // 0x1416c934c: mov r15, qword ptr [rbp - 0x28]
    r15 = v7549;

    // 0x1416c9354: mov rdi, rdx
    rdi = v10114;

    // 0x1416c9357: sub rdi, rsi
    rdi = v10136;

    // 0x1416c9364: add r8, rdi
    r8 = t261;

    // 0x1416c9367: add rdx, qword ptr [rbp - 0xa8]
    rdx = t262;

    // 0x1416c936e: mov r13, qword ptr [rbp - 0x58]
    r13 = v7653;

    // 0x1416c9376: sub rdx, rsi
    rdx = v10156;

    // 0x1416c9379: sub rdx, r8
    rdx = v10170;

    // 0x1416c9386: add rdi, rdx
    rdi = t263;

    // 0x1416c9389: add rax, r10
    rax = t264;

    // 0x1416c938c: add rax, rcx
    rax = v10196;

    // 0x1416c938f: add rax, rsi
    rax = v10204;

    // 0x1416c9392: add rax, r8
    rax = v10212;

    // 0x1416c939f: add rcx, rax
    rcx = t265;

    // 0x1416c93a6: add rcx, rdi
    rcx = v10230;

    // 0x1416c93be: add rax, qword ptr [rbp - 0x90]
    rax = t266;

    // 0x1416c93d7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6749;

    // 0x1416c93db: imul rax, rdx
    rax = t267;

    // 0x1416c93e9: imul rcx, rdx
    rcx = t268;

    // 0x1416c93ed: add r11, rcx
    r11 = t269;

    // 0x1416c93f4: sub rcx, r11
    rcx = v10300;

    // 0x1416c9401: add rdx, rcx
    rdx = t270;

    // 0x1416c9408: sub rcx, rdx
    rcx = v10316;

    // 0x1416c9415: add rsi, rcx
    rsi = t271;

    // 0x1416c941c: sub rcx, rsi
    rcx = v10338;

    // 0x1416c9429: lea r8, [rcx + rdi]
    r8 = t272;

    // 0x1416c9431: sub rcx, r8
    rcx = v10360;

    // 0x1416c943e: add r10, rcx
    r10 = t273;

    // 0x1416c9446: sub rcx, r10
    rcx = v10376;

    // 0x1416c9449: add rcx, rdi
    rcx = t274;

    // 0x1416c9450: add rax, qword ptr [rbp - 0xf8]
    rax = t275;

    // 0x1416c9457: add rax, r11
    rax = v10418;

    // 0x1416c945a: add rax, rdx
    rax = v10426;

    // 0x1416c945d: add rax, rsi
    rax = v10434;

    // 0x1416c9460: add rax, r8
    rax = v10442;

    // 0x1416c9463: add rax, r10
    rax = v10450;

    // 0x1416c9466: add rax, rcx
    rax = v10458;

    // 0x1416c9473: add rcx, rax
    rcx = t276;

    // 0x1416c9476: add rcx, qword ptr [rbp - 0x10]
    rcx = t277;

    // 0x1416c9481: pop rbp
    rbp = v2057;

    // 0x14043e0e0: mov rsp, r12
    rsp = v9718;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9731;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9744;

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
    rsi = v8864;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9768;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9781;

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
    rdx = v9949;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043e0f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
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
    *(uint8_t*)0x7fff001fee97 = t292;
    *(uint8_t*)0x7fff001fee96 = t293;
    *(uint8_t*)0x7fff001fee95 = t294;
    *(uint8_t*)0x7fff001fee94 = t295;
    *(uint8_t*)0x7fff001fee93 = t296;
    *(uint8_t*)0x7fff001fee92 = t297;
    *(uint8_t*)0x7fff001fee91 = t298;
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
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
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
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t320;
    *(uint8_t*)0x7fff001fef3e = t321;
    *(uint8_t*)0x7fff001fef3d = t322;
    *(uint8_t*)0x7fff001fef3c = t323;
    *(uint8_t*)0x7fff001fef3b = t324;
    *(uint8_t*)0x7fff001fef3a = t325;
    *(uint8_t*)0x7fff001fef39 = t326;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140458862: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ba3073: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ba3084: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416c7bf9: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416c7c04: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1416c7c25: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb7692fddec55c421;

    // 0x1416c7c28: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1416c7c38: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb7692fddec55c422;

    // 0x1416c7c3e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x1416c7c4a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2851;

    // 0x1416c7c68: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2875;

    // 0x1416c7cfb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2920;

    // 0x1416c7d12: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x4e;

    // 0x1416c7d34: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v3032;

    // 0x1416c7d54: mov dword ptr [rbp - 0xdc], esi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1416c7d98: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb39bc99d584da1cd;

    // 0x1416c7d9e: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1416c7db1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3277;

    // 0x1416c7dd1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3316;

    // 0x1416c7dea: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x45;
    *(uint8_t*)0x7fff001fedee = 0xc5;
    *(uint8_t*)0x7fff001feded = 0x38;
    *(uint8_t*)0x7fff001fedec = 0xa;
    *(uint8_t*)0x7fff001fedeb = 0x7b;
    *(uint8_t*)0x7fff001fedea = 0x87;
    *(uint8_t*)0x7fff001fede9 = 0xf2;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1416c7e01: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x5b;
    *(uint8_t*)0x7fff001fecde = 0x22;
    *(uint8_t*)0x7fff001fecdd = 0x67;
    *(uint8_t*)0x7fff001fecdc = 0x36;
    *(uint8_t*)0x7fff001fecdb = 0x98;
    *(uint8_t*)0x7fff001fecda = 0xe9;
    *(uint8_t*)0x7fff001fecd9 = 0x33;
    *(uint64_t*)0x7fff001fecd8 = v3367;

    // 0x1416c7e1c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t362;
    *(uint8_t*)0x7fff001fecd6 = t363;
    *(uint8_t*)0x7fff001fecd5 = t364;
    *(uint8_t*)0x7fff001fecd4 = t365;
    *(uint8_t*)0x7fff001fecd3 = t366;
    *(uint8_t*)0x7fff001fecd2 = t367;
    *(uint8_t*)0x7fff001fecd1 = t368;
    *(uint64_t*)0x7fff001fecd0 = v3409;

    // 0x1416c7e3a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8038f09f4a26b13;

    // 0x1416c7e4d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8038f09f4a26b14;

    // 0x1416c7e56: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3468;

    // 0x1416c7e5d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2803;

    // 0x1416c7f2e: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c7f37: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c7f79: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c7f82: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c7f93: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c7fa2: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c7fdc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x67;
    *(uint8_t*)0x7fff001fed36 = 0xda;
    *(uint8_t*)0x7fff001fed35 = 0x76;
    *(uint8_t*)0x7fff001fed34 = 0x9c;
    *(uint8_t*)0x7fff001fed33 = 0xea;
    *(uint8_t*)0x7fff001fed32 = 0xf0;
    *(uint8_t*)0x7fff001fed31 = 0xd3;
    *(uint64_t*)0x7fff001fed30 = v4038;

    // 0x1416c7fe7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v4051;

    // 0x1416c7ff2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t376;
    *(uint8_t*)0x7fff001fed76 = t377;
    *(uint8_t*)0x7fff001fed75 = t378;
    *(uint8_t*)0x7fff001fed74 = t379;
    *(uint8_t*)0x7fff001fed73 = t380;
    *(uint8_t*)0x7fff001fed72 = t381;
    *(uint8_t*)0x7fff001fed71 = t382;
    *(uint64_t*)0x7fff001fed70 = v4064;

    // 0x1416c8000: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t383;
    *(uint8_t*)0x7fff001fed96 = t384;
    *(uint8_t*)0x7fff001fed95 = t385;
    *(uint8_t*)0x7fff001fed94 = t386;
    *(uint8_t*)0x7fff001fed93 = t387;
    *(uint8_t*)0x7fff001fed92 = t388;
    *(uint8_t*)0x7fff001fed91 = t389;
    *(uint64_t*)0x7fff001fed90 = v4077;

    // 0x1416c800e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v4090;

    // 0x1416c801c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t390;
    *(uint8_t*)0x7fff001fedde = t391;
    *(uint8_t*)0x7fff001feddd = t392;
    *(uint8_t*)0x7fff001feddc = t393;
    *(uint8_t*)0x7fff001feddb = t394;
    *(uint8_t*)0x7fff001fedda = t395;
    *(uint8_t*)0x7fff001fedd9 = t396;
    *(uint64_t*)0x7fff001fedd8 = v4103;

    // 0x1416c8027: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4116;

    // 0x1416c8035: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4129;

    // 0x1416c8043: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t397;
    *(uint8_t*)0x7fff001fecce = t398;
    *(uint8_t*)0x7fff001feccd = t399;
    *(uint8_t*)0x7fff001feccc = t400;
    *(uint8_t*)0x7fff001feccb = t401;
    *(uint8_t*)0x7fff001fecca = t402;
    *(uint8_t*)0x7fff001fecc9 = t403;
    *(uint64_t*)0x7fff001fecc8 = v4142;

    // 0x1416c8051: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4155;

    // 0x1416c805f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4168;

    // 0x1416c8071: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xd2;
    *(uint8_t*)0x7fff001fece6 = 0x39;
    *(uint8_t*)0x7fff001fece5 = 0x8a;
    *(uint8_t*)0x7fff001fece4 = 0x20;
    *(uint8_t*)0x7fff001fece3 = 0xef;
    *(uint8_t*)0x7fff001fece2 = 0x73;
    *(uint8_t*)0x7fff001fece1 = 0xa1;
    *(uint64_t*)0x7fff001fece0 = v4029;

    // 0x1416c8090: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v4210;

    // 0x1416c812c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t404;
    *(uint8_t*)0x7fff001fee1e = t405;
    *(uint8_t*)0x7fff001fee1d = t406;
    *(uint8_t*)0x7fff001fee1c = t407;
    *(uint8_t*)0x7fff001fee1b = t408;
    *(uint8_t*)0x7fff001fee1a = t409;
    *(uint8_t*)0x7fff001fee19 = t410;
    *(uint64_t*)0x7fff001fee18 = v4361;

    // 0x1416c8141: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v4353;

    // 0x1416c8149: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t418;
    *(uint8_t*)0x7fff001fed9e = t419;
    *(uint8_t*)0x7fff001fed9d = t420;
    *(uint8_t*)0x7fff001fed9c = t421;
    *(uint8_t*)0x7fff001fed9b = t422;
    *(uint8_t*)0x7fff001fed9a = t423;
    *(uint8_t*)0x7fff001fed99 = t424;
    *(uint64_t*)0x7fff001fed98 = v4412;

    // 0x1416c8150: add edx, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x1416c8156: cmp rdi, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x1416c8168: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t427;

    // 0x1416c816c: adc r8d, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1416c8185: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4523;

    // 0x1416c8194: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t429;
    *(uint8_t*)0x7fff001fee16 = t430;
    *(uint8_t*)0x7fff001fee15 = t431;
    *(uint8_t*)0x7fff001fee14 = t432;
    *(uint8_t*)0x7fff001fee13 = t433;
    *(uint8_t*)0x7fff001fee12 = t434;
    *(uint8_t*)0x7fff001fee11 = t435;
    *(uint64_t*)0x7fff001fee10 = v4540;

    // 0x1416c81d6: mov qword ptr [rdx + r14], rax
    *(uint64_t*)0x7fff001fed20 = v4349;

    // 0x1416c82d0: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xa7;
    *(uint8_t*)0x7fff001fecf6 = 0x5e;
    *(uint8_t*)0x7fff001fecf5 = 0xe8;
    *(uint8_t*)0x7fff001fecf4 = 0x89;
    *(uint8_t*)0x7fff001fecf3 = 0xa3;
    *(uint8_t*)0x7fff001fecf2 = 0x32;
    *(uint8_t*)0x7fff001fecf1 = 0xfa;
    *(uint64_t*)0x7fff001fecf0 = v4876;

    // 0x1416c8320: movdqu xmmword ptr [rcx + r14], xmm1
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1416c832e: mov dword ptr [rdx + r14], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1416c83c8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x39d6ba8153ff0e6f;

    // 0x1416c83ce: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5173;

    // 0x1416c83d6: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1416c83e4: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5035;

    // 0x1416c8414: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5145;

    // 0x1416c8425: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x16;
    *(uint8_t*)0x7fff001fed16 = 0x33;
    *(uint8_t*)0x7fff001fed15 = 0x8f;
    *(uint8_t*)0x7fff001fed14 = 0x9e;
    *(uint8_t*)0x7fff001fed13 = 0x2;
    *(uint8_t*)0x7fff001fed12 = 0x57;
    *(uint8_t*)0x7fff001fed11 = 0x11;
    *(uint64_t*)0x7fff001fed10 = v5278;

    // 0x1416c8430: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1416c8476: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x4b;
    *(uint8_t*)0x7fff001fed1e = 0x40;
    *(uint8_t*)0x7fff001fed1d = 0xb1;
    *(uint8_t*)0x7fff001fed1c = 0xdf;
    *(uint8_t*)0x7fff001fed1b = 0x6b;
    *(uint8_t*)0x7fff001fed1a = 0x9d;
    *(uint8_t*)0x7fff001fed19 = 0xcc;
    *(uint64_t*)0x7fff001fed18 = v5378;

    // 0x1416c8483: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5396;

    // 0x1416c84a5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5438;

    // 0x1416c84ca: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xa9;
    *(uint8_t*)0x7fff001fecee = 0x61;
    *(uint8_t*)0x7fff001feced = 0x48;
    *(uint8_t*)0x7fff001fecec = 0x74;
    *(uint8_t*)0x7fff001feceb = 0xdb;
    *(uint8_t*)0x7fff001fecea = 0xed;
    *(uint8_t*)0x7fff001fece9 = 0x8;
    *(uint64_t*)0x7fff001fece8 = v5480;

    // 0x1416c84e0: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed20 = v5480;

    // 0x1416c8556: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xa9;
    *(uint8_t*)0x7fff001fed06 = 0x61;
    *(uint8_t*)0x7fff001fed05 = 0x48;
    *(uint8_t*)0x7fff001fed04 = 0x74;
    *(uint8_t*)0x7fff001fed03 = 0xdb;
    *(uint8_t*)0x7fff001fed02 = 0xed;
    *(uint8_t*)0x7fff001fed01 = 0x8;
    *(uint64_t*)0x7fff001fed00 = v5634;

    // 0x1416c8580: add r8d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t436;

    // 0x1416c8589: cmp qword ptr [rbp - 0x18], rax
    *(bytes<0>*)<sym> = t437;

    // 0x1416c8591: cmp rcx, rax
    *(bytes<0>*)<sym> = t438;

    // 0x1416c8594: adc esi, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x1416c859e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t440;
    *(uint8_t*)0x7fff001feda6 = t441;
    *(uint8_t*)0x7fff001feda5 = t442;
    *(uint8_t*)0x7fff001feda4 = t443;
    *(uint8_t*)0x7fff001feda3 = t444;
    *(uint8_t*)0x7fff001feda2 = t445;
    *(uint8_t*)0x7fff001feda1 = t446;
    *(uint64_t*)0x7fff001feda0 = v5740;

    // 0x1416c85b0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t447;
    *(uint8_t*)0x7fff001fedb6 = t448;
    *(uint8_t*)0x7fff001fedb5 = t449;
    *(uint8_t*)0x7fff001fedb4 = t450;
    *(uint8_t*)0x7fff001fedb3 = t451;
    *(uint8_t*)0x7fff001fedb2 = t452;
    *(uint8_t*)0x7fff001fedb1 = t453;
    *(uint64_t*)0x7fff001fedb0 = v5766;

    // 0x1416c85c7: mov ecx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1416c85cb: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t454;

    // 0x1416c85d3: lea r8d, [rcx + rcx]
    *(bytes<0>*)<sym> = t455;

    // 0x1416c85da: mov r9d, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1416c85f4: mov r9d, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1416c8601: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5802;

    // 0x1416c860c: lea r13d, [r9 + r11]
    *(bytes<0>*)<sym> = t456;

    // 0x1416c8614: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c861f: cmp dil, al
    *(bytes<0>*)<sym> = t457;

    // 0x1416c8628: mov r15d, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x1416c8631: mov eax, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x1416c864e: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c8658: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416c8668: cmp al, r15b
    *(bytes<0>*)<sym> = t460;

    // 0x1416c8674: test r8b, 7
    *(bytes<0>*)<sym> = t460;

    // 0x1416c86c1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6170;

    // 0x1416c8714: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1416c871c: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x94;
    *(uint8_t*)0x7fff001fed0e = 0x9f;
    *(uint8_t*)0x7fff001fed0d = 0x57;
    *(uint8_t*)0x7fff001fed0c = 0x83;
    *(uint8_t*)0x7fff001fed0b = 0x2b;
    *(uint8_t*)0x7fff001fed0a = 0x4c;
    *(uint8_t*)0x7fff001fed09 = 0x2e;
    *(uint64_t*)0x7fff001fed08 = v6268;

    // 0x1416c8746: mov ecx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1416c877f: mov ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1416c87be: mov ecx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x1416c87f5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6539;

    // 0x1416c87fc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t465;
    *(uint8_t*)0x7fff001fed9e = t466;
    *(uint8_t*)0x7fff001fed9d = t467;
    *(uint8_t*)0x7fff001fed9c = t468;
    *(uint8_t*)0x7fff001fed9b = t469;
    *(uint8_t*)0x7fff001fed9a = t470;
    *(uint8_t*)0x7fff001fed99 = t471;
    *(uint64_t*)0x7fff001fed98 = v6554;

    // 0x1416c883d: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x1416c8858: cmp r11, rax
    *(bytes<0>*)<sym> = t473;

    // 0x1416c8892: mov ecx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x1416c8897: and r10d, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x1416c889d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v6749;

    // 0x1416c88cb: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1416c890a: mov ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x1416c8944: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6949;

    // 0x1416c8976: mov ecx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1416c89a3: cmp r15, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1416c89cc: mov ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1416c89db: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7119;

    // 0x1416c89e9: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t488;
    *(uint8_t*)0x7fff001feda6 = t489;
    *(uint8_t*)0x7fff001feda5 = t490;
    *(uint8_t*)0x7fff001feda4 = t491;
    *(uint8_t*)0x7fff001feda3 = t492;
    *(uint8_t*)0x7fff001feda2 = t493;
    *(uint8_t*)0x7fff001feda1 = t494;
    *(uint64_t*)0x7fff001feda0 = v7150;

    // 0x1416c8a2d: mov ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1416c8a58: mov ecx, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1416c8a8e: mov ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x1416c8ae5: mov ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1416c8b03: cmp rbx, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x1416c8b2f: mov ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1416c8b3a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7549;

    // 0x1416c8b48: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t501;
    *(uint8_t*)0x7fff001fedb6 = t502;
    *(uint8_t*)0x7fff001fedb5 = t503;
    *(uint8_t*)0x7fff001fedb4 = t504;
    *(uint8_t*)0x7fff001fedb3 = t505;
    *(uint8_t*)0x7fff001fedb2 = t506;
    *(uint8_t*)0x7fff001fedb1 = t507;
    *(uint64_t*)0x7fff001fedb0 = v7578;

    // 0x1416c8b88: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7653;

    // 0x1416c8c38: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xc1;
    *(uint8_t*)0x7fff001fed8e = 0x31;
    *(uint8_t*)0x7fff001fed8d = 0xa0;
    *(uint8_t*)0x7fff001fed8c = 0x9b;
    *(uint8_t*)0x7fff001fed8b = 0xb9;
    *(uint8_t*)0x7fff001fed8a = 0x53;
    *(uint8_t*)0x7fff001fed89 = 0x58;
    *(uint64_t*)0x7fff001fed88 = v7852;

    // 0x1416c8c80: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t508;
    *(uint8_t*)0x7fff001fedbe = t509;
    *(uint8_t*)0x7fff001fedbd = t510;
    *(uint8_t*)0x7fff001fedbc = t511;
    *(uint8_t*)0x7fff001fedbb = t512;
    *(uint8_t*)0x7fff001fedba = t513;
    *(uint8_t*)0x7fff001fedb9 = t514;
    *(uint64_t*)0x7fff001fedb8 = v7959;

    // 0x1416c8d43: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7892;

    // 0x1416c8d4d: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7948;

    // 0x1416c8d58: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t515;
    *(uint8_t*)0x7fff001fed86 = t516;
    *(uint8_t*)0x7fff001fed85 = t517;
    *(uint8_t*)0x7fff001fed84 = t518;
    *(uint8_t*)0x7fff001fed83 = t519;
    *(uint8_t*)0x7fff001fed82 = t520;
    *(uint8_t*)0x7fff001fed81 = t521;
    *(uint64_t*)0x7fff001fed80 = v8269;

    // 0x1416c8d91: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v8331;

    // 0x1416c8e87: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint32_t*)0x7fff001fedd0 = 0x1ff000;

    // 0x1416c8ea7: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint32_t*)0x7fff001fedc0 = 0x1fffc;

    // 0x1416c8eb3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xea084929;

    // 0x1416c8ed4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8720;

    // 0x1416c8ee1: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xebed5852;

    // 0x1416c8ef9: mov qword ptr [r13 + rdi], r15
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0x9f;
    *(uint8_t*)0x7fff001fed25 = 0x57;
    *(uint8_t*)0x7fff001fed24 = 0x83;
    *(uint8_t*)0x7fff001fed23 = 0x2b;
    *(uint8_t*)0x7fff001fed22 = 0x4c;
    *(uint8_t*)0x7fff001fed21 = 0x2e;
    *(uint64_t*)0x7fff001fed20 = v8765;

    // 0x1416c8efe: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1412a7ae;

    // 0x1416c8f67: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t529;
    *(uint8_t*)0x7fff001fee16 = t530;
    *(uint8_t*)0x7fff001fee15 = t531;
    *(uint8_t*)0x7fff001fee14 = t532;
    *(uint8_t*)0x7fff001fee13 = t533;
    *(uint8_t*)0x7fff001fee12 = t534;
    *(uint8_t*)0x7fff001fee11 = t535;
    *(uint64_t*)0x7fff001fee10 = v8896;

    // 0x1416c9026: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t536;
    *(uint8_t*)0x7fff001fedce = t537;
    *(uint8_t*)0x7fff001fedcd = t538;
    *(uint8_t*)0x7fff001fedcc = t539;
    *(uint8_t*)0x7fff001fedcb = t540;
    *(uint8_t*)0x7fff001fedca = t541;
    *(uint8_t*)0x7fff001fedc9 = t542;
    *(uint64_t*)0x7fff001fedc8 = v9191;

    // 0x1416c9099: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9318;

    // 0x1416c90a3: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9337;

    // 0x1416c91a4: cmp dword ptr [rbp - 0x60], r11d
    *(bytes<0>*)<sym> = 0xef9995f1;

    // 0x1416c91c5: cmp dword ptr [rbp - 0x70], r9d
    *(bytes<0>*)<sym> = 0xdd90029c;

    // 0x1416c91df: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v9705;

    // 0x1416c91ea: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t543;
    *(uint8_t*)0x7fff001fee46 = t544;
    *(uint8_t*)0x7fff001fee45 = t545;
    *(uint8_t*)0x7fff001fee44 = t546;
    *(uint8_t*)0x7fff001fee43 = t547;
    *(uint8_t*)0x7fff001fee42 = t548;
    *(uint8_t*)0x7fff001fee41 = t549;
    *(uint64_t*)0x7fff001fee40 = v9705;

    // 0x1416c91f5: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t554;
    *(uint8_t*)0x7fff001fee4a = t555;
    *(uint8_t*)0x7fff001fee49 = t556;
    *(uint64_t*)0x7fff001fee48 = v9731;

    // 0x1416c9201: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t557;
    *(uint8_t*)0x7fff001fee76 = t558;
    *(uint8_t*)0x7fff001fee75 = t559;
    *(uint8_t*)0x7fff001fee74 = t560;
    *(uint8_t*)0x7fff001fee73 = t561;
    *(uint8_t*)0x7fff001fee72 = t562;
    *(uint8_t*)0x7fff001fee71 = t563;
    *(uint64_t*)0x7fff001fee70 = v9744;

    // 0x1416c9206: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t564;
    *(uint8_t*)0x7fff001feece = t565;
    *(uint8_t*)0x7fff001feecd = t566;
    *(uint8_t*)0x7fff001feecc = t567;
    *(uint8_t*)0x7fff001feecb = t568;
    *(uint8_t*)0x7fff001feeca = t569;
    *(uint8_t*)0x7fff001feec9 = t570;
    *(uint64_t*)0x7fff001feec8 = v8864;

    // 0x1416c9212: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t571;
    *(uint8_t*)0x7fff001fef2e = t572;
    *(uint8_t*)0x7fff001fef2d = t573;
    *(uint8_t*)0x7fff001fef2c = t574;
    *(uint8_t*)0x7fff001fef2b = t575;
    *(uint8_t*)0x7fff001fef2a = t576;
    *(uint8_t*)0x7fff001fef29 = t577;
    *(uint64_t*)0x7fff001fef28 = v9768;

    // 0x1416c921e: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v9781;

    // 0x1416c922d: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9794;

    // 0x1416c923c: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9807;

    // 0x1416c9247: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x226ffd64;

    // 0x1416c92a9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v9949;

    // 0x1416c92e2: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10010;

    // 0x1416c92ea: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10002;

    // 0x1416c93a9: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v10242;

    // 0x1416c93c5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t599;
    *(uint8_t*)0x7fff001fefe6 = t600;
    *(uint8_t*)0x7fff001fefe5 = t601;
    *(uint8_t*)0x7fff001fefe4 = t602;
    *(uint8_t*)0x7fff001fefe3 = t603;
    *(uint8_t*)0x7fff001fefe2 = t604;
    *(uint8_t*)0x7fff001fefe1 = t605;
    *(uint64_t*)0x7fff001fefe0 = v10271;

    // 0x14043e0e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14043e0e8;

    // 0x14043e0f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14043e0f4;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t606;
    *(uint8_t*)0xd2398a20ef73a131 = t606;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t607;
    *(uint8_t*)0xd2398a20ef73a131 = t607;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t608;
    *(uint8_t*)0xd2398a20ef73a131 = t608;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t609;
    *(uint8_t*)0xd2398a20ef73a131 = t609;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t610;
    *(uint8_t*)0xd2398a20ef73a131 = t610;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t611;
    *(uint8_t*)0xd2398a20ef73a131 = t611;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t612;
    *(uint8_t*)0xd2398a20ef73a131 = t612;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t613;
    *(uint8_t*)0xd2398a20ef73a131 = t613;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t614;
    *(uint8_t*)0xd2398a20ef73a131 = t614;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t615;
    *(uint8_t*)0xd2398a20ef73a131 = t615;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t616;
    *(uint8_t*)0xd2398a20ef73a131 = t616;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t617;
    *(uint8_t*)0xd2398a20ef73a131 = t617;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t618;
    *(uint8_t*)0xd2398a20ef73a131 = t618;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t619;
    *(uint8_t*)0xd2398a20ef73a131 = t619;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t620;
    *(uint8_t*)0xd2398a20ef73a131 = t620;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t621;
    *(uint8_t*)0xd2398a20ef73a131 = t621;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t622;
    *(uint8_t*)0xd2398a20ef73a131 = t622;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t623;
    *(uint8_t*)0xd2398a20ef73a131 = t623;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t624;
    *(uint8_t*)0xd2398a20ef73a131 = t624;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t625;
    *(uint8_t*)0xd2398a20ef73a131 = t625;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t626;
    *(uint8_t*)0xd2398a20ef73a131 = t626;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t627;
    *(uint8_t*)0xd2398a20ef73a131 = t627;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t628;
    *(uint8_t*)0xd2398a20ef73a131 = t628;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t629;
    *(uint8_t*)0xd2398a20ef73a131 = t629;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t630;
    *(uint8_t*)0xd2398a20ef73a131 = t630;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t631;
    *(uint8_t*)0xd2398a20ef73a131 = t631;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t632;
    *(uint8_t*)0xd2398a20ef73a131 = t632;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t633;
    *(uint8_t*)0xd2398a20ef73a131 = t633;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t634;
    *(uint8_t*)0xd2398a20ef73a131 = t634;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t635;
    *(uint8_t*)0xd2398a20ef73a131 = t635;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t636;
    *(uint8_t*)0xd2398a20ef73a131 = t636;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t637;
    *(uint8_t*)0xd2398a20ef73a131 = t637;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t638;
    *(uint8_t*)0xd2398a20ef73a131 = t638;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t639;
    *(uint8_t*)0xd2398a20ef73a131 = t639;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t640;
    *(uint8_t*)0xd2398a20ef73a131 = t640;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t641;
    *(uint8_t*)0xd2398a20ef73a131 = t641;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t642;
    *(uint8_t*)0xd2398a20ef73a131 = t642;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t643;
    *(uint8_t*)0xd2398a20ef73a131 = t643;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t644;
    *(uint8_t*)0xd2398a20ef73a131 = t644;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t645;
    *(uint8_t*)0xd2398a20ef73a131 = t645;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t646;
    *(uint8_t*)0xd2398a20ef73a131 = t646;
```

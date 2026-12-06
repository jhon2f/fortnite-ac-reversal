# Devirtualized pseudocode — chain driver_1403ded29

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ded29` |
| seed | `0x678debdde1ef2d3c` |
| insns_emulated | `3948` |
| expected_insns | `1356` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1289 |
| raw mem_writes | 6285 |
| stmts after lifting | 2598 |
| constant-only writes before fold | 1403 |
| constant-only writes after fold  | 1403 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x43495041
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13c6
```

## CSE common sub-expressions

```
    t1 = (v4379 - v4381)
    t2 = (v4420 - v4416)
    t3 = (v4416 - v4430)
    t4 = (v4456 + v4448)
    t5 = zext<?>(v4480)
    t6 = (v4485 - v4483)
    t7 = (v4483 - v4430)
    t8 = (v4519 + v4511)
    t9 = zext<?>(v4575)
   t10 = zext<?>(v4585)
   t11 = zext<?>(v4593)
   t12 = zext<?>(v4602)
   t13 = zext<?>(v4605)
   t14 = zext<?>(v4613)
   t15 = zext<?>(v4622)
   t16 = zext<?>(v4625)
   t17 = zext<?>(v4634)
   t18 = zext<?>(v4646)
   t19 = zext<?>(v4656)
   t20 = zext<?>(v4664)
   t21 = zext<?>(v4672)
   t22 = concat(0x0, (((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0))
   t23 = concat(extract<63:16>(v4647), (extract<15:0>(v4646) + zext<?>(v4699)))
   t24 = zext<?>(v4713)
   t25 = zext<?>(v4724)
   t26 = zext<?>(v4733)
   t27 = zext<?>(v4744)
   t28 = zext<?>(v4752)
   t29 = zext<?>(v4760)
   t30 = zext<?>(v4768)
   t31 = zext<?>(v4778)
   t32 = zext<?>(v4788)
   t33 = concat(extract<63:8>(v4789), (extract<7:0>(v4788) & 0x2c))
   t34 = concat(extract<63:8>(v4761), (((~(v4805) & ~(v4809)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4813)
   t36 = zext<?>(v4822)
   t37 = concat(extract<63:8>(v4823), ((v4836 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) | (((~(v4805) & ~(v4809)) == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) | (((~(v4805) & ~(v4809)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v4788) & 0x2c)))
   t41 = concat(extract<63:8>(v4779), (extract<7:0>(v4778) + zext<?>(v4863)))
   t42 = concat(extract<63:8>(v4779), ((extract<7:0>(v4778) + zext<?>(v4863)) - ((((((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) | (((~(v4805) & ~(v4809)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v4788) & 0x2c))))
   t43 = concat(extract<63:8>(v4779), (((extract<7:0>(v4778) + zext<?>(v4863)) - ((((((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) | (((~(v4805) & ~(v4809)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v4788) & 0x2c))) + 0x96))
   t44 = zext<?>(v4894)
   t45 = zext<?>(v4897)
   t46 = zext<?>(v4905)
   t47 = zext<?>(v4913)
   t48 = zext<?>(v4923)
   t49 = zext<?>(v4931)
   t50 = zext<?>(v4942)
   t51 = zext<?>(v4947)
   t52 = zext<?>(v4955)
   t53 = zext<?>(v4964)
   t54 = zext<?>(v4973)
   t55 = zext<?>(v4982)
   t56 = zext<?>(v4992)
   t57 = zext<?>(v5002)
   t58 = zext<?>(v5010)
   t59 = concat(0x0, (((~(v5027) & ~(v5031)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5035)
   t61 = concat(extract<63:16>(v5051), (extract<15:0>(v4992) + zext<?>(v5045)))
   t62 = zext<?>(v5061)
   t63 = zext<?>(v5070)
   t64 = zext<?>(v5078)
   t65 = zext<?>(v5090)
   t66 = zext<?>(v5098)
   t67 = zext<?>(v5107)
   t68 = zext<?>(v5112)
   t69 = zext<?>(v5120)
   t70 = zext<?>(v5129)
   t71 = zext<?>(v5138)
   t72 = zext<?>(v5158)
   t73 = zext<?>(v5166)
   t74 = zext<?>(v5175)
   t75 = zext<?>(v5190)
   t76 = zext<?>(v5198)
   t77 = concat(0x0, (((~(v5215) & ~(v5219)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v5223)
   t79 = concat(extract<63:16>(v5191), (extract<15:0>(v5190) + zext<?>(v5233)))
   t80 = zext<?>(v5247)
   t81 = zext<?>(v5256)
   t82 = zext<?>(v5264)
   t83 = zext<?>(v5272)
   t84 = zext<?>(v5289)
   t85 = (v5707 & v5703)
   t86 = (v5705 >> 0x18)
   t87 = (v5743 & v5703)
   t88 = (v5867 >> 0x30)
   t89 = (v5947 & v5945)
   t90 = (v5853 & v5945)
   t91 = (v5963 >> 0x28)
   t92 = (v5834 >> 0x27)
   t93 = zext<?>(v6066)
   t94 = (v5855 & v5945)
   t95 = (v6098 << 0x28)
   t96 = (v6106 | v6083)
   t97 = (v6131 - v6113)
   t98 = (v6147 - v6113)
   t99 = (v6567 ^ v6563)
  t100 = (v6569 * v6563)
  t101 = (v6580 >> 0x3c)
  t102 = (v6589 >> 0x20)
  t103 = (v6591 >> (zext<64>(extract<7:0>(v6582)) & 0x3f))
  t104 = (v6598 ^ v6576)
  t105 = (v6640 * v6563)
  t106 = (v6653 ^ v6651)
  t107 = (v6655 * v6651)
  t108 = (v6666 >> 0x3c)
  t109 = (v6675 >> 0x20)
  t110 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
  t111 = (v6684 ^ v6662)
  t112 = (v6691 * v6651)
  t113 = (v6698 ^ v6647)
  t114 = (v6711 ^ v6709)
  t115 = (v6715 * v6709)
  t116 = (v6726 >> 0x3c)
  t117 = (v6735 >> 0x20)
  t118 = (v6737 >> (zext<64>(extract<7:0>(v6728)) & 0x3f))
  t119 = (v6751 ^ v6702)
  t120 = (v6744 ^ v6722)
  t121 = (v6760 * v6709)
  t122 = (v6767 ^ v6647)
  t123 = (v6778 ^ v6771)
  t124 = (v6780 | v6753)
  t125 = concat(extract<63:8>(v6829), ((v6834 == 1) ? 0x1 : 0x0))
  t126 = (v6840 ^ v6838)
  t127 = (v6844 * v6838)
  t128 = (v6855 >> 0x3c)
  t129 = (v6864 >> 0x20)
  t130 = (v6866 >> (zext<64>(extract<7:0>(v6857)) & 0x3f))
  t131 = (v6873 ^ v6851)
  t132 = (v6893 * v6838)
  t133 = (v6900 ^ v6647)
  t134 = concat(0x0, ((v6928 == 1) ? 0x1 : 0x0))
  t135 = (v6842 ^ v6954)
  t136 = (v6956 * v6954)
  t137 = (v6967 >> 0x3c)
  t138 = (v6976 >> 0x20)
  t139 = (v6978 >> (zext<64>(extract<7:0>(v6969)) & 0x3f))
  t140 = (v6985 ^ v6963)
  t141 = (v6992 * v6954)
  t142 = (v6999 ^ v6647)
  t143 = (v7039 + v7031)
  t144 = (v7057 ^ v7053)
  t145 = (v7059 * v7053)
  t146 = (v7070 >> 0x3c)
  t147 = (v7079 >> 0x20)
  t148 = (v7081 >> (zext<64>(extract<7:0>(v7072)) & 0x3f))
  t149 = (v7088 ^ v7066)
  t150 = (v7103 * v7053)
  t151 = (v7116 ^ v7114)
  t152 = (v7120 * v7114)
  t153 = (v7131 >> 0x3c)
  t154 = (v7140 >> 0x20)
  t155 = (v7142 >> (zext<64>(extract<7:0>(v7133)) & 0x3f))
  t156 = (v7149 ^ v7127)
  t157 = (v7156 * v7114)
  t158 = (v7163 ^ v7110)
  t159 = concat(0x0, ((v7229 == 1) ? 0x1 : 0x0))
  t160 = (v7055 ^ v7233)
  t161 = (v7235 * v7233)
  t162 = (v7246 >> 0x3c)
  t163 = (v7255 >> 0x20)
  t164 = (v7257 >> (zext<64>(extract<7:0>(v7248)) & 0x3f))
  t165 = (v7264 ^ v7242)
  t166 = (v7278 * v7233)
  t167 = (v7285 ^ v7110)
  t168 = concat(0x0, ((v7311 == 1) ? 0x1 : 0x0))
  t169 = (v7317 ^ v7315)
  t170 = (v7319 * v7315)
  t171 = (v7330 >> 0x3c)
  t172 = (v7339 >> 0x20)
  t173 = (v7341 >> (zext<64>(extract<7:0>(v7332)) & 0x3f))
  t174 = (v7348 ^ v7326)
  t175 = (v7355 * v7315)
  t176 = (v7362 ^ v7110)
  t177 = concat(0x0, ((v7381 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7387)
  t179 = (v7399 ^ v7397)
  t180 = (v7401 * v7397)
  t181 = (v7412 >> 0x3c)
  t182 = (v7421 >> 0x20)
  t183 = (v7423 >> (zext<64>(extract<7:0>(v7414)) & 0x3f))
  t184 = (v7430 ^ v7408)
  t185 = (v7457 * v7397)
  t186 = (v7464 ^ v7110)
  t187 = (v7506 ^ v7504)
  t188 = (v7508 * v7504)
  t189 = (v7519 >> 0x3c)
  t190 = (v7528 >> 0x20)
  t191 = (v7530 >> (zext<64>(extract<7:0>(v7521)) & 0x3f))
  t192 = (v7544 + v7496)
  t193 = (v7537 ^ v7515)
  t194 = (v7554 * v7504)
  t195 = (v7567 ^ v7565)
  t196 = (v7569 * v7565)
  t197 = (v7580 >> 0x3c)
  t198 = (v7589 >> 0x20)
  t199 = (v7591 >> (zext<64>(extract<7:0>(v7582)) & 0x3f))
  t200 = (v7598 ^ v7576)
  t201 = (v7605 * v7565)
  t202 = (v7561 ^ v7612)
  t203 = (v7623 ^ v7616)
  t204 = (v7634 ^ v7632)
  t205 = (v7636 * v7632)
  t206 = (v7647 >> 0x3c)
  t207 = (v7656 >> 0x20)
  t208 = (v7658 >> (zext<64>(extract<7:0>(v7649)) & 0x3f))
  t209 = (v7665 ^ v7643)
  t210 = (v7672 * v7632)
  t211 = (v7679 ^ v7612)
  t212 = (v7692 ^ v7690)
  t213 = (v7694 * v7690)
  t214 = (v7705 >> 0x3c)
  t215 = (v7714 >> 0x20)
  t216 = (v7716 >> (zext<64>(extract<7:0>(v7707)) & 0x3f))
  t217 = (v7730 ^ v7683)
  t218 = (v7732 | v7625)
  t219 = (v7723 ^ v7701)
  t220 = (v7746 * v7690)
  t221 = (v7753 ^ v7612)
  t222 = (v7764 ^ v7757)
  t223 = (v7766 | v7739)
  t224 = concat(0x0, ((v7837 == 0) ? 0x1 : 0x0))
  t225 = (v8227 * v8112)
  t226 = (v8327 * v8329)
  t227 = (v8579 * v8581)
  t228 = -(v8683)
  t229 = zext<?>(v8739)
  t230 = zext<?>(v8751)
  t231 = zext<?>(v8759)
  t232 = zext<?>(v8768)
  t233 = zext<?>(v8777)
  t234 = zext<?>(v8785)
  t235 = zext<?>(v8794)
  t236 = zext<?>(v8797)
  t237 = zext<?>(v8806)
  t238 = zext<?>(v8816)
  t239 = zext<?>(v8824)
  t240 = zext<?>(v8832)
  t241 = concat(0x0, (((~(v8851) & ~(v8855)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8869)
  t243 = zext<?>(v8880)
  t244 = zext<?>(v8889)
  t245 = (v8898 << 0x1f)
  t246 = (v8807 | v8900)
  t247 = zext<?>(v8914)
  t248 = concat(extract<63:8>(v8900), ((v8920 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, ((((~(v8851) & ~(v8855)) == 1) ? 0x1 : 0x0) & ((v8920 == 1) ? 0x1 : 0x0)))
  t250 = concat(extract<63:8>(v8900), (((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v8900), ((((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0) | ((((~(v8851) & ~(v8855)) == 1) ? 0x1 : 0x0) & ((v8920 == 1) ? 0x1 : 0x0))))
  t252 = concat(extract<63:8>(v8900), (((((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0) | ((((~(v8851) & ~(v8855)) == 1) ? 0x1 : 0x0) & ((v8920 == 1) ? 0x1 : 0x0))) - zext<?>(v8950)))
  t253 = (v9036 & v8907)
  t254 = concat(extract<63:8>(v8900), -((((((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0) | ((((~(v8851) & ~(v8855)) == 1) ? 0x1 : 0x0) & ((v8920 == 1) ? 0x1 : 0x0))) - zext<?>(v8950))))
  t255 = zext<?>(v9054)
  t256 = (v9055 << 0x3e)
  t257 = (v9038 | v9057)
  t258 = (v9071 * v9064)
  t259 = (v9225 + v9233)
  t260 = (v9273 * v9233)
  t261 = (v9275 + v9225)
  t262 = (v9416 + v7003)
  t263 = (v9472 + v7468)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v3586)
  t349 = extract<55:48>(v3586)
  t350 = extract<47:40>(v3586)
  t351 = extract<39:32>(v3586)
  t352 = extract<31:24>(v3586)
  t353 = extract<23:16>(v3586)
  t354 = extract<15:8>(v3586)
  t355 = extract<63:56>(v3599)
  t356 = extract<55:48>(v3599)
  t357 = extract<47:40>(v3599)
  t358 = extract<39:32>(v3599)
  t359 = extract<31:24>(v3599)
  t360 = extract<23:16>(v3599)
  t361 = extract<15:8>(v3599)
  t362 = extract<63:56>(v3612)
  t363 = extract<55:48>(v3612)
  t364 = extract<47:40>(v3612)
  t365 = extract<39:32>(v3612)
  t366 = extract<31:24>(v3612)
  t367 = extract<23:16>(v3612)
  t368 = extract<15:8>(v3612)
  t369 = extract<63:56>(v3638)
  t370 = extract<55:48>(v3638)
  t371 = extract<47:40>(v3638)
  t372 = extract<39:32>(v3638)
  t373 = extract<31:24>(v3638)
  t374 = extract<23:16>(v3638)
  t375 = extract<15:8>(v3638)
  t376 = extract<63:56>(v3651)
  t377 = extract<55:48>(v3651)
  t378 = extract<47:40>(v3651)
  t379 = extract<39:32>(v3651)
  t380 = extract<31:24>(v3651)
  t381 = extract<23:16>(v3651)
  t382 = extract<15:8>(v3651)
  t383 = extract<63:56>(v3677)
  t384 = extract<55:48>(v3677)
  t385 = extract<47:40>(v3677)
  t386 = extract<39:32>(v3677)
  t387 = extract<31:24>(v3677)
  t388 = extract<23:16>(v3677)
  t389 = extract<15:8>(v3677)
  t390 = extract<63:56>(v4397)
  t391 = extract<55:48>(v4397)
  t392 = extract<47:40>(v4397)
  t393 = extract<39:32>(v4397)
  t394 = extract<31:24>(v4397)
  t395 = extract<23:16>(v4397)
  t396 = extract<15:8>(v4397)
  t397 = extract<31:0>(v4397)
  t398 = (v4480 & 0xfff)
  t399 = (v4480 & 0x698)
  t400 = (v4585 + v4585)
  t401 = extract<31:0>((0xe98 + v4573))
  t402 = (v4602 & 0xfff)
  t403 = -(v4593)
  t404 = extract<31:0>((v4573 + v4614))
  t405 = (v4622 + 0xe98)
  t406 = (v4625 & 0xfff)
  t407 = (v4480 >> 0xc)
  t408 = (v4646 & 0xfff)
  t409 = (v4480 >> 0xb)
  t410 = (v4664 & 0xbad)
  t411 = (extract<15:0>(v4634) - extract<15:0>(v4605))
  t412 = (extract<15:0>(v4605) - extract<15:0>(v4575))
  t413 = (extract<31:0>(v4705) + 0x5d6)
  t414 = (v4713 - v4672)
  t415 = (v4724 - extract<31:0>(v4695))
  t416 = (v4733 << 0xc)
  t417 = (v4744 | v4634)
  t418 = (v4733 & 0xfff)
  t419 = (v4713 & 0xfff)
  t420 = (v4480 >> 0x18)
  t421 = (v4480 >> 0x17)
  t422 = (extract<15:0>(v4760) - extract<15:0>(v4768))
  t423 = (v4672 + extract<31:0>(v4695))
  t424 = -(v4813)
  t425 = (v4822 & 0xfff)
  t426 = (extract<15:0>(v4768) - extract<15:0>(v4656))
  t427 = (((extract<7:0>(v4778) + zext<?>(v4863)) - ((((((~(v4689) & ~(v4693)) == 1) ? 0x1 : 0x0) & ((v4836 == 1) ? 0x1 : 0x0)) | (((~(v4805) & ~(v4809)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v4788) & 0x2c))) + 0x96)
  t428 = zext<?>(v4893)
  t429 = (v4894 << 0x18)
  t430 = (v4752 & 0xffffff)
  t431 = (v4905 | v4897)
  t432 = (v4480 & 0x7fffb95a)
  t433 = (v4923 + v4923)
  t434 = extract<31:0>((v4644 + v4940))
  t435 = (v4942 & 0x1ffff)
  t436 = -(v4931)
  t437 = (v4955 + v4480)
  t438 = (v4964 + 0xb95a)
  t439 = (v4973 & 0x1ffff)
  t440 = (v4480 >> 0x11)
  t441 = (v4480 >> 0x10)
  t442 = (v5002 & 0x1764)
  t443 = (v4982 - v4947)
  t444 = (extract<31:0>(v5033) | v5010)
  t445 = (v4947 - 0xb95a)
  t446 = (extract<31:0>(v5053) - v5035)
  t447 = (v5061 << 0x11)
  t448 = (v5070 | v4982)
  t449 = (v4480 & 0xfa51)
  t450 = (v5090 + v5090)
  t451 = extract<31:0>((v4644 + v5086))
  t452 = (v5107 & 0x3ffff)
  t453 = -(v5098)
  t454 = (v5120 + v4480)
  t455 = (v5129 + 0xfa51)
  t456 = extract<63:56>(v4644)
  t457 = extract<55:48>(v4644)
  t458 = extract<47:40>(v4644)
  t459 = extract<39:32>(v4644)
  t460 = (v5138 & 0x3ffff)
  t461 = (v5078 - v4913)
  t462 = (v5166 + 0x97640000)
  t463 = (v4480 >> 0x12)
  t464 = (v4992 & 0x2a46)
  t465 = (v5158 - v5112)
  t466 = (extract<31:0>(v5221) | v5198)
  t467 = (v5112 - 0xfa51)
  t468 = (extract<31:0>(v5239) - v5223)
  t469 = (v5247 << 0x12)
  t470 = (v5256 | v5158)
  t471 = (v5264 - v4913)
  t472 = (v5272 + 0xd48c0000)
  t473 = extract<31:24>(v4913)
  t474 = extract<23:16>(v4913)
  t475 = extract<15:8>(v4913)
  t476 = extract<7:0>(v4913)
  t477 = (v5956 - v5949)
  t478 = (extract<31:0>(v5965) + zext<?>(v6060))
  t479 = extract<63:56>(v6113)
  t480 = extract<55:48>(v6113)
  t481 = extract<47:40>(v6113)
  t482 = extract<39:32>(v6113)
  t483 = extract<31:24>(v6113)
  t484 = extract<23:16>(v6113)
  t485 = extract<15:8>(v6113)
  t486 = extract<63:56>(v6185)
  t487 = extract<55:48>(v6185)
  t488 = extract<47:40>(v6185)
  t489 = extract<39:32>(v6185)
  t490 = extract<31:24>(v6185)
  t491 = extract<23:16>(v6185)
  t492 = extract<15:8>(v6185)
  t493 = (v6913 - v6920)
  t494 = extract<63:56>(v7003)
  t495 = extract<55:48>(v7003)
  t496 = extract<47:40>(v7003)
  t497 = extract<39:32>(v7003)
  t498 = extract<31:24>(v7003)
  t499 = extract<23:16>(v7003)
  t500 = extract<15:8>(v7003)
  t501 = (v7207 - v7214)
  t502 = (v7289 - v7296)
  t503 = (v7366 - v7373)
  t504 = (extract<31:0>(v7385) & extract<31:0>(v7313))
  t505 = extract<63:56>(v7468)
  t506 = extract<55:48>(v7468)
  t507 = extract<47:40>(v7468)
  t508 = extract<39:32>(v7468)
  t509 = extract<31:24>(v7468)
  t510 = extract<23:16>(v7468)
  t511 = extract<15:8>(v7468)
  t512 = (v4480 & 0x7fffffff)
  t513 = (v4480 & 0x1764b95a)
  t514 = (v8751 + v8751)
  t515 = (0x1764b95a + v4480)
  t516 = (v8768 & 0x7fffffff)
  t517 = -(v8759)
  t518 = extract<31:0>((v8735 + v8786))
  t519 = (v8794 + 0x1764b95a)
  t520 = (v8797 & 0x7fffffff)
  t521 = (v4480 >> 0x1f)
  t522 = (v4480 >> 0x1e)
  t523 = (v8824 & 0xfffffffe)
  t524 = (v8806 - v8777)
  t525 = (v8777 - v8739)
  t526 = ((v8816 + 0x1) + zext<?>(v8861))
  t527 = (v8869 - v8832)
  t528 = (v8880 - extract<31:0>(v8857))
  t529 = (v8832 | extract<31:0>(v8857))
  t530 = (v8889 - v8869)
  t531 = (v8869 - v8816)
  t532 = extract<63:56>(v8725)
  t533 = extract<55:48>(v8725)
  t534 = extract<47:40>(v8725)
  t535 = extract<39:32>(v8725)
  t536 = extract<31:24>(v8725)
  t537 = extract<23:16>(v8725)
  t538 = extract<15:8>(v8725)
  t539 = -((((((~(v8933) & ~(v8937)) == 1) ? 0x1 : 0x0) | ((((~(v8851) & ~(v8855)) == 1) ? 0x1 : 0x0) & ((v8920 == 1) ? 0x1 : 0x0))) - zext<?>(v8950)))
  t540 = zext<?>(v9053)
  t541 = extract<7:0>(v9912)
  t542 = (0x2 * extract<7:0>(v9912))
  t543 = (0x3 * extract<7:0>(v9912))
  t544 = (0x4 * extract<7:0>(v9912))
  t545 = (0x5 * extract<7:0>(v9912))
  t546 = (0x6 * extract<7:0>(v9912))
  t547 = (0x7 * extract<7:0>(v9912))
  t548 = (0x8 * extract<7:0>(v9912))
  t549 = (0x9 * extract<7:0>(v9912))
  t550 = (0xa * extract<7:0>(v9912))
  t551 = (0xb * extract<7:0>(v9912))
  t552 = (0xc * extract<7:0>(v9912))
  t553 = (0xd * extract<7:0>(v9912))
  t554 = (0xe * extract<7:0>(v9912))
  t555 = (0xf * extract<7:0>(v9912))
  t556 = (0x10 * extract<7:0>(v9912))
  t557 = (0x11 * extract<7:0>(v9912))
  t558 = (0x12 * extract<7:0>(v9912))
  t559 = (0x13 * extract<7:0>(v9912))
  t560 = (0x14 * extract<7:0>(v9912))
  t561 = (0x15 * extract<7:0>(v9912))
  t562 = (0x16 * extract<7:0>(v9912))
  t563 = (0x17 * extract<7:0>(v9912))
  t564 = (0x18 * extract<7:0>(v9912))
  t565 = (0x19 * extract<7:0>(v9912))
  t566 = (0x1a * extract<7:0>(v9912))
  t567 = (0x1b * extract<7:0>(v9912))
  t568 = (0x1c * extract<7:0>(v9912))
  t569 = (0x1d * extract<7:0>(v9912))
  t570 = (0x1e * extract<7:0>(v9912))
  t571 = (0x1f * extract<7:0>(v9912))
  t572 = (0x20 * extract<7:0>(v9912))
  t573 = (0x21 * extract<7:0>(v9912))
  t574 = (0x22 * extract<7:0>(v9912))
  t575 = (0x23 * extract<7:0>(v9912))
  t576 = (0x24 * extract<7:0>(v9912))
  t577 = (0x25 * extract<7:0>(v9912))
  t578 = (0x26 * extract<7:0>(v9912))
  t579 = (0x27 * extract<7:0>(v9912))
  t580 = (0x28 * extract<7:0>(v9912))
  t581 = (0x29 * extract<7:0>(v9912))
  t582 = (0x2a * extract<7:0>(v9912))
  t583 = (0x2b * extract<7:0>(v9912))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e4b216: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142521602: mov rbp, rsp
    rbp = v2770;

    // 0x14252160c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142521614: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142521643: mov rsi, rcx
    rsi = v2792;

    // 0x142521650: mov r9, rsi
    r9 = v2850;

    // 0x142521668: lea rdx, [rdi + r8]
    rdx = v2835;

    // 0x142521693: sub rax, rdi
    rax = v2934;

    // 0x1425216a7: add rdx, r8
    rdx = v2893;

    // 0x1425216ed: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1425216ff: mov r9, rdx
    r9 = v3050;

    // 0x142521702: xor r9, rsi
    r9 = v3052;

    // 0x142521709: mov rcx, r9
    rcx = v3063;

    // 0x142521710: mov rax, r9
    rax = v3063;

    // 0x142521717: shr rax, cl
    rax = v3078;

    // 0x142521727: mov r14, rdx
    r14 = v3050;

    // 0x14252172a: xor r14, r9
    r14 = v3099;

    // 0x142521731: mov rcx, r14
    rcx = v3110;

    // 0x142521738: mov r15, r14
    r15 = v3110;

    // 0x142521750: mov rsi, rax
    rsi = v3139;

    // 0x14252176f: mov r14, rdx
    r14 = v3050;

    // 0x142521776: xor r14, r9
    r14 = v3182;

    // 0x14252177d: mov rcx, r14
    rcx = v3204;

    // 0x142521784: mov r15, r14
    r15 = v3204;

    // 0x1425217c6: xor rdx, rax
    rdx = v3292;

    // 0x1425217cd: mov rcx, rdx
    rcx = v3301;

    // 0x1425217d4: mov r14, rdx
    r14 = v3301;

    // 0x1425217db: shr r14, cl
    r14 = v3316;

    // 0x142521802: mov rsi, qword ptr [rbp - 8]
    rsi = v2850;

    // 0x142521809: sub r11, rdi
    r11 = v3378;

    // 0x142521815: imul rbx, rcx
    rbx = v3042;

    // 0x14252181c: sub r11, r8
    r11 = v3418;

    // 0x14252182c: mov r9, r13
    r9 = v2794;

    // 0x14252184c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2912;

    // 0x142521870: mov rbx, r10
    rbx = v3000;

    // 0x142521891: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14252189c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425218a8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1425218b4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1425218c0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1425218cf: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1425218de: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1425218f9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142521908: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2964;

    // 0x14252191d: mov r15, rsi
    r15 = v3376;

    // 0x142521930: mov r12, qword ptr [rbp - 0x10]
    r12 = v2813;

    // 0x142521948: sub rsi, rax
    rsi = v3743;

    // 0x142521965: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3013;

    // 0x142521969: mov r8, rdi
    r8 = v3778;

    // 0x142521991: mov r10, qword ptr [rbp - 0x70]
    r10 = v3396;

    // 0x142521995: imul r9, r10
    r9 = v3792;

    // 0x142521999: mov rsi, rcx
    rsi = v3810;

    // 0x1425219a3: sub rsi, rax
    rsi = v3839;

    // 0x1425219a9: add rax, rcx
    rax = v3837;

    // 0x1425219b0: add rax, rdx
    rax = v3863;

    // 0x1425219b3: sub rsi, rdx
    rsi = v3855;

    // 0x142521a02: mov r8, rdi
    r8 = v3778;

    // 0x142521a05: mov rbx, rdi
    rbx = v3778;

    // 0x142521a18: mov rcx, r12
    rcx = v3728;

    // 0x142521a1f: mov r8, r15
    r8 = v3708;

    // 0x142521a22: sub r8, rsi
    r8 = v3985;

    // 0x142521a2f: add rsi, rdi
    rsi = v4011;

    // 0x142521a32: mov rdi, r11
    rdi = v3480;

    // 0x142521a39: add rsi, rax
    rsi = v4013;

    // 0x142521a3c: sub rdx, rax
    rdx = v4003;

    // 0x142521a4c: imul r9, r10
    r9 = v3971;

    // 0x142521a50: mov r12, r10
    r12 = v3829;

    // 0x142521a84: mov r10, rdi
    r10 = v4021;

    // 0x142521a97: sub rdx, r8
    rdx = v4118;

    // 0x142521aae: add rax, r8
    rax = v4144;

    // 0x142521abe: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3000;

    // 0x142521ac6: add rdx, r9
    rdx = v4162;

    // 0x142521ac9: mov r14, rdx
    r14 = v4176;

    // 0x142521b01: sub rdx, rax
    rdx = v4237;

    // 0x142521b1e: mov rdx, rbx
    rdx = v3959;

    // 0x142521b34: sub r9, rax
    r9 = v4292;

    // 0x142521b3b: add rax, rcx
    rax = v4308;

    // 0x142521b42: add rax, r8
    rax = v4310;

    // 0x142521b45: sub r9, r8
    r9 = v4300;

    // 0x142521b55: imul rbx, r12
    rbx = v4284;

    // 0x142521b68: mov r8, qword ptr [rbp - 0x30]
    r8 = v3810;

    // 0x142521b6c: mov r15, qword ptr [rbp - 0x98]
    r15 = v3586;

    // 0x142521b73: sub r8, r15
    r8 = t1;

    // 0x142521b7a: mov rbx, rdi
    rbx = v4170;

    // 0x142521b7d: add r8, r15
    r8 = v4381;

    // 0x142521b84: mov rsi, qword ptr [r11 + rsi]
    rsi = v4397;

    // 0x142521b8f: mov r8, r11
    r8 = v4418;

    // 0x142521b92: sub r8, rsi
    r8 = t2;

    // 0x142521b99: sub rsi, r14
    rsi = t3;

    // 0x142521b9c: mov r9, rsi
    r9 = v4432;

    // 0x142521b9f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2813;

    // 0x142521ba7: sub rsi, r9
    rsi = v4432;

    // 0x142521baa: imul r8, r12
    r8 = v4422;

    // 0x142521bae: add r8, rsi
    r8 = t4;

    // 0x142521bb1: add r9, r14
    r9 = v4430;

    // 0x142521bb8: mov esi, dword ptr [r8 + r9]
    rsi = t5;

    // 0x142521bbc: mov rax, qword ptr [rdx + rax]
    rax = v4397;

    // 0x142521bc0: mov rdx, r11
    rdx = v4418;

    // 0x142521bc3: sub rdx, rax
    rdx = t6;

    // 0x142521bc6: mov r9, r14
    r9 = v4430;

    // 0x142521bc9: sub rax, r14
    rax = t7;

    // 0x142521bcc: mov r8, rax
    r8 = v4497;

    // 0x142521bd3: sub rax, r8
    rax = v4497;

    // 0x142521bd6: imul rdx, r12
    rdx = v4487;

    // 0x142521bda: mov r14, r12
    r14 = v4057;

    // 0x142521bdd: add rdx, rax
    rdx = t8;

    // 0x142521be0: add r8, r9
    r8 = v4495;

    // 0x142521be3: mov r10, r9
    r10 = v4495;

    // 0x142521bf2: mov r11, rbx
    r11 = v4395;

    // 0x142521bfa: mov rdx, rsi
    rdx = v4481;

    // 0x142521bfd: and esi, ebx
    rsi = t9;

    // 0x142521bff: mov eax, edx
    rax = t5;

    // 0x142521c01: and eax, 0x698
    rax = t10;

    // 0x142521c06: add eax, eax
    rax = t11;

    // 0x142521c08: lea r9d, [rdx + 0xe98]
    r9 = t12;

    // 0x142521c0f: and r9d, ebx
    r9 = t13;

    // 0x142521c12: neg eax
    rax = t14;

    // 0x142521c14: lea r8d, [rdx + rax]
    r8 = t15;

    // 0x142521c18: add r8d, 0xe98
    r8 = t16;

    // 0x142521c1f: and r8d, ebx
    r8 = t17;

    // 0x142521c22: mov eax, edx
    rax = t5;

    // 0x142521c24: mov rdi, rdx
    rdi = v4573;

    // 0x142521c27: shr eax, 0xc
    rax = t18;

    // 0x142521c2a: mov r15d, eax
    r15 = t18;

    // 0x142521c2d: and r15d, ebx
    r15 = t19;

    // 0x142521c30: shr edx, 0xb
    rdx = t20;

    // 0x142521c33: and edx, 0xbad
    rdx = t21;

    // 0x142521c40: seta r12b
    r12 = t22;

    // 0x142521c48: adc ax, 0
    rax = t23;

    // 0x142521c4c: add eax, 0x5d6
    rax = t24;

    // 0x142521c51: mov esi, eax
    rsi = t24;

    // 0x142521c53: sub esi, edx
    rsi = t25;

    // 0x142521c55: sub esi, r12d
    rsi = t26;

    // 0x142521c58: mov r9d, esi
    r9 = t26;

    // 0x142521c5b: shl esi, 0xc
    rsi = t27;

    // 0x142521c5e: or esi, r8d
    rsi = t28;

    // 0x142521c61: and r9d, ebx
    r9 = t29;

    // 0x142521c64: and eax, ebx
    rax = t30;

    // 0x142521c66: mov ebx, edi
    rbx = t5;

    // 0x142521c68: shr ebx, 0x18
    rbx = t31;

    // 0x142521c6b: mov r8d, edi
    r8 = t5;

    // 0x142521c6e: shr r8d, 0x17
    r8 = t32;

    // 0x142521c72: and r8b, 0x2c
    r8 = t33;

    // 0x142521c7a: seta r9b
    r9 = t34;

    // 0x142521c7e: add edx, r12d
    rdx = t35;

    // 0x142521c81: neg edx
    rdx = t36;

    // 0x142521c89: sete dl
    rdx = t37;

    // 0x142521c8c: and r12b, dl
    r12 = t38;

    // 0x142521c8f: or r12b, r9b
    r12 = t39;

    // 0x142521c92: or r12b, r8b
    r12 = t40;

    // 0x142521c99: adc bl, 0
    rbx = t41;

    // 0x142521c9c: sub bl, r12b
    rbx = t42;

    // 0x142521c9f: add bl, 0x96
    rbx = t43;

    // 0x142521ca2: movzx eax, bl
    rax = t44;

    // 0x142521ca5: shl eax, 0x18
    rax = t45;

    // 0x142521ca8: and esi, 0xffffff
    rsi = t46;

    // 0x142521cae: or esi, eax
    rsi = t47;

    // 0x142521cb0: mov edx, edi
    rdx = t5;

    // 0x142521cb2: and edx, 0x7fffb95a
    rdx = t48;

    // 0x142521cb8: add edx, edx
    rdx = t49;

    // 0x142521cbf: lea ebx, [rdi + rax]
    rbx = t50;

    // 0x142521cc8: and ebx, r8d
    rbx = t51;

    // 0x142521ccb: neg edx
    rdx = t52;

    // 0x142521ccd: add edx, edi
    rdx = t53;

    // 0x142521ccf: add edx, 0xb95a
    rdx = t54;

    // 0x142521cd5: and edx, r8d
    rdx = t55;

    // 0x142521cd8: mov r12d, edi
    r12 = t5;

    // 0x142521cdb: shr r12d, 0x11
    r12 = t56;

    // 0x142521cdf: mov r8d, edi
    r8 = t5;

    // 0x142521ce2: shr r8d, 0x10
    r8 = t57;

    // 0x142521ce6: and r8d, 0x1764
    r8 = t58;

    // 0x142521cf2: seta r9b
    r9 = t59;

    // 0x142521cf6: or r9d, r8d
    r9 = t60;

    // 0x142521cfb: mov r15d, r12d
    r15 = t56;

    // 0x142521cfe: adc r15w, 0
    r15 = t61;

    // 0x142521d03: sub r15d, r9d
    r15 = t62;

    // 0x142521d06: shl r15d, 0x11
    r15 = t63;

    // 0x142521d0a: or r15d, edx
    r15 = t64;

    // 0x142521d12: mov edx, edi
    rdx = t5;

    // 0x142521d14: and edx, eax
    rdx = t65;

    // 0x142521d16: add edx, edx
    rdx = t66;

    // 0x142521d18: lea r8d, [rdi + rax]
    r8 = t67;

    // 0x142521d21: and r8d, ebx
    r8 = t68;

    // 0x142521d24: neg edx
    rdx = t69;

    // 0x142521d26: add edx, edi
    rdx = t70;

    // 0x142521d28: add edx, 0xfa51
    rdx = t71;

    // 0x142521d32: and edx, ebx
    rdx = t72;

    // 0x142521d34: sub r15d, esi
    r15 = t73;

    // 0x142521d37: add r15d, 0x97640000
    r15 = t74;

    // 0x142521d3e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2912;

    // 0x142521d46: shr edi, 0x12
    rdi = t75;

    // 0x142521d49: and r12d, 0x2a46
    r12 = t76;

    // 0x142521d56: seta r9b
    r9 = t77;

    // 0x142521d5a: or r9d, r12d
    r9 = t78;

    // 0x142521d60: adc di, 0
    rdi = t79;

    // 0x142521d64: sub edi, r9d
    rdi = t80;

    // 0x142521d67: shl edi, 0x12
    rdi = t81;

    // 0x142521d6a: or edi, edx
    rdi = t82;

    // 0x142521d6c: sub edi, esi
    rdi = t83;

    // 0x142521d6e: sub edi, r15d
    rdi = t83;

    // 0x142521d71: add edi, 0xd48c0000
    rdi = t84;

    // 0x142521d77: mov r12, r11
    r12 = v4569;

    // 0x142521d81: add edi, esi
    rdi = t47;

    // 0x142521d96: mov rdi, qword ptr [rbp - 8]
    rdi = v2850;

    // 0x142521daa: mov r11, qword ptr [rbp - 0x10]
    r11 = v2813;

    // 0x142521dc2: sub rdx, rax
    rdx = v5371;

    // 0x142521ddf: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3013;

    // 0x142521de3: mov r8, rbx
    r8 = v5406;

    // 0x142521df9: mov r8, r10
    r8 = v4541;

    // 0x142521dfc: add r8, rax
    r8 = v5436;

    // 0x142521dff: sub rdx, rax
    rdx = v5428;

    // 0x142521e06: add r8, rsi
    r8 = v5438;

    // 0x142521e10: sub rdx, rsi
    rdx = v5446;

    // 0x142521e20: imul r9, r14
    r9 = v5420;

    // 0x142521e60: add r15, rax
    r15 = v5520;

    // 0x142521e8d: mov r8, rbx
    r8 = v5406;

    // 0x142521ea0: imul rsi, r14
    rsi = v5625;

    // 0x142521eab: sub rdx, rax
    rdx = v5641;

    // 0x142521ec2: add r15, rax
    r15 = v5675;

    // 0x142521ec9: add r15, rcx
    r15 = v5683;

    // 0x142521ed1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3651;

    // 0x142521ed5: mov r8, rsi
    r8 = v5705;

    // 0x142521ed8: and r8, rax
    r8 = t85;

    // 0x142521edb: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3050;

    // 0x142521edf: mov r11, rcx
    r11 = v5716;

    // 0x142521ee5: mov r12, rcx
    r12 = v5716;

    // 0x142521eef: shr rsi, 0x18
    rsi = t86;

    // 0x142521ef3: and rsi, rax
    rsi = t87;

    // 0x142521efe: mov rax, r8
    rax = v5709;

    // 0x142521f09: mov rdx, rax
    rdx = v5774;

    // 0x142521f10: add rdx, r8
    rdx = v5770;

    // 0x142521f13: mov r14, rsi
    r14 = v5750;

    // 0x142521f1a: mov r13, r14
    r13 = v5797;

    // 0x142521f21: add r13, rdx
    r13 = v5787;

    // 0x142521f34: mov r9, qword ptr [rbp - 0x88]
    r9 = v3612;

    // 0x142521f3b: lea r10, [r9 + r13]
    r10 = v5834;

    // 0x142521f42: add r13, r13
    r13 = v5838;

    // 0x142521f45: mov rbx, r10
    rbx = v5836;

    // 0x142521f48: sub r10, r13
    r10 = v5836;

    // 0x142521f4f: mov r12, qword ptr [rbp - 0x38]
    r12 = v3651;

    // 0x142521f53: shr r12, 0x30
    r12 = t88;

    // 0x142521f6f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3000;

    // 0x142521f73: mov rcx, qword ptr [rbp - 8]
    rcx = v5499;

    // 0x142521f89: mov r11, r9
    r11 = v5834;

    // 0x142521f8c: and r11, rcx
    r11 = t89;

    // 0x142521f8f: and rbx, rcx
    rbx = t90;

    // 0x142521f92: mov r14, r9
    r14 = v5834;

    // 0x142521f95: shr r14, 0x28
    r14 = t91;

    // 0x142521f99: mov r13, rdi
    r13 = v5827;

    // 0x142521fb9: shr r9, 0x27
    r9 = t92;

    // 0x142521fc6: adc r13d, r14d
    r13 = t93;

    // 0x142521fc9: add r13d, eax
    r13 = t93;

    // 0x142521fcc: and r10, rcx
    r10 = t94;

    // 0x142521fd2: sbb r13d, edi
    r13 = t93;

    // 0x142521fd5: shl r13, 0x28
    r13 = t95;

    // 0x142521fd9: or r13, r10
    r13 = t96;

    // 0x142521fe0: mov rax, qword ptr [rbp - 0x98]
    rax = v3586;

    // 0x142521fe7: sub rax, r13
    rax = t97;

    // 0x142521fea: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2813;

    // 0x142521ff2: mov r14, qword ptr [rbp - 0x30]
    r14 = v3810;

    // 0x142521ff6: sub r14, r13
    r14 = t98;

    // 0x142521ff9: sub r14, rax
    r14 = v6149;

    // 0x142521ffc: add rax, r13
    rax = v6113;

    // 0x142522003: add r14, rax
    r14 = v6165;

    // 0x142522006: mov r13, r14
    r13 = v6177;

    // 0x142522013: mov r9, qword ptr [rbp - 0x58]
    r9 = v3050;

    // 0x142522017: mov rdx, r9
    rdx = v6189;

    // 0x14252201a: xor rdx, rax
    rdx = v6187;

    // 0x142522021: mov rcx, rdx
    rcx = v6200;

    // 0x142522028: mov rsi, rdx
    rsi = v6200;

    // 0x14252203c: mov r8, r9
    r8 = v6189;

    // 0x14252203f: mov r10, r9
    r10 = v6189;

    // 0x142522042: xor r8, rdi
    r8 = v6229;

    // 0x142522049: mov rcx, r8
    rcx = v6242;

    // 0x142522050: mov r9, r8
    r9 = v6242;

    // 0x142522072: mov rdi, r10
    rdi = v6233;

    // 0x142522075: xor rdi, rdx
    rdi = v6293;

    // 0x14252207c: mov rcx, rdi
    rcx = v6304;

    // 0x142522083: mov rax, rdi
    rax = v6304;

    // 0x1425220a1: mov rdi, r10
    rdi = v6233;

    // 0x1425220a4: xor rdi, rdx
    rdi = v6351;

    // 0x1425220ab: mov rcx, rdi
    rcx = v6362;

    // 0x1425220b2: mov r8, rdi
    r8 = v6362;

    // 0x142522109: mov r8, r10
    r8 = v6233;

    // 0x14252210c: xor r8, rdi
    r8 = v6471;

    // 0x142522113: mov rcx, r8
    rcx = v6482;

    // 0x14252211a: mov r9, r8
    r9 = v6482;

    // 0x142522124: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4533;

    // 0x142522128: mov r10, qword ptr [rbp - 0x68]
    r10 = v4554;

    // 0x14252212c: mov edx, dword ptr [rbp - 0x9c]
    rdx = t47;

    // 0x142522153: mov r10, rsi
    r10 = v6559;

    // 0x142522160: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3638;

    // 0x142522167: mov r8, r9
    r8 = v6565;

    // 0x14252216a: xor r8, rdi
    r8 = t99;

    // 0x14252216d: imul r8, rdi
    r8 = t100;

    // 0x142522171: mov rcx, r8
    rcx = v6576;

    // 0x142522174: shr rcx, 0x3c
    rcx = t101;

    // 0x142522178: mov rsi, r8
    rsi = v6576;

    // 0x14252217b: shr rsi, 0x20
    rsi = t102;

    // 0x14252217f: shr rsi, cl
    rsi = t103;

    // 0x142522182: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4176;

    // 0x142522186: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5458;

    // 0x14252218d: mov r11, qword ptr [rbp - 8]
    r11 = v5930;

    // 0x14252219c: xor rsi, r8
    rsi = t104;

    // 0x14252219f: imul rsi, rdi
    rsi = t105;

    // 0x1425221ad: mov r8, r9
    r8 = v6565;

    // 0x1425221b0: xor r8, rdi
    r8 = t106;

    // 0x1425221b3: imul r8, rdi
    r8 = t107;

    // 0x1425221b7: mov rcx, r8
    rcx = v6662;

    // 0x1425221ba: shr rcx, 0x3c
    rcx = t108;

    // 0x1425221be: mov rax, r8
    rax = v6662;

    // 0x1425221c1: shr rax, 0x20
    rax = t109;

    // 0x1425221c5: shr rax, cl
    rax = t110;

    // 0x1425221c8: xor rax, r8
    rax = t111;

    // 0x1425221cb: imul rax, rdi
    rax = t112;

    // 0x1425221cf: xor rax, rsi
    rax = t113;

    // 0x1425221dc: mov r8, r9
    r8 = v6565;

    // 0x1425221df: mov r11, r9
    r11 = v6565;

    // 0x1425221e2: xor r8, rdi
    r8 = t114;

    // 0x1425221e5: imul r8, rdi
    r8 = t115;

    // 0x1425221e9: mov rcx, r8
    rcx = v6722;

    // 0x1425221ec: shr rcx, 0x3c
    rcx = t116;

    // 0x1425221f0: mov r9, r8
    r9 = v6722;

    // 0x1425221f3: shr r9, 0x20
    r9 = t117;

    // 0x1425221f7: shr r9, cl
    r9 = t118;

    // 0x142522204: xor rcx, rax
    rcx = t119;

    // 0x142522207: xor r9, r8
    r9 = t120;

    // 0x14252220a: imul r9, rdi
    r9 = t121;

    // 0x14252220e: xor r9, rsi
    r9 = t122;

    // 0x14252221b: xor rax, r9
    rax = t123;

    // 0x142522222: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2794;

    // 0x14252223c: mov rdi, r12
    rdi = v6813;

    // 0x14252223f: sub rdi, r14
    rdi = v6815;

    // 0x142522246: or rax, rcx
    rax = t124;

    // 0x142522249: sete al
    rax = t125;

    // 0x142522256: mov r10, r11
    r10 = v6713;

    // 0x142522259: mov rdx, r11
    rdx = v6713;

    // 0x14252225c: xor r10, r8
    r10 = t126;

    // 0x14252225f: imul r10, r8
    r10 = t127;

    // 0x142522263: mov rcx, r10
    rcx = v6851;

    // 0x142522266: shr rcx, 0x3c
    rcx = t128;

    // 0x14252226a: mov r11, r10
    r11 = v6851;

    // 0x14252226d: shr r11, 0x20
    r11 = t129;

    // 0x142522271: shr r11, cl
    r11 = t130;

    // 0x142522282: xor r11, r10
    r11 = t131;

    // 0x142522285: imul r11, r8
    r11 = t132;

    // 0x142522289: mov rcx, rbx
    rcx = v6141;

    // 0x14252228e: xor r11, rsi
    r11 = t133;

    // 0x1425222a4: sete r8b
    r8 = t134;

    // 0x1425222bc: xor rdx, rax
    rdx = t135;

    // 0x1425222bf: imul rdx, rax
    rdx = t136;

    // 0x1425222c3: mov rcx, rdx
    rcx = v6963;

    // 0x1425222c6: shr rcx, 0x3c
    rcx = t137;

    // 0x1425222ca: mov r11, rdx
    r11 = v6963;

    // 0x1425222cd: shr r11, 0x20
    r11 = t138;

    // 0x1425222d1: shr r11, cl
    r11 = t139;

    // 0x1425222d4: xor r11, rdx
    r11 = t140;

    // 0x1425222d7: imul r11, rax
    r11 = t141;

    // 0x1425222db: xor r11, rsi
    r11 = t142;

    // 0x1425222e2: add rdi, r14
    rdi = v6787;

    // 0x1425222e5: mov rcx, r11
    rcx = v7003;

    // 0x1425222e8: sub rcx, rdi
    rcx = v7029;

    // 0x1425222f5: add rax, rcx
    rax = t143;

    // 0x142522306: mov r10, qword ptr [rbp - 0x50]
    r10 = v4644;

    // 0x14252230a: mov r8, r10
    r8 = v7055;

    // 0x14252230d: xor r8, rdx
    r8 = t144;

    // 0x142522310: imul r8, rdx
    r8 = t145;

    // 0x142522314: mov rcx, r8
    rcx = v7066;

    // 0x142522317: shr rcx, 0x3c
    rcx = t146;

    // 0x14252231b: mov rsi, r8
    rsi = v7066;

    // 0x14252231e: shr rsi, 0x20
    rsi = t147;

    // 0x142522322: shr rsi, cl
    rsi = t148;

    // 0x142522325: add rax, rdi
    rax = v7021;

    // 0x142522328: xor rsi, r8
    rsi = t149;

    // 0x14252232b: imul rsi, rdx
    rsi = t150;

    // 0x142522339: mov rdi, r10
    rdi = v7055;

    // 0x14252233c: mov r14, r10
    r14 = v7055;

    // 0x14252233f: xor rdi, rdx
    rdi = t151;

    // 0x142522342: imul rdi, rdx
    rdi = t152;

    // 0x142522346: mov rcx, rdi
    rcx = v7127;

    // 0x142522349: shr rcx, 0x3c
    rcx = t153;

    // 0x14252234d: mov r8, rdi
    r8 = v7127;

    // 0x142522350: shr r8, 0x20
    r8 = t154;

    // 0x142522354: shr r8, cl
    r8 = t155;

    // 0x142522357: xor r8, rdi
    r8 = t156;

    // 0x14252235a: imul r8, rdx
    r8 = t157;

    // 0x14252235e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2912;

    // 0x142522367: mov r15, r9
    r15 = v6791;

    // 0x142522374: sub rdx, rax
    rdx = v7180;

    // 0x142522382: xor r8, rsi
    r8 = t158;

    // 0x142522394: sete dil
    rdi = t159;

    // 0x1425223a2: xor r10, r8
    r10 = t160;

    // 0x1425223a5: imul r10, r8
    r10 = t161;

    // 0x1425223a9: mov rcx, r10
    rcx = v7242;

    // 0x1425223ac: shr rcx, 0x3c
    rcx = t162;

    // 0x1425223b0: mov r11, r10
    r11 = v7242;

    // 0x1425223b3: shr r11, 0x20
    r11 = t163;

    // 0x1425223b7: shr r11, cl
    r11 = t164;

    // 0x1425223bc: xor r11, r10
    r11 = t165;

    // 0x1425223bf: imul r11, r8
    r11 = t166;

    // 0x1425223c3: xor r11, rsi
    r11 = t167;

    // 0x1425223d5: sete bl
    rbx = t168;

    // 0x1425223e2: mov r10, r14
    r10 = v7118;

    // 0x1425223e5: xor r10, r8
    r10 = t169;

    // 0x1425223e8: imul r10, r8
    r10 = t170;

    // 0x1425223ec: mov rcx, r10
    rcx = v7326;

    // 0x1425223ef: shr rcx, 0x3c
    rcx = t171;

    // 0x1425223f3: mov r11, r10
    r11 = v7326;

    // 0x1425223f6: shr r11, 0x20
    r11 = t172;

    // 0x1425223fa: shr r11, cl
    r11 = t173;

    // 0x1425223fd: xor r11, r10
    r11 = t174;

    // 0x142522400: imul r11, r8
    r11 = t175;

    // 0x142522404: xor r11, rsi
    r11 = t176;

    // 0x142522419: sete cl
    rcx = t177;

    // 0x14252241c: and ecx, ebx
    rcx = t178;

    // 0x14252241e: mov r11, rcx
    r11 = v7388;

    // 0x14252242b: mov r10, r14
    r10 = v7118;

    // 0x14252242e: xor r10, r8
    r10 = t179;

    // 0x142522431: imul r10, r8
    r10 = t180;

    // 0x142522435: mov rcx, r10
    rcx = v7408;

    // 0x142522438: shr rcx, 0x3c
    rcx = t181;

    // 0x14252243c: mov r9, r10
    r9 = v7408;

    // 0x14252243f: shr r9, 0x20
    r9 = t182;

    // 0x142522443: shr r9, cl
    r9 = t183;

    // 0x142522449: mov r13, r11
    r13 = v7437;

    // 0x142522450: xor r9, r10
    r9 = t184;

    // 0x142522453: imul r9, r8
    r9 = t185;

    // 0x142522457: xor r9, rsi
    r9 = t186;

    // 0x14252245e: mov rdi, r9
    rdi = v7468;

    // 0x142522461: sub rdi, rax
    rdi = v7486;

    // 0x142522464: sub rdi, rdx
    rdi = v7488;

    // 0x142522471: mov r11, r14
    r11 = v7118;

    // 0x142522474: xor r11, r8
    r11 = t187;

    // 0x142522477: imul r11, r8
    r11 = t188;

    // 0x14252247b: mov rcx, r11
    rcx = v7515;

    // 0x14252247e: shr rcx, 0x3c
    rcx = t189;

    // 0x142522482: mov r10, r11
    r10 = v7515;

    // 0x142522485: shr r10, 0x20
    r10 = t190;

    // 0x142522489: shr r10, cl
    r10 = t191;

    // 0x142522496: add rsi, rdi
    rsi = t192;

    // 0x142522499: xor r10, r11
    r10 = t193;

    // 0x14252249c: imul r10, r8
    r10 = t194;

    // 0x1425224aa: mov r11, r14
    r11 = v7118;

    // 0x1425224ad: xor r11, r8
    r11 = t195;

    // 0x1425224b0: imul r11, r8
    r11 = t196;

    // 0x1425224b4: mov rcx, r11
    rcx = v7576;

    // 0x1425224b7: shr rcx, 0x3c
    rcx = t197;

    // 0x1425224bb: mov rdi, r11
    rdi = v7576;

    // 0x1425224be: shr rdi, 0x20
    rdi = t198;

    // 0x1425224c2: shr rdi, cl
    rdi = t199;

    // 0x1425224c5: xor rdi, r11
    rdi = t200;

    // 0x1425224c8: imul rdi, r8
    rdi = t201;

    // 0x1425224cc: xor r10, rdi
    r10 = t202;

    // 0x1425224d9: xor r8, r10
    r8 = t203;

    // 0x1425224e6: mov rbx, r14
    rbx = v7118;

    // 0x1425224e9: xor rbx, r11
    rbx = t204;

    // 0x1425224ec: imul rbx, r11
    rbx = t205;

    // 0x1425224f0: mov rcx, rbx
    rcx = v7643;

    // 0x1425224f3: shr rcx, 0x3c
    rcx = t206;

    // 0x1425224f7: mov r10, rbx
    r10 = v7643;

    // 0x1425224fa: shr r10, 0x20
    r10 = t207;

    // 0x1425224fe: shr r10, cl
    r10 = t208;

    // 0x142522501: xor r10, rbx
    r10 = t209;

    // 0x142522504: imul r10, r11
    r10 = t210;

    // 0x142522508: xor r10, rdi
    r10 = t211;

    // 0x142522515: mov rbx, r14
    rbx = v7118;

    // 0x142522518: xor rbx, r11
    rbx = t212;

    // 0x14252251b: imul rbx, r11
    rbx = t213;

    // 0x14252251f: mov rcx, rbx
    rcx = v7701;

    // 0x142522522: shr rcx, 0x3c
    rcx = t214;

    // 0x142522526: mov r14, rbx
    r14 = v7701;

    // 0x142522529: shr r14, 0x20
    r14 = t215;

    // 0x14252252d: shr r14, cl
    r14 = t216;

    // 0x14252253a: xor rcx, r10
    rcx = t217;

    // 0x14252253d: or rcx, r8
    rcx = t218;

    // 0x142522540: xor r14, rbx
    r14 = t219;

    // 0x142522543: imul r14, r11
    r14 = t220;

    // 0x142522547: xor r14, rdi
    r14 = t221;

    // 0x142522554: xor r8, r14
    r8 = t222;

    // 0x14252255b: mov r10, qword ptr [rbp - 0x20]
    r10 = v3000;

    // 0x142522562: mov r11, r15
    r11 = v7178;

    // 0x14252256c: add rdi, rax
    rdi = v7095;

    // 0x14252256f: sub r12, rdi
    r12 = v6813;

    // 0x142522581: or r8, rcx
    r8 = t223;

    // 0x142522584: setne r9b
    r9 = t224;

    // 0x142522588: mov rcx, r10
    rcx = v7777;

    // 0x142522597: mov rbx, rcx
    rbx = v7850;

    // 0x1425225a4: mov r10, qword ptr [rbp - 0x58]
    r10 = v3050;

    // 0x1425225a8: xor r10, r8
    r10 = v7859;

    // 0x1425225af: mov rcx, r10
    rcx = v7870;

    // 0x1425225b6: mov r14, r10
    r14 = v7870;

    // 0x1425225d9: mov rcx, r14
    rcx = v7928;

    // 0x1425225dc: sub rcx, rax
    rcx = v7946;

    // 0x1425225df: sub rcx, rdx
    rcx = v7948;

    // 0x1425225e2: sub rcx, rsi
    rcx = v7956;

    // 0x1425225e5: sub rcx, r12
    rcx = v7964;

    // 0x1425225f5: add rdi, qword ptr [rbp - 0xc0]
    rdi = v3573;

    // 0x1425225fc: add rdi, r12
    rdi = v7990;

    // 0x142522610: add rcx, rax
    rcx = v8008;

    // 0x142522624: mov rbx, r15
    rbx = v7178;

    // 0x142522631: mov r13, r8
    r13 = v8050;

    // 0x142522658: mov r9, qword ptr [rbp - 0x10]
    r9 = v6936;

    // 0x14252265c: mov rdi, qword ptr [rbp - 8]
    rdi = v6795;

    // 0x142522660: or r9, rdi
    r9 = v8103;

    // 0x142522663: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3586;

    // 0x14252266a: lea r14, [rsi + r13]
    r14 = v8112;

    // 0x142522672: mov rax, r10
    rax = v8093;

    // 0x142522675: sub rax, r14
    rax = v8120;

    // 0x142522685: mov r15, qword ptr [rbp - 0x38]
    r15 = v7190;

    // 0x14252269d: sub r11, rcx
    r11 = v8155;

    // 0x1425226bf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7437;

    // 0x1425226c7: sub r11, rcx
    r11 = v8187;

    // 0x1425226ca: sub r11, rbx
    r11 = v8201;

    // 0x1425226e4: imul r11, rsi
    r11 = t225;

    // 0x1425226e8: add r11, r13
    r11 = v8229;

    // 0x1425226eb: sub r11, r14
    r11 = v8233;

    // 0x1425226ee: sub r11, rcx
    r11 = v8241;

    // 0x1425226f1: add r14, qword ptr [rbp - 0x48]
    r14 = v8064;

    // 0x1425226f5: add r14, rcx
    r14 = v8142;

    // 0x1425226f8: sub r11, rbx
    r11 = v8249;

    // 0x1425226fb: add r14, rbx
    r14 = v8197;

    // 0x1425226fe: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7808;

    // 0x142522706: sub r11, rax
    r11 = v8273;

    // 0x142522709: add r14, rax
    r14 = v8291;

    // 0x142522711: add r14, r11
    r14 = v8311;

    // 0x142522722: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3599;

    // 0x142522729: imul rax, rcx
    rax = t226;

    // 0x14252272d: lea r11, [rcx + r13]
    r11 = v8329;

    // 0x142522731: sub r11, r12
    r11 = v8335;

    // 0x142522734: or rdx, r15
    rdx = v8140;

    // 0x142522737: mov rcx, rsi
    rcx = v8289;

    // 0x14252273a: or rcx, qword ptr [rbp - 0x10]
    rcx = v6936;

    // 0x14252273e: or rcx, rdx
    rcx = v8345;

    // 0x142522741: mov rbx, rdx
    rbx = v8345;

    // 0x142522748: add rax, r13
    rax = v8331;

    // 0x14252274b: sub rax, r12
    rax = v8374;

    // 0x14252274e: sub rax, r11
    rax = v8382;

    // 0x142522751: mov r15, qword ptr [rbp - 0x48]
    r15 = v8064;

    // 0x142522755: add r12, r15
    r12 = v8398;

    // 0x142522758: add r12, r11
    r12 = v8370;

    // 0x14252275b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7899;

    // 0x142522763: add r12, rax
    r12 = v8418;

    // 0x142522770: mov rax, qword ptr [rbp - 0xe0]
    rax = v3486;

    // 0x14252277b: add rsi, r13
    rsi = v8434;

    // 0x142522782: sub r10, rsi
    r10 = v8093;

    // 0x142522799: mov r11, rbx
    r11 = v8368;

    // 0x1425227a4: add rdx, r13
    rdx = v8476;

    // 0x1425227a7: sub rdx, rsi
    rdx = v8497;

    // 0x1425227aa: sub rdx, r11
    rdx = v8505;

    // 0x1425227ad: sub r8, r11
    r8 = v8466;

    // 0x1425227b0: add rsi, r15
    rsi = v8398;

    // 0x1425227b3: add rsi, r11
    rsi = v8493;

    // 0x1425227b6: mov r10, qword ptr [rbp - 0x18]
    r10 = v7808;

    // 0x1425227be: sub r8, rdx
    r8 = v8521;

    // 0x1425227c1: add rsi, rdx
    rsi = v8547;

    // 0x1425227c8: add rsi, r8
    rsi = v8567;

    // 0x1425227d5: mov rax, qword ptr [rbp - 0xb0]
    rax = v3638;

    // 0x1425227dc: imul rdx, rax
    rdx = t227;

    // 0x1425227e0: lea r11, [rax + r13]
    r11 = v8581;

    // 0x1425227e4: add rdx, r13
    rdx = v8583;

    // 0x1425227eb: sub rdx, r9
    rdx = v8589;

    // 0x1425227ee: sub r11, r9
    r11 = v8587;

    // 0x1425227f1: add r9, r15
    r9 = v8398;

    // 0x1425227f8: sub r11, rdx
    r11 = v8609;

    // 0x1425227fb: add r9, rdx
    r9 = v8625;

    // 0x1425227fe: mov rbx, rdi
    rbx = v8416;

    // 0x142522801: or rbx, r10
    rbx = v8545;

    // 0x142522808: add r9, r11
    r9 = v8654;

    // 0x142522815: mov r8, qword ptr [rbp - 0x58]
    r8 = v3050;

    // 0x14252281d: mov r15, qword ptr [rbp - 8]
    r15 = v6795;

    // 0x142522821: or rcx, r15
    rcx = v8674;

    // 0x142522824: mov rax, qword ptr [rbp - 0x70]
    rax = v6113;

    // 0x142522828: sub r8, rax
    r8 = t228;

    // 0x14252282f: sub rdx, rax
    rdx = t228;

    // 0x142522832: sub rdx, r8
    rdx = v8697;

    // 0x142522839: add rdx, r8
    rdx = v8693;

    // 0x14252283c: add rdx, rax
    rdx = v8683;

    // 0x142522845: mov rax, qword ptr [rbp - 0x50]
    rax = v4644;

    // 0x142522849: mov r10d, eax
    r10 = t5;

    // 0x14252284c: and r10d, r8d
    r10 = t229;

    // 0x142522855: mov ecx, eax
    rcx = t5;

    // 0x142522857: and ecx, r11d
    rcx = t230;

    // 0x14252285a: add ecx, ecx
    rcx = t231;

    // 0x14252285c: add r11d, eax
    r11 = t232;

    // 0x14252285f: and r11d, r8d
    r11 = t233;

    // 0x142522862: neg ecx
    rcx = t234;

    // 0x142522864: lea edi, [rax + rcx]
    rdi = t235;

    // 0x142522867: add edi, 0x1764b95a
    rdi = t236;

    // 0x14252286d: and edi, r8d
    rdi = t237;

    // 0x142522870: mov r8d, eax
    r8 = t5;

    // 0x142522873: shr r8d, 0x1f
    r8 = t238;

    // 0x142522877: shr eax, 0x1e
    rax = t239;

    // 0x14252287a: and eax, 0xfffffffe
    rax = t240;

    // 0x14252287d: mov rcx, rax
    rcx = v8833;

    // 0x142522886: seta r13b
    r13 = t241;

    // 0x14252288d: mov r10d, r8d
    r10 = t238;

    // 0x142522890: adc r10d, 1
    r10 = t242;

    // 0x142522894: mov eax, r10d
    rax = t242;

    // 0x142522897: sub eax, ecx
    rax = t243;

    // 0x142522899: sub eax, r13d
    rax = t244;

    // 0x14252289c: mov r11, rax
    r11 = v8890;

    // 0x14252289f: shl r11, 0x1f
    r11 = t245;

    // 0x1425228a3: or rdi, r11
    rdi = t246;

    // 0x1425228a6: or ecx, r13d
    rcx = t247;

    // 0x1425228a9: sete r11b
    r11 = t248;

    // 0x1425228ad: and r13b, r11b
    r13 = t249;

    // 0x1425228b3: seta r11b
    r11 = t250;

    // 0x1425228b7: or r11b, r13b
    r11 = t251;

    // 0x1425228bd: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x1425228c4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8020;

    // 0x1425228de: sbb r11b, 0
    r11 = t252;

    // 0x1425228e9: mov rsi, rax
    rsi = v8956;

    // 0x1425228f6: and rax, rdi
    rax = t253;

    // 0x1425228f9: neg r11b
    r11 = t254;

    // 0x1425228fc: movzx ecx, r11b
    rcx = t255;

    // 0x142522900: shl rcx, 0x3e
    rcx = t256;

    // 0x142522904: or rax, rcx
    rax = t257;

    // 0x142522911: imul rcx, rax
    rcx = t258;

    // 0x142522915: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3664;

    // 0x14252291c: sub rcx, rdx
    rcx = v9073;

    // 0x14252291f: mov r9, qword ptr [rbp - 0x38]
    r9 = v7190;

    // 0x142522927: sub rax, rdx
    rax = v9064;

    // 0x14252292a: sub rax, rcx
    rax = v9093;

    // 0x14252292d: mov r10, qword ptr [rbp - 0x28]
    r10 = v7437;

    // 0x142522935: add rax, rcx
    rax = v9089;

    // 0x142522938: add rdx, rax
    rdx = v9115;

    // 0x142522942: add rax, rdx
    rax = v9123;

    // 0x14252294c: mov r14, rsi
    r14 = v9034;

    // 0x142522959: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2794;

    // 0x142522984: add rax, rcx
    rax = v9168;

    // 0x1425229a1: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3677;

    // 0x1425229a8: lea rsi, [rdx + r8]
    rsi = t259;

    // 0x1425229ac: mov r11, qword ptr [rbp - 0x10]
    r11 = v6936;

    // 0x1425229b4: add rax, rsi
    rax = v9206;

    // 0x1425229d6: imul rcx, r8
    rcx = t260;

    // 0x1425229da: add rcx, rdx
    rcx = t261;

    // 0x1425229dd: sub rcx, rsi
    rcx = v9279;

    // 0x1425229e0: add rax, rdi
    rax = v9243;

    // 0x1425229e3: sub rcx, rdi
    rcx = v9287;

    // 0x1425229f3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7808;

    // 0x1425229fb: sub rcx, rdx
    rcx = v9303;

    // 0x1425229fe: add rdx, rax
    rdx = v9295;

    // 0x142522a0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v7899;

    // 0x142522a16: add rax, rcx
    rax = v9345;

    // 0x142522a2a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3573;

    // 0x142522a38: mov r12, r15
    r12 = v8674;

    // 0x142522a48: sub rsi, rax
    rsi = v9380;

    // 0x142522a58: add rdx, qword ptr [rbp - 0x78]
    rdx = t262;

    // 0x142522a60: sub rsi, rdx
    rsi = v9406;

    // 0x142522a70: mov r14, r9
    r14 = v9087;

    // 0x142522a77: mov r8, rsi
    r8 = v9436;

    // 0x142522a7a: sub r8, rdi
    r8 = v9460;

    // 0x142522a8a: add r9, qword ptr [rbp - 0x68]
    r9 = t263;

    // 0x142522a8e: mov r15, r10
    r15 = v9109;

    // 0x142522a95: mov r10, rsi
    r10 = v9436;

    // 0x142522a98: sub r10, rdi
    r10 = v9494;

    // 0x142522a9b: sub r10, r9
    r10 = v9496;

    // 0x142522ab6: sub rsi, rdi
    rsi = v9522;

    // 0x142522ab9: sub rsi, r8
    rsi = v9534;

    // 0x142522abc: sub rsi, r9
    rsi = v9542;

    // 0x142522acc: add rdx, rax
    rdx = v9390;

    // 0x142522acf: add rdx, rdi
    rdx = v9456;

    // 0x142522ad2: add rdx, r9
    rdx = v9490;

    // 0x142522ad5: add rdx, r8
    rdx = v9530;

    // 0x142522ae2: add rax, rdx
    rax = v9600;

    // 0x142522ae5: mov r9, r13
    r9 = v9353;

    // 0x142522aec: add rax, r10
    rax = v9602;

    // 0x142522aef: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x142522b15: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6622;

    // 0x142522b35: lea rsi, [rcx + rdx]
    rsi = v9670;

    // 0x142522b3d: sub rcx, rsi
    rcx = v9666;

    // 0x142522b4a: add rdi, rcx
    rdi = v9686;

    // 0x142522b51: sub rcx, rdi
    rcx = v9678;

    // 0x142522b5e: add r8, rcx
    r8 = v9708;

    // 0x142522b65: sub rcx, r8
    rcx = v9700;

    // 0x142522b72: lea r10, [rcx + r11]
    r10 = v9730;

    // 0x142522b7a: sub rcx, r10
    rcx = v9722;

    // 0x142522b7d: add rdx, rcx
    rdx = v9670;

    // 0x142522b84: sub rcx, rdx
    rcx = v9738;

    // 0x142522b87: add rcx, r11
    rcx = v9730;

    // 0x142522b8e: add rax, qword ptr [rbp - 0xc8]
    rax = v3625;

    // 0x142522b95: add rax, rsi
    rax = v9778;

    // 0x142522b98: add rax, rdi
    rax = v9786;

    // 0x142522b9b: add rax, r8
    rax = v9794;

    // 0x142522b9e: add rax, r10
    rax = v9802;

    // 0x142522ba1: add rax, rdx
    rax = v9810;

    // 0x142522ba4: add rax, rcx
    rax = v9818;

    // 0x142522bb8: mov r12, r13
    r12 = v9624;

    // 0x142522bc2: pop rbp
    rbp = v2057;

    // 0x1403c55e6: mov rsp, r12
    rsp = v9852;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8422;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8571;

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
    r9 = v8658;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8725;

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
    r10 = v9143;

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
    rdx = v9359;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c55f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x1403ded40: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e4b227: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e4b238: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142521601: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142521628: cmp r13, rax
    *(bytes<0>*)<sym> = 0xedad89a8448b3f78;

    // 0x14252162e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2813;

    // 0x142521646: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x142521653: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2850;

    // 0x142521678: cmp r13, rax
    *(bytes<0>*)<sym> = 0x95b59c0bea202180;

    // 0x14252167f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2912;

    // 0x1425216aa: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2964;

    // 0x1425216bb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5359d46fc16b7e4a;

    // 0x1425216d9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3013;

    // 0x14252175f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142521772: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3050;

    // 0x142521798: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3161;

    // 0x1425217a6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425217b6: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x1425217f4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425217fc: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x142521811: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3396;

    // 0x142521859: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3486;

    // 0x142521886: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3000;

    // 0x14252188a: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142521895: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0xfa;
    *(uint8_t*)0x7fff001fed75 = 0xbb;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x95;
    *(uint8_t*)0x7fff001fed72 = 0xe7;
    *(uint8_t*)0x7fff001fed71 = 0xd8;
    *(uint64_t*)0x7fff001fed70 = v3573;

    // 0x1425218a1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v3586;

    // 0x1425218ad: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t355;
    *(uint8_t*)0x7fff001fed5e = t356;
    *(uint8_t*)0x7fff001fed5d = t357;
    *(uint8_t*)0x7fff001fed5c = t358;
    *(uint8_t*)0x7fff001fed5b = t359;
    *(uint8_t*)0x7fff001fed5a = t360;
    *(uint8_t*)0x7fff001fed59 = t361;
    *(uint64_t*)0x7fff001fed58 = v3599;

    // 0x1425218b9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t362;
    *(uint8_t*)0x7fff001fedae = t363;
    *(uint8_t*)0x7fff001fedad = t364;
    *(uint8_t*)0x7fff001fedac = t365;
    *(uint8_t*)0x7fff001fedab = t366;
    *(uint8_t*)0x7fff001fedaa = t367;
    *(uint8_t*)0x7fff001feda9 = t368;
    *(uint64_t*)0x7fff001feda8 = v3612;

    // 0x1425218c8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3625;

    // 0x1425218d7: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v3638;

    // 0x1425218e6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t376;
    *(uint8_t*)0x7fff001fedfe = t377;
    *(uint8_t*)0x7fff001fedfd = t378;
    *(uint8_t*)0x7fff001fedfc = t379;
    *(uint8_t*)0x7fff001fedfb = t380;
    *(uint8_t*)0x7fff001fedfa = t381;
    *(uint8_t*)0x7fff001fedf9 = t382;
    *(uint64_t*)0x7fff001fedf8 = v3651;

    // 0x1425218f2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3664;

    // 0x142521901: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t383;
    *(uint8_t*)0x7fff001fed46 = t384;
    *(uint8_t*)0x7fff001fed45 = t385;
    *(uint8_t*)0x7fff001fed44 = t386;
    *(uint8_t*)0x7fff001fed43 = t387;
    *(uint8_t*)0x7fff001fed42 = t388;
    *(uint8_t*)0x7fff001fed41 = t389;
    *(uint64_t*)0x7fff001fed40 = v3677;

    // 0x14252198d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3810;

    // 0x142521acc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4176;

    // 0x142521b60: mov qword ptr [r11 + rsi], r14
    *(uint64_t*)0x7fff001fedd0 = v4184;

    // 0x142521b80: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fedd7 = t390;
    *(uint8_t*)0x7fff001fedd6 = t391;
    *(uint8_t*)0x7fff001fedd5 = t392;
    *(uint8_t*)0x7fff001fedd4 = t393;
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint64_t*)0x7fff001fedd0 = v4397;

    // 0x142521bb8: mov esi, dword ptr [r8 + r9]
    *(bytes<0>*)<sym> = t397;

    // 0x142521be6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4533;

    // 0x142521bee: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4554;

    // 0x142521bfd: and esi, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x142521c01: and eax, 0x698
    *(bytes<0>*)<sym> = t399;

    // 0x142521c06: add eax, eax
    *(bytes<0>*)<sym> = t400;

    // 0x142521c08: lea r9d, [rdx + 0xe98]
    *(bytes<0>*)<sym> = t401;

    // 0x142521c0f: and r9d, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x142521c12: neg eax
    *(bytes<0>*)<sym> = t403;

    // 0x142521c14: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t404;

    // 0x142521c18: add r8d, 0xe98
    *(bytes<0>*)<sym> = t405;

    // 0x142521c1f: and r8d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x142521c27: shr eax, 0xc
    *(bytes<0>*)<sym> = t407;

    // 0x142521c2d: and r15d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x142521c30: shr edx, 0xb
    *(bytes<0>*)<sym> = t409;

    // 0x142521c33: and edx, 0xbad
    *(bytes<0>*)<sym> = t410;

    // 0x142521c3c: cmp r8w, r9w
    *(bytes<0>*)<sym> = t411;

    // 0x142521c44: cmp r9w, si
    *(bytes<0>*)<sym> = t412;

    // 0x142521c4c: add eax, 0x5d6
    *(bytes<0>*)<sym> = t413;

    // 0x142521c53: sub esi, edx
    *(bytes<0>*)<sym> = t414;

    // 0x142521c55: sub esi, r12d
    *(bytes<0>*)<sym> = t415;

    // 0x142521c5b: shl esi, 0xc
    *(bytes<0>*)<sym> = t416;

    // 0x142521c5e: or esi, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x142521c61: and r9d, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x142521c64: and eax, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x142521c68: shr ebx, 0x18
    *(bytes<0>*)<sym> = t420;

    // 0x142521c6e: shr r8d, 0x17
    *(bytes<0>*)<sym> = t421;

    // 0x142521c76: cmp r9w, ax
    *(bytes<0>*)<sym> = t422;

    // 0x142521c7e: add edx, r12d
    *(bytes<0>*)<sym> = t423;

    // 0x142521c81: neg edx
    *(bytes<0>*)<sym> = t424;

    // 0x142521c83: test edx, 0xfff
    *(bytes<0>*)<sym> = t425;

    // 0x142521c95: cmp ax, r15w
    *(bytes<0>*)<sym> = t426;

    // 0x142521ca2: movzx eax, bl
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x142521ca5: shl eax, 0x18
    *(bytes<0>*)<sym> = t429;

    // 0x142521ca8: and esi, 0xffffff
    *(bytes<0>*)<sym> = t430;

    // 0x142521cae: or esi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x142521cb2: and edx, 0x7fffb95a
    *(bytes<0>*)<sym> = t432;

    // 0x142521cb8: add edx, edx
    *(bytes<0>*)<sym> = t433;

    // 0x142521cbf: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t434;

    // 0x142521cc8: and ebx, r8d
    *(bytes<0>*)<sym> = t435;

    // 0x142521ccb: neg edx
    *(bytes<0>*)<sym> = t436;

    // 0x142521ccd: add edx, edi
    *(bytes<0>*)<sym> = t437;

    // 0x142521ccf: add edx, 0xb95a
    *(bytes<0>*)<sym> = t438;

    // 0x142521cd5: and edx, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x142521cdb: shr r12d, 0x11
    *(bytes<0>*)<sym> = t440;

    // 0x142521ce2: shr r8d, 0x10
    *(bytes<0>*)<sym> = t441;

    // 0x142521ce6: and r8d, 0x1764
    *(bytes<0>*)<sym> = t442;

    // 0x142521cf0: cmp edx, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x142521cf6: or r9d, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x142521cf9: cmp ebx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x142521d03: sub r15d, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x142521d06: shl r15d, 0x11
    *(bytes<0>*)<sym> = t447;

    // 0x142521d0a: or r15d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x142521d14: and edx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x142521d16: add edx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x142521d18: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t451;

    // 0x142521d21: and r8d, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x142521d24: neg edx
    *(bytes<0>*)<sym> = t453;

    // 0x142521d26: add edx, edi
    *(bytes<0>*)<sym> = t454;

    // 0x142521d28: add edx, 0xfa51
    *(bytes<0>*)<sym> = t455;

    // 0x142521d2e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t456;
    *(uint8_t*)0x7fff001fede6 = t457;
    *(uint8_t*)0x7fff001fede5 = t458;
    *(uint8_t*)0x7fff001fede4 = t459;
    *(uint8_t*)0x7fff001fede3 = t394;
    *(uint8_t*)0x7fff001fede2 = t395;
    *(uint8_t*)0x7fff001fede1 = t396;
    *(uint64_t*)0x7fff001fede0 = v4644;

    // 0x142521d32: and edx, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x142521d34: sub r15d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x142521d37: add r15d, 0x97640000
    *(bytes<0>*)<sym> = t462;

    // 0x142521d46: shr edi, 0x12
    *(bytes<0>*)<sym> = t463;

    // 0x142521d49: and r12d, 0x2a46
    *(bytes<0>*)<sym> = t464;

    // 0x142521d53: cmp edx, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x142521d5a: or r9d, r12d
    *(bytes<0>*)<sym> = t466;

    // 0x142521d5d: cmp r8d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x142521d64: sub edi, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x142521d67: shl edi, 0x12
    *(bytes<0>*)<sym> = t469;

    // 0x142521d6a: or edi, edx
    *(bytes<0>*)<sym> = t470;

    // 0x142521d6c: sub edi, esi
    *(bytes<0>*)<sym> = t471;

    // 0x142521d71: add edi, 0xd48c0000
    *(bytes<0>*)<sym> = t472;

    // 0x142521d83: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = t473;
    *(uint8_t*)0x7fff001fed96 = t474;
    *(uint8_t*)0x7fff001fed95 = t475;
    *(uint8_t*)0x7fff001fed94 = t476;
    *(uint32_t*)0x7fff001fed94 = v4913;

    // 0x142521e09: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xed;
    *(uint64_t*)0x7fff001fed60 = v5458;

    // 0x142521e27: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5499;

    // 0x142521e45: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0x11;
    *(uint8_t*)0x7fff001fed8d = 0x69;
    *(uint8_t*)0x7fff001fed8c = 0xb5;
    *(uint8_t*)0x7fff001fed8b = 0xb8;
    *(uint8_t*)0x7fff001fed8a = 0x99;
    *(uint8_t*)0x7fff001fed89 = 0xd0;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x142521f7b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5930;

    // 0x142521fa2: cmp r8, rdx
    *(bytes<0>*)<sym> = v5770;

    // 0x142521fa9: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5827;

    // 0x142521fc3: cmp rbx, r11
    *(bytes<0>*)<sym> = t477;

    // 0x142521fc6: adc r13d, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x142521fcf: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142521fdc: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t479;
    *(uint8_t*)0x7fff001fedc6 = t480;
    *(uint8_t*)0x7fff001fedc5 = t481;
    *(uint8_t*)0x7fff001fedc4 = t482;
    *(uint8_t*)0x7fff001fedc3 = t483;
    *(uint8_t*)0x7fff001fedc2 = t484;
    *(uint8_t*)0x7fff001fedc1 = t485;
    *(uint64_t*)0x7fff001fedc0 = v6113;

    // 0x1425220e3: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xe7;
    *(uint8_t*)0x7fff001fedae = 0x97;
    *(uint8_t*)0x7fff001fedad = 0xcb;
    *(uint8_t*)0x7fff001fedac = 0xdf;
    *(uint8_t*)0x7fff001fedab = 0x15;
    *(uint8_t*)0x7fff001fedaa = 0xfe;
    *(uint8_t*)0x7fff001feda9 = 0x95;
    *(uint64_t*)0x7fff001feda8 = v6427;

    // 0x142522132: mov dword ptr [r10 + rcx], edx
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint32_t*)0x7fff001fedd0 = v4913;

    // 0x14252214c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8b26d27dd9d4d5a5;

    // 0x142522191: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x4b;
    *(uint8_t*)0x7fff001fedd6 = 0xb3;
    *(uint8_t*)0x7fff001fedd5 = 0x18;
    *(uint8_t*)0x7fff001fedd4 = 0xfa;
    *(uint8_t*)0x7fff001fedd3 = 0xe4;
    *(uint8_t*)0x7fff001fedd2 = 0x2d;
    *(uint8_t*)0x7fff001fedd1 = 0x2e;
    *(uint64_t*)0x7fff001fedd0 = v6605;

    // 0x142522198: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6622;

    // 0x14252222e: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6795;

    // 0x14252227e: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff00f = t486;
    *(uint8_t*)0x7fff001ff00e = t487;
    *(uint8_t*)0x7fff001ff00d = t488;
    *(uint8_t*)0x7fff001ff00c = t489;
    *(uint8_t*)0x7fff001ff00b = t490;
    *(uint8_t*)0x7fff001ff00a = t491;
    *(uint8_t*)0x7fff001ff009 = t492;
    *(uint64_t*)0x7fff001ff008 = v6185;

    // 0x14252229b: cmp r11, rax
    *(bytes<0>*)<sym> = t493;

    // 0x1425222ae: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6936;

    // 0x1425222de: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t494;
    *(uint8_t*)0x7fff001fedbe = t495;
    *(uint8_t*)0x7fff001fedbd = t496;
    *(uint8_t*)0x7fff001fedbc = t497;
    *(uint8_t*)0x7fff001fedbb = t498;
    *(uint8_t*)0x7fff001fedba = t499;
    *(uint8_t*)0x7fff001fedb9 = t500;
    *(uint64_t*)0x7fff001fedb8 = v7003;

    // 0x14252237a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7190;

    // 0x142522391: cmp r8, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x1425223d2: cmp r11, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x142522411: cmp r11, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x14252241c: and ecx, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x14252244c: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7437;

    // 0x14252245a: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t505;
    *(uint8_t*)0x7fff001fedce = t506;
    *(uint8_t*)0x7fff001fedcd = t507;
    *(uint8_t*)0x7fff001fedcc = t508;
    *(uint8_t*)0x7fff001fedcb = t509;
    *(uint8_t*)0x7fff001fedca = t510;
    *(uint8_t*)0x7fff001fedc9 = t511;
    *(uint64_t*)0x7fff001fedc8 = v7468;

    // 0x142522576: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7808;

    // 0x1425225c3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7899;

    // 0x1425225d2: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0xaa;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x53;
    *(uint8_t*)0x7fff001feda4 = 0x3f;
    *(uint8_t*)0x7fff001feda3 = 0x41;
    *(uint8_t*)0x7fff001feda2 = 0x86;
    *(uint8_t*)0x7fff001feda1 = 0x96;
    *(uint64_t*)0x7fff001feda0 = v7928;

    // 0x142522613: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xe2;
    *(uint8_t*)0x7fff001fee06 = 0x4e;
    *(uint8_t*)0x7fff001fee05 = 0x3f;
    *(uint8_t*)0x7fff001fee04 = 0x40;
    *(uint8_t*)0x7fff001fee03 = 0xc3;
    *(uint8_t*)0x7fff001fee02 = 0x7b;
    *(uint8_t*)0x7fff001fee01 = 0xea;
    *(uint64_t*)0x7fff001fee00 = v8020;

    // 0x142522644: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8064;

    // 0x14252279c: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8368;

    // 0x14252284c: and r10d, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x142522857: and ecx, r11d
    *(bytes<0>*)<sym> = t513;

    // 0x14252285a: add ecx, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x14252285c: add r11d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x14252285f: and r11d, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x142522862: neg ecx
    *(bytes<0>*)<sym> = t517;

    // 0x142522864: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t518;

    // 0x142522867: add edi, 0x1764b95a
    *(bytes<0>*)<sym> = t519;

    // 0x14252286d: and edi, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x142522873: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t521;

    // 0x142522877: shr eax, 0x1e
    *(bytes<0>*)<sym> = t522;

    // 0x14252287a: and eax, 0xfffffffe
    *(bytes<0>*)<sym> = t523;

    // 0x142522883: cmp edi, r11d
    *(bytes<0>*)<sym> = t524;

    // 0x14252288a: cmp r11d, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x142522890: adc r10d, 1
    *(bytes<0>*)<sym> = t526;

    // 0x142522897: sub eax, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x142522899: sub eax, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x1425228a6: or ecx, r13d
    *(bytes<0>*)<sym> = t529;

    // 0x1425228b0: cmp eax, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x1425228ba: cmp r10d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x1425228c8: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe2;
    *(uint8_t*)0x7fff001fee46 = 0x4e;
    *(uint8_t*)0x7fff001fee45 = 0x3f;
    *(uint8_t*)0x7fff001fee44 = 0x40;
    *(uint8_t*)0x7fff001fee43 = 0xc3;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v8958;

    // 0x1425228cb: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8315;

    // 0x1425228cf: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8422;

    // 0x1425228d3: mov qword ptr [rax + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v8571;

    // 0x1425228d7: mov qword ptr [rax + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8658;

    // 0x1425228e2: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v8725;

    // 0x1425228fc: movzx ecx, r11b
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x142522945: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9143;

    // 0x142522a19: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x43;
    *(uint8_t*)0x7fff001fefb2 = 0x49;
    *(uint8_t*)0x7fff001fefb1 = 0x50;
    *(uint64_t*)0x7fff001fefb0 = v9359;

    // 0x142522af6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x76;
    *(uint8_t*)0x7fff001fefde = 0xcc;
    *(uint8_t*)0x7fff001fefdd = 0xc;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0x77;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0x38;
    *(uint64_t*)0x7fff001fefd8 = v9616;

    // 0x142522b04: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xe0;
    *(uint8_t*)0x7fff001fefe5 = 0xd6;
    *(uint8_t*)0x7fff001fefe4 = 0x39;
    *(uint8_t*)0x7fff001fefe3 = 0x81;
    *(uint8_t*)0x7fff001fefe2 = 0xe0;
    *(uint8_t*)0x7fff001fefe1 = 0xd0;
    *(uint64_t*)0x7fff001fefe0 = v9637;

    // 0x1403c55e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1403c55ee;

    // 0x1403c55f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1403c55fa;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;
```

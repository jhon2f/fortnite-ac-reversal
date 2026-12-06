# Devirtualized pseudocode — chain driver_140477426

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477426` |
| seed | `0x4c994ce261f9b34e` |
| insns_emulated | `4000` |
| expected_insns | `1571` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fdf6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1434 |
| raw mem_writes | 6569 |
| stmts after lifting | 3349 |
| constant-only writes before fold | 1761 |
| constant-only writes after fold  | 1761 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 922 |
| CSE duplicate RHS avoided | 107 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fdf6e
```

## CSE common sub-expressions

```
    t1 = (v2869 + v3005)
    t2 = (v3007 - v2798)
    t3 = (v3898 - v2877)
    t4 = (v3891 + v3900)
    t5 = (v3916 + v3908)
    t6 = (v3934 + v3900)
    t7 = (v3949 + v3941)
    t8 = (v3967 + v3900)
    t9 = (v3982 + v3974)
   t10 = (v4000 + v3900)
   t11 = (v4015 + v4007)
   t12 = (v4033 + v3900)
   t13 = (v4048 + v4040)
   t14 = (v4066 + v3900)
   t15 = (v4081 + v4073)
   t16 = (v4099 + v3900)
   t17 = (v4114 + v4106)
   t18 = (v4132 + v3900)
   t19 = (v4147 + v4139)
   t20 = (v4165 + v3900)
   t21 = (v4180 + v4172)
   t22 = (v4450 + v3005)
   t23 = (v2877 - v4457)
   t24 = (v4486 + v4478)
   t25 = (v4518 - v4457)
   t26 = (v4520 + v4511)
   t27 = (v4528 - v4505)
   t28 = (v4544 + v4536)
   t29 = (v4505 + v4457)
   t30 = (v4578 ^ v4574)
   t31 = (v4580 * v4574)
   t32 = (v4591 >> 0x3c)
   t33 = (v4617 >> 0x20)
   t34 = zext<?>(v4628)
   t35 = (v4621 >> (zext<64>(extract<7:0>(v4593)) & 0x3f))
   t36 = (v4631 ^ v4587)
   t37 = (v4647 ^ v4645)
   t38 = (v4651 * v4645)
   t39 = (v4662 >> 0x3c)
   t40 = (v4671 >> 0x20)
   t41 = zext<?>(v4682)
   t42 = (v4675 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t43 = (v4638 * v4574)
   t44 = (v4698 ^ v4696)
   t45 = (v4702 * v4696)
   t46 = (v4713 >> 0x3c)
   t47 = (v4722 >> 0x20)
   t48 = zext<?>(v4733)
   t49 = (v4726 >> (zext<64>(extract<7:0>(v4715)) & 0x3f))
   t50 = (v4685 ^ v4658)
   t51 = (v4743 * v4645)
   t52 = (v4736 ^ v4709)
   t53 = (v4754 * v4696)
   t54 = (v4750 ^ v4692)
   t55 = (v4783 + v4765)
   t56 = (v4761 ^ v4692)
   t57 = (v4800 ^ v4793)
   t58 = concat(0x0, ((v4814 == 0) ? 0x1 : 0x0))
   t59 = (v4831 ^ v4829)
   t60 = (v4833 * v4829)
   t61 = (v4844 >> 0x3c)
   t62 = (v4853 >> 0x20)
   t63 = zext<?>(v4864)
   t64 = (v4857 >> (zext<64>(extract<7:0>(v4846)) & 0x3f))
   t65 = (v4867 ^ v4840)
   t66 = (v4874 * v4829)
   t67 = (v4881 ^ v4692)
   t68 = (v4892 ^ v4885)
   t69 = concat(0x0, ((v4906 == 0) ? 0x1 : 0x0))
   t70 = (v4901 | v4809)
   t71 = concat(0x0, ((v4933 == 1) ? 0x1 : 0x0))
   t72 = (v4939 ^ v4937)
   t73 = (v4941 * v4937)
   t74 = (v4952 >> 0x3c)
   t75 = (v4961 >> 0x20)
   t76 = zext<?>(v4972)
   t77 = (v4965 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
   t78 = (v4975 ^ v4948)
   t79 = (v4982 * v4937)
   t80 = (v4989 ^ v4692)
   t81 = concat(0x0, ((v5015 == 0) ? 0x1 : 0x0))
   t82 = concat(0x0, ((v5015 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5038)
   t84 = (v4785 * v5046)
   t85 = (v5113 - v5078)
   t86 = (v5070 * v4465)
   t87 = (v5153 & v5127)
   t88 = (v5149 >> 0x29)
   t89 = zext<?>(v5184)
   t90 = (v5185 << 0x29)
   t91 = (v5193 | v5155)
   t92 = (v5209 ^ v5207)
   t93 = (v5213 * v5207)
   t94 = (v5224 >> 0x3c)
   t95 = (v5250 >> 0x3c)
   t96 = zext<?>(v5261)
   t97 = (v5254 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t98 = (v5264 ^ v5220)
   t99 = (v5271 * v5207)
  t100 = (v5284 ^ v5282)
  t101 = (v5286 * v5282)
  t102 = (v5297 >> 0x3c)
  t103 = (v5306 >> 0x3c)
  t104 = zext<?>(v5317)
  t105 = (v5310 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
  t106 = (v5320 ^ v5293)
  t107 = (v5327 * v5282)
  t108 = (v5334 ^ v5278)
  t109 = (v5364 - v5338)
  t110 = (v5378 ^ v5374)
  t111 = (v5380 * v5374)
  t112 = (v5391 >> 0x3c)
  t113 = (v5400 >> 0x3c)
  t114 = zext<?>(v5411)
  t115 = (v5404 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t116 = (v5421 + v5366)
  t117 = (v5414 ^ v5387)
  t118 = (v5431 * v5374)
  t119 = (v5444 ^ v5442)
  t120 = (v5448 * v5442)
  t121 = (v5459 >> 0x3c)
  t122 = (v5468 >> 0x3c)
  t123 = zext<?>(v5479)
  t124 = (v5472 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t125 = (v5482 ^ v5455)
  t126 = (v5489 * v5442)
  t127 = (v5496 ^ v5438)
  t128 = concat(extract<63:8>(v5376), ((v5515 == 1) ? 0x1 : 0x0))
  t129 = (v5525 ^ v5523)
  t130 = (v5529 * v5523)
  t131 = (v5540 >> 0x3c)
  t132 = (v5549 >> 0x3c)
  t133 = zext<?>(v5560)
  t134 = (v5553 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
  t135 = (v5563 ^ v5536)
  t136 = (v5570 * v5523)
  t137 = (v5577 ^ v5438)
  t138 = concat(extract<63:8>(v5446), ((v5596 == 1) ? 0x1 : 0x0))
  t139 = (v5606 ^ v5604)
  t140 = (v5608 * v5604)
  t141 = (v5619 >> 0x3c)
  t142 = (v5628 >> 0x3c)
  t143 = zext<?>(v5639)
  t144 = (v5632 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t145 = (v5642 ^ v5615)
  t146 = (v5649 * v5604)
  t147 = (v5656 ^ v5438)
  t148 = zext<?>(v5667)
  t149 = concat(extract<63:8>(v5668), (((v5596 == 1) ? 0x1 : 0x0) & ((v5515 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((v5692 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5696)
  t152 = (v5708 ^ v5706)
  t153 = (v5710 * v5706)
  t154 = (v5721 >> 0x3c)
  t155 = (v5730 >> 0x3c)
  t156 = zext<?>(v5741)
  t157 = (v5734 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t158 = (v5744 ^ v5717)
  t159 = (v5751 * v5706)
  t160 = zext<?>(v5763)
  t161 = zext<?>(v5773)
  t162 = (v5758 ^ v5278)
  t163 = concat(0x0, ((v5812 == 1) ? 0x1 : 0x0))
  t164 = (v5825 ^ v5823)
  t165 = (v5838 * v5823)
  t166 = (v5849 >> 0x3c)
  t167 = (v5858 >> 0x3c)
  t168 = zext<?>(v5873)
  t169 = (v5866 >> (zext<64>(extract<7:0>(v5851)) & 0x3f))
  t170 = (v5876 ^ v5845)
  t171 = (v5883 * v5823)
  t172 = (v5890 ^ v5278)
  t173 = concat(0x0, ((v5916 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v5920)
  t175 = (v5932 ^ v5930)
  t176 = (v5934 * v5930)
  t177 = (v5945 >> 0x3c)
  t178 = (v5954 >> 0x3c)
  t179 = zext<?>(v5965)
  t180 = (v5958 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
  t181 = (v5968 ^ v5941)
  t182 = (v5975 * v5930)
  t183 = (v5982 ^ v5278)
  t184 = concat(extract<63:8>(v5993), (((v5916 == 1) ? 0x1 : 0x0) & ((v5812 == 1) ? 0x1 : 0x0)))
  t185 = concat(0x0, ((v6010 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6024)
  t187 = zext<?>(v6034)
  t188 = zext<?>(v6042)
  t189 = (v6086 ^ v6082)
  t190 = (v6088 * v6082)
  t191 = (v6099 >> 0x3c)
  t192 = (v6127 >> 0xc)
  t193 = zext<?>(v6138)
  t194 = (v6131 >> (zext<64>(extract<7:0>(v6101)) & 0x3f))
  t195 = (v6141 ^ v6095)
  t196 = (v6148 * v6082)
  t197 = (v6161 ^ v6159)
  t198 = (v6165 * v6159)
  t199 = (v6176 >> 0x3c)
  t200 = (v6185 >> 0xc)
  t201 = zext<?>(v6196)
  t202 = (v6189 >> (zext<64>(extract<7:0>(v6178)) & 0x3f))
  t203 = (v6199 ^ v6172)
  t204 = (v6206 * v6159)
  t205 = (v6228 - v6074)
  t206 = (v6155 ^ v6213)
  t207 = concat(0x0, ((v6279 == 1) ? 0x1 : 0x0))
  t208 = (v6292 ^ v6290)
  t209 = (v6294 * v6290)
  t210 = (v6305 >> 0x3c)
  t211 = (v6314 >> 0xc)
  t212 = zext<?>(v6325)
  t213 = (v6318 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
  t214 = (v6328 ^ v6301)
  t215 = (v6335 * v6290)
  t216 = zext<?>(v6346)
  t217 = (v6342 ^ v6213)
  t218 = concat(0x0, ((v6378 == 1) ? 0x1 : 0x0))
  t219 = (v6391 ^ v6389)
  t220 = (v6393 * v6389)
  t221 = (v6404 >> 0x3c)
  t222 = (v6413 >> 0xc)
  t223 = zext<?>(v6424)
  t224 = (v6417 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
  t225 = (v6427 ^ v6400)
  t226 = (v6434 * v6389)
  t227 = (v6441 ^ v6213)
  t228 = concat(0x0, ((v6460 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6473)
  t230 = zext<?>(v6476)
  t231 = (v6486 ^ v6484)
  t232 = (v6488 * v6484)
  t233 = (v6499 >> 0x3c)
  t234 = (v6508 >> 0xc)
  t235 = zext<?>(v6519)
  t236 = (v6512 >> (zext<64>(extract<7:0>(v6501)) & 0x3f))
  t237 = (v6522 ^ v6495)
  t238 = (v6547 * v6484)
  t239 = (v6554 ^ v6213)
  t240 = (v6576 - v6074)
  t241 = (v6620 + v6612)
  t242 = (v6634 ^ v6630)
  t243 = (v6636 * v6630)
  t244 = (v6647 >> 0x3c)
  t245 = (v6675 >> 0x36)
  t246 = zext<?>(v6686)
  t247 = (v6679 >> (zext<64>(extract<7:0>(v6649)) & 0x3f))
  t248 = (v6689 ^ v6643)
  t249 = (v6696 * v6630)
  t250 = (v6709 ^ v6707)
  t251 = (v6711 * v6707)
  t252 = (v6722 >> 0x3c)
  t253 = (v6731 >> 0x36)
  t254 = zext<?>(v6742)
  t255 = (v6735 >> (zext<64>(extract<7:0>(v6724)) & 0x3f))
  t256 = (v6745 ^ v6718)
  t257 = (v6752 * v6707)
  t258 = (v6790 - v6782)
  t259 = (v6759 ^ v6703)
  t260 = concat(0x0, ((v6839 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v6843)
  t262 = (v6855 ^ v6853)
  t263 = (v6857 * v6853)
  t264 = (v6868 >> 0x3c)
  t265 = (v6877 >> 0x36)
  t266 = zext<?>(v6888)
  t267 = (v6881 >> (zext<64>(extract<7:0>(v6870)) & 0x3f))
  t268 = (v6891 ^ v6864)
  t269 = (v6898 * v6853)
  t270 = (v6905 ^ v6703)
  t271 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v6944)
  t273 = (v6949 ^ v6947)
  t274 = (v6951 * v6947)
  t275 = (v6962 >> 0x3c)
  t276 = (v6971 >> 0x36)
  t277 = zext<?>(v6982)
  t278 = (v6975 >> (zext<64>(extract<7:0>(v6964)) & 0x3f))
  t279 = (v6985 ^ v6958)
  t280 = (v6992 * v6947)
  t281 = (v6999 ^ v6703)
  t282 = concat(0x0, ((v7018 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v7042)
  t284 = (v6632 ^ v7059)
  t285 = (v7061 * v7059)
  t286 = (v7072 >> 0x3c)
  t287 = (v7081 >> 0x36)
  t288 = zext<?>(v7092)
  t289 = (v7085 >> (zext<64>(extract<7:0>(v7074)) & 0x3f))
  t290 = (v7095 ^ v7068)
  t291 = (v7102 * v7059)
  t292 = (v7109 ^ v6703)
  t293 = (v7131 - v6074)
  t294 = (v7165 + v7157)
  t295 = (v6782 + v3447)
  t296 = (v7191 + v7183)
  t297 = (v7235 - v7237)
  t298 = (v7239 + v7228)
  t299 = (v7255 - v7237)
  t300 = (v7274 * v7257)
  t301 = (v7247 - v7281)
  t302 = (v7293 + v7285)
  t303 = (v7257 - v7281)
  t304 = (v7281 + v7237)
  t305 = zext<?>(v7406)
  t306 = concat(extract<63:8>(v7407), 0x0)
  t307 = concat(extract<63:8>(v7418), 0x0)
  t308 = (v7528 - v7526)
  t309 = (v7583 + v7526)
  t310 = -(v7713)
  t311 = -(v7818)
  t312 = (v8112 - v8110)
  t313 = (v8122 + v8114)
  t314 = (v8138 + v8132)
  t315 = (v8188 * v8169)
  t316 = (v8194 * v8196)
  t317 = (v8167 + v8190)
  t318 = (v8198 - v8202)
  t319 = (v8218 + v8210)
  t320 = (v8232 ^ v8228)
  t321 = (v8234 * v8228)
  t322 = (v8245 >> 0x3c)
  t323 = concat(extract<63:8>(v8210), 0x7c)
  t324 = zext<?>(v8258)
  t325 = (v8254 >> 0x3c)
  t326 = zext<?>(v8268)
  t327 = (v8261 >> (zext<64>(extract<7:0>(v8247)) & 0x3f))
  t328 = (v8271 ^ v8241)
  t329 = (v8278 * v8228)
  t330 = (v8291 ^ v8289)
  t331 = (v8293 * v8289)
  t332 = (v8304 >> 0x3c)
  t333 = zext<?>(v8317)
  t334 = (v8313 >> 0x3c)
  t335 = zext<?>(v8327)
  t336 = (v8320 >> (zext<64>(extract<7:0>(v8306)) & 0x3f))
  t337 = (v8330 ^ v8315)
  t338 = (v8337 * v8289)
  t339 = (v8344 ^ v8285)
  t340 = (v8355 ^ v8348)
  t341 = (v8364 + v8357)
  t342 = (v8374 & v8376)
  t343 = (v8366 + v8196)
  t344 = (v8385 & v8376)
  t345 = (v8196 >> 0x29)
  t346 = (v8366 >> 0x29)
  t347 = zext<?>(v8422)
  t348 = (v8423 << 0x29)
  t349 = (v8431 | v8387)
  t350 = (v8445 * v8438)
  t351 = (v8467 - v8459)
  t352 = (v8447 - v8451)
  t353 = -(v8541)
  t354 = -(v8720)
  t355 = -(v8766)
  t356 = (v8819 | v4908)
  t357 = (v8826 | v5021)
  t358 = zext<?>(v8840)
  t359 = concat(extract<63:8>(v8841), 0x0)
  t360 = zext<?>(v8850)
  t361 = concat(extract<63:8>(v8853), 0x0)
  t362 = zext<?>(v8864)
  t363 = zext<?>(v8881)
  t364 = concat(0x0, ((v5515 == 1) ? 0x1 : 0x0))
  t365 = concat(0x0, (((v5515 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)))
  t366 = concat(0x0, ((((v5515 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)) & ((v5596 == 1) ? 0x1 : 0x0)))
  t367 = zext<?>(v8900)
  t368 = zext<?>(v8903)
  t369 = zext<?>(v8906)
  t370 = concat(extract<63:8>(v8904), (((v5812 == 1) ? 0x1 : 0x0) & ((v6010 == 1) ? 0x1 : 0x0)))
  t371 = concat(extract<63:8>(v8904), ((((v5812 == 1) ? 0x1 : 0x0) & ((v6010 == 1) ? 0x1 : 0x0)) & v5927))
  t372 = concat(extract<63:8>(v8904), (((((v5812 == 1) ? 0x1 : 0x0) & ((v6010 == 1) ? 0x1 : 0x0)) & v5927) | ((((v5515 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)) & ((v5596 == 1) ? 0x1 : 0x0))))
  t373 = zext<?>(v8931)
  t374 = (v8957 * v8950)
  t375 = (v8965 * v8963)
  t376 = extract<127:64>((zext<?>(v8965) * 0xee8ae4861305d3c8))
  t377 = (v8968 + v8959)
  t378 = (v8967 + v8980)
  t379 = ((v8990 + v8972) + zext<?>(v8984))
  t380 = (v9089 - v9083)
  t381 = (v9068 - v9083)
  t382 = (v9164 * v8950)
  t383 = (v9172 * v9170)
  t384 = extract<127:64>((zext<?>(v9172) * 0x3bea555addaf084e))
  t385 = (v9175 + v9166)
  t386 = (v9174 + v9187)
  t387 = ((v9197 + v9179) + zext<?>(v9191))
  t388 = (v9338 + v4765)
  t389 = concat(extract<63:8>(v9354), (v5762 & ((v5692 == 1) ? 0x1 : 0x0)))
  t390 = concat(extract<63:8>(v9363), (v6023 & ((v6010 == 1) ? 0x1 : 0x0)))
  t391 = concat(extract<63:8>(v9363), ((v6023 & ((v6010 == 1) ? 0x1 : 0x0)) | (v5762 & ((v5692 == 1) ? 0x1 : 0x0))))
  t392 = zext<?>(v9379)
  t393 = zext<?>(v9407)
  t394 = zext<?>(v9420)
  t395 = zext<?>(v9431)
  t396 = zext<?>(v9441)
  t397 = zext<?>(v9474)
  t398 = concat(extract<63:8>(v9472), (((v6378 == 1) ? 0x1 : 0x0) & ((v6460 == 1) ? 0x1 : 0x0)))
  t399 = concat(extract<63:8>(v9472), 0x0)
  t400 = zext<?>(v9504)
  t401 = zext<?>(v9534)
  t402 = zext<?>(v9546)
  t403 = zext<?>(v9549)
  t404 = zext<?>(v9564)
  t405 = zext<?>(v9588)
  t406 = (v9616 + v6558)
  t407 = (v9634 + v5346)
  t408 = (v9650 >> 0x20)
  t409 = zext<?>(v9659)
  t410 = (v9624 >> 0x30)
  t411 = zext<?>(v9682)
  t412 = zext<?>(v9704)
  t413 = (v9725 + v7113)
  t414 = (v9673 >> 0x10)
  t415 = zext<?>(v9748)
  t416 = zext<?>(v9761)
  t417 = zext<?>(v9798)
  t418 = zext<?>(v9820)
  t419 = zext<?>(v9823)
  t420 = (v9642 >> 0x30)
  t421 = zext<?>(v9858)
  t422 = zext<?>(v9871)
  t423 = zext<?>(v9874)
  t424 = zext<?>(v9882)
  t425 = zext<?>(v9914)
  t426 = zext<?>(v9942)
  t427 = zext<?>(v9945)
  t428 = zext<?>(v9962)
  t429 = zext<?>(v9985)
  t430 = zext<?>(v10008)
  t431 = zext<?>(v10031)
  t432 = (v9940 >> 0x20)
  t433 = zext<?>(v10091)
  t434 = zext<?>(v10104)
  t435 = zext<?>(v10113)
  t436 = zext<?>(v10116)
  t437 = zext<?>(v10124)
  t438 = zext<?>(v10127)
  t439 = zext<?>(v10135)
  t440 = zext<?>(v10152)
  t441 = zext<?>(v10175)
  t442 = zext<?>(v10234)
  t443 = zext<?>(v10475)
  t444 = zext<?>(v10532)
  t445 = (v9733 >> 0x20)
  t446 = zext<?>(v10562)
  t447 = (v10590 * v10592)
  t448 = (v10598 * v10592)
  t449 = (v10604 + v10600)
  t450 = (v10626 + v10618)
  t451 = (v10648 + v10640)
  t452 = (v10670 + v10662)
  t453 = (v10692 + v10684)
  t454 = (v10594 + v3327)
  t455 = (v10746 + v7205)
  t456 = (v10762 + v10754)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2403)
  t521 = extract<55:48>(v2403)
  t522 = extract<47:40>(v2403)
  t523 = extract<39:32>(v2403)
  t524 = extract<31:24>(v2403)
  t525 = extract<23:16>(v2403)
  t526 = extract<15:8>(v2403)
  t527 = extract<63:56>(v2059)
  t528 = extract<55:48>(v2059)
  t529 = extract<47:40>(v2059)
  t530 = extract<39:32>(v2059)
  t531 = extract<31:24>(v2059)
  t532 = extract<23:16>(v2059)
  t533 = extract<15:8>(v2059)
  t534 = extract<63:56>(v2049)
  t535 = extract<55:48>(v2049)
  t536 = extract<47:40>(v2049)
  t537 = extract<39:32>(v2049)
  t538 = extract<31:24>(v2049)
  t539 = extract<23:16>(v2049)
  t540 = extract<15:8>(v2049)
  t541 = extract<63:56>(v3460)
  t542 = extract<55:48>(v3460)
  t543 = extract<47:40>(v3460)
  t544 = extract<39:32>(v3460)
  t545 = extract<31:24>(v3460)
  t546 = extract<23:16>(v3460)
  t547 = extract<15:8>(v3460)
  t548 = extract<63:56>(v3499)
  t549 = extract<55:48>(v3499)
  t550 = extract<47:40>(v3499)
  t551 = extract<39:32>(v3499)
  t552 = extract<31:24>(v3499)
  t553 = extract<23:16>(v3499)
  t554 = extract<15:8>(v3499)
  t555 = extract<63:56>(v3551)
  t556 = extract<55:48>(v3551)
  t557 = extract<47:40>(v3551)
  t558 = extract<39:32>(v3551)
  t559 = extract<31:24>(v3551)
  t560 = extract<23:16>(v3551)
  t561 = extract<15:8>(v3551)
  t562 = extract<63:56>(v3590)
  t563 = extract<55:48>(v3590)
  t564 = extract<47:40>(v3590)
  t565 = extract<39:32>(v3590)
  t566 = extract<31:24>(v3590)
  t567 = extract<23:16>(v3590)
  t568 = extract<15:8>(v3590)
  t569 = extract<63:56>(v3681)
  t570 = extract<55:48>(v3681)
  t571 = extract<47:40>(v3681)
  t572 = extract<39:32>(v3681)
  t573 = extract<31:24>(v3681)
  t574 = extract<23:16>(v3681)
  t575 = extract<15:8>(v3681)
  t576 = extract<63:56>(v3694)
  t577 = extract<55:48>(v3694)
  t578 = extract<47:40>(v3694)
  t579 = extract<39:32>(v3694)
  t580 = extract<31:24>(v3694)
  t581 = extract<23:16>(v3694)
  t582 = extract<15:8>(v3694)
  t583 = extract<63:56>(v3759)
  t584 = extract<55:48>(v3759)
  t585 = extract<47:40>(v3759)
  t586 = extract<39:32>(v3759)
  t587 = extract<31:24>(v3759)
  t588 = extract<23:16>(v3759)
  t589 = extract<15:8>(v3759)
  t590 = extract<63:56>(v3772)
  t591 = extract<55:48>(v3772)
  t592 = extract<47:40>(v3772)
  t593 = extract<39:32>(v3772)
  t594 = extract<31:24>(v3772)
  t595 = extract<23:16>(v3772)
  t596 = extract<15:8>(v3772)
  t597 = extract<63:56>(v3811)
  t598 = extract<55:48>(v3811)
  t599 = extract<47:40>(v3811)
  t600 = extract<39:32>(v3811)
  t601 = extract<31:24>(v3811)
  t602 = extract<23:16>(v3811)
  t603 = extract<15:8>(v3811)
  t604 = extract<63:56>(v3005)
  t605 = extract<55:48>(v3005)
  t606 = extract<47:40>(v3005)
  t607 = extract<39:32>(v3005)
  t608 = extract<31:24>(v3005)
  t609 = extract<23:16>(v3005)
  t610 = extract<15:8>(v3005)
  t611 = extract<31:0>(v4593)
  t612 = extract<31:0>(v4664)
  t613 = extract<31:0>(v4715)
  t614 = extract<63:56>(v4765)
  t615 = extract<55:48>(v4765)
  t616 = extract<47:40>(v4765)
  t617 = extract<39:32>(v4765)
  t618 = extract<31:24>(v4765)
  t619 = extract<23:16>(v4765)
  t620 = extract<15:8>(v4765)
  t621 = extract<31:0>(v4846)
  t622 = extract<31:0>(v4954)
  t623 = (v4993 - v5000)
  t624 = (extract<31:0>(v5036) & extract<31:0>(v4935))
  t625 = extract<63:56>(v5039)
  t626 = extract<55:48>(v5039)
  t627 = extract<47:40>(v5039)
  t628 = extract<39:32>(v5039)
  t629 = extract<31:24>(v5038)
  t630 = extract<23:16>(v5038)
  t631 = extract<15:8>(v5038)
  t632 = (extract<31:0>(v5169) + zext<?>(v5178))
  t633 = extract<31:0>(v5226)
  t634 = extract<31:0>(v5299)
  t635 = extract<63:56>(v5346)
  t636 = extract<55:48>(v5346)
  t637 = extract<47:40>(v5346)
  t638 = extract<39:32>(v5346)
  t639 = extract<31:24>(v5346)
  t640 = extract<23:16>(v5346)
  t641 = extract<15:8>(v5346)
  t642 = extract<31:0>(v5393)
  t643 = extract<31:0>(v5461)
  t644 = (v5500 - v5507)
  t645 = ((v5515 == 1) ? 0x1 : 0x0)
  t646 = extract<31:0>(v5542)
  t647 = (v5581 - v5588)
  t648 = ((v5596 == 1) ? 0x1 : 0x0)
  t649 = extract<31:0>(v5621)
  t650 = extract<31:0>(v5598)
  t651 = (v5660 - v5677)
  t652 = extract<31:0>(v5694)
  t653 = ((v5692 == 1) ? 0x1 : 0x0)
  t654 = extract<31:0>(v5723)
  t655 = (((v5596 == 1) ? 0x1 : 0x0) & ((v5515 == 1) ? 0x1 : 0x0))
  t656 = zext<?>(v5762)
  t657 = extract<31:24>(v5763)
  t658 = extract<23:16>(v5763)
  t659 = extract<15:8>(v5763)
  t660 = (v5763 & v5696)
  t661 = extract<31:24>(v5773)
  t662 = extract<23:16>(v5773)
  t663 = extract<15:8>(v5773)
  t664 = extract<7:0>(v5773)
  t665 = (v5790 - v5797)
  t666 = ((v5812 == 1) ? 0x1 : 0x0)
  t667 = extract<31:0>(v5814)
  t668 = extract<63:56>(v5211)
  t669 = extract<55:48>(v5211)
  t670 = extract<47:40>(v5211)
  t671 = extract<39:32>(v5211)
  t672 = extract<31:24>(v5211)
  t673 = extract<23:16>(v5211)
  t674 = extract<15:8>(v5211)
  t675 = extract<31:0>(v5851)
  t676 = (v5894 - v5901)
  t677 = extract<31:0>(v5918)
  t678 = ((v5916 == 1) ? 0x1 : 0x0)
  t679 = extract<31:0>(v5947)
  t680 = (v5986 - v6002)
  t681 = ((v6010 == 1) ? 0x1 : 0x0)
  t682 = extract<31:0>(v6014)
  t683 = (((v5916 == 1) ? 0x1 : 0x0) & ((v5812 == 1) ? 0x1 : 0x0))
  t684 = zext<?>(v6023)
  t685 = extract<31:24>(v6024)
  t686 = extract<23:16>(v6024)
  t687 = extract<15:8>(v6024)
  t688 = (v6024 & extract<31:0>(v6014))
  t689 = (v6034 | v5773)
  t690 = extract<31:0>(v6101)
  t691 = extract<31:0>(v6178)
  t692 = (v6257 - v6264)
  t693 = ((v6279 == 1) ? 0x1 : 0x0)
  t694 = extract<31:0>(v6281)
  t695 = extract<31:0>(v6307)
  t696 = (v6356 - v6363)
  t697 = ((v6378 == 1) ? 0x1 : 0x0)
  t698 = extract<31:0>(v6380)
  t699 = extract<31:0>(v6406)
  t700 = (v6445 - v6452)
  t701 = ((v6460 == 1) ? 0x1 : 0x0)
  t702 = extract<31:0>(v6464)
  t703 = (v6473 & extract<31:0>(v6464))
  t704 = extract<31:0>(v6501)
  t705 = extract<63:56>(v6558)
  t706 = extract<55:48>(v6558)
  t707 = extract<47:40>(v6558)
  t708 = extract<39:32>(v6558)
  t709 = extract<31:24>(v6558)
  t710 = extract<23:16>(v6558)
  t711 = extract<15:8>(v6558)
  t712 = extract<63:56>(v6074)
  t713 = extract<55:48>(v6074)
  t714 = extract<47:40>(v6074)
  t715 = extract<39:32>(v6074)
  t716 = extract<31:24>(v6074)
  t717 = extract<23:16>(v6074)
  t718 = extract<15:8>(v6074)
  t719 = extract<31:0>(v6649)
  t720 = extract<31:0>(v6724)
  t721 = (v6817 - v6824)
  t722 = extract<31:0>(v6841)
  t723 = ((v6839 == 1) ? 0x1 : 0x0)
  t724 = extract<31:0>(v6870)
  t725 = (v6918 - v6925)
  t726 = extract<31:0>(v6942)
  t727 = extract<31:0>(v6964)
  t728 = (v7003 - v7010)
  t729 = extract<31:0>(v7022)
  t730 = ((v6940 == 1) ? 0x1 : 0x0)
  t731 = (v6944 & extract<31:0>(v7022))
  t732 = extract<31:0>(v7074)
  t733 = extract<63:56>(v7113)
  t734 = extract<55:48>(v7113)
  t735 = extract<47:40>(v7113)
  t736 = extract<39:32>(v7113)
  t737 = extract<31:24>(v7113)
  t738 = extract<23:16>(v7113)
  t739 = extract<15:8>(v7113)
  t740 = extract<63:56>(v7205)
  t741 = extract<55:48>(v7205)
  t742 = extract<47:40>(v7205)
  t743 = extract<39:32>(v7205)
  t744 = extract<31:24>(v7205)
  t745 = extract<23:16>(v7205)
  t746 = extract<15:8>(v7205)
  t747 = extract<63:56>(v7372)
  t748 = extract<55:48>(v7372)
  t749 = extract<47:40>(v7372)
  t750 = extract<39:32>(v7372)
  t751 = extract<31:24>(v7372)
  t752 = extract<23:16>(v7372)
  t753 = extract<15:8>(v7372)
  t754 = extract<63:56>(v7595)
  t755 = extract<55:48>(v7595)
  t756 = extract<47:40>(v7595)
  t757 = extract<39:32>(v7595)
  t758 = extract<31:24>(v7595)
  t759 = extract<23:16>(v7595)
  t760 = extract<15:8>(v7595)
  t761 = extract<63:56>(v7727)
  t762 = extract<55:48>(v7727)
  t763 = extract<47:40>(v7727)
  t764 = extract<39:32>(v7727)
  t765 = extract<31:24>(v7727)
  t766 = extract<23:16>(v7727)
  t767 = extract<15:8>(v7727)
  t768 = extract<63:56>(v7834)
  t769 = extract<55:48>(v7834)
  t770 = extract<47:40>(v7834)
  t771 = extract<39:32>(v7834)
  t772 = extract<31:24>(v7834)
  t773 = extract<23:16>(v7834)
  t774 = extract<15:8>(v7834)
  t775 = extract<63:56>(v8146)
  t776 = extract<55:48>(v8146)
  t777 = extract<47:40>(v8146)
  t778 = extract<39:32>(v8146)
  t779 = extract<31:24>(v8146)
  t780 = extract<23:16>(v8146)
  t781 = extract<15:8>(v8146)
  t782 = extract<31:0>(v8256)
  t783 = extract<31:0>(v8247)
  t784 = extract<31:0>(v8306)
  t785 = (v8387 - v8378)
  t786 = ((extract<31:0>(v8407) + extract<31:0>(v8400)) + zext<?>(v8416))
  t787 = extract<63:56>(v8522)
  t788 = extract<55:48>(v8522)
  t789 = extract<47:40>(v8522)
  t790 = extract<39:32>(v8522)
  t791 = extract<31:24>(v8522)
  t792 = extract<23:16>(v8522)
  t793 = extract<15:8>(v8522)
  t794 = extract<63:56>(v8557)
  t795 = extract<55:48>(v8557)
  t796 = extract<47:40>(v8557)
  t797 = extract<39:32>(v8557)
  t798 = extract<31:24>(v8557)
  t799 = extract<23:16>(v8557)
  t800 = extract<15:8>(v8557)
  t801 = extract<63:56>(v8747)
  t802 = extract<55:48>(v8747)
  t803 = extract<47:40>(v8747)
  t804 = extract<39:32>(v8747)
  t805 = extract<31:24>(v8747)
  t806 = extract<23:16>(v8747)
  t807 = extract<15:8>(v8747)
  t808 = extract<63:56>(v8782)
  t809 = extract<55:48>(v8782)
  t810 = extract<47:40>(v8782)
  t811 = extract<39:32>(v8782)
  t812 = extract<31:24>(v8782)
  t813 = extract<23:16>(v8782)
  t814 = extract<15:8>(v8782)
  t815 = extract<31:0>(v8893)
  t816 = (((((v5812 == 1) ? 0x1 : 0x0) & ((v6010 == 1) ? 0x1 : 0x0)) & v5927) | ((((v5515 == 1) ? 0x1 : 0x0) & ((v5692 == 1) ? 0x1 : 0x0)) & ((v5596 == 1) ? 0x1 : 0x0)))
  t817 = zext<?>(v8930)
  t818 = extract<63:56>(v9145)
  t819 = extract<55:48>(v9145)
  t820 = extract<47:40>(v9145)
  t821 = extract<39:32>(v9145)
  t822 = extract<31:24>(v9145)
  t823 = extract<23:16>(v9145)
  t824 = extract<15:8>(v9145)
  t825 = extract<31:0>(v9372)
  t826 = extract<63:56>(v9346)
  t827 = extract<55:48>(v9346)
  t828 = extract<47:40>(v9346)
  t829 = extract<39:32>(v9346)
  t830 = extract<31:24>(v9346)
  t831 = extract<23:16>(v9346)
  t832 = extract<15:8>(v9346)
  t833 = (0xb4bc797b - extract<31:0>(v9346))
  t834 = extract<31:0>(v9346)
  t835 = (0x5087 - v9420)
  t836 = ((v6023 & ((v6010 == 1) ? 0x1 : 0x0)) | (v5762 & ((v5692 == 1) ? 0x1 : 0x0)))
  t837 = zext<?>(v9440)
  t838 = (0xffffe7cc - v9420)
  t839 = (v9534 & v9546)
  t840 = extract<31:24>(v9549)
  t841 = extract<23:16>(v9549)
  t842 = extract<15:8>(v9549)
  t843 = (v9546 & v6944)
  t844 = (v8850 & v9474)
  t845 = extract<31:0>((0xffffffffffffd865 + v9624))
  t846 = extract<63:56>(v9660)
  t847 = extract<55:48>(v9660)
  t848 = extract<47:40>(v9660)
  t849 = extract<39:32>(v9660)
  t850 = extract<31:24>((0xffffffffffffd865 + v9624))
  t851 = extract<23:16>((0xffffffffffffd865 + v9624))
  t852 = extract<15:8>((0xffffffffffffd865 + v9624))
  t853 = (extract<31:0>(v9675) - extract<31:0>(v9652))
  t854 = extract<31:0>(v9652)
  t855 = (extract<31:0>(v9741) - extract<31:0>(v9642))
  t856 = extract<31:0>(v9642)
  t857 = extract<63:56>(v9762)
  t858 = extract<55:48>(v9762)
  t859 = extract<47:40>(v9762)
  t860 = extract<39:32>(v9762)
  t861 = extract<31:24>(v9642)
  t862 = extract<23:16>(v9642)
  t863 = extract<15:8>(v9642)
  t864 = (0xd07354e7 - v9704)
  t865 = extract<31:0>(v9733)
  t866 = (v9820 - v9704)
  t867 = (0xd073 - extract<31:0>(v9844))
  t868 = (v9871 >> 0x10)
  t869 = (v9874 - extract<31:0>(v9844))
  t870 = (0xffffc9fd - v9420)
  t871 = extract<15:0>(v9346)
  t872 = extract<31:0>(v9940)
  t873 = (v9942 >> 0x10)
  t874 = (0xb4bc - v9945)
  t875 = (0x72b5 - v9945)
  t876 = (0xffffc5b0 - v9945)
  t877 = (0xffff93e5 - v9945)
  t878 = extract<15:8>(v9945)
  t879 = extract<7:0>(v9945)
  t880 = extract<15:0>(v9945)
  t881 = (0x5c528e8a - extract<31:0>(v10057))
  t882 = extract<31:0>(v10057)
  t883 = (v10113 & extract<31:0>(v6014))
  t884 = (v10124 & v10116)
  t885 = (v10127 | v5773)
  t886 = (0x921c9937 - v10104)
  t887 = (0x87f29f9b - v10104)
  t888 = (0x6fb1e73d - v10104)
  t889 = extract<31:24>(v10057)
  t890 = extract<23:16>(v10057)
  t891 = extract<15:8>(v10057)
  t892 = extract<7:0>(v10057)
  t893 = (0x88bd4048 - v9761)
  t894 = extract<7:0>(v9642)
  t895 = extract<15:8>(v9652)
  t896 = extract<7:0>(v9652)
  t897 = extract<15:0>(v9652)
  t898 = extract<31:0>(v9844)
  t899 = extract<15:8>(v9844)
  t900 = extract<7:0>(v9844)
  t901 = extract<15:0>(v9844)
  t902 = (extract<31:0>(v10555) - 0x6d9c290b)
  t903 = extract<7:0>(v10830)
  t904 = (0x2 * extract<7:0>(v10830))
  t905 = (0x3 * extract<7:0>(v10830))
  t906 = (0x4 * extract<7:0>(v10830))
  t907 = (0x5 * extract<7:0>(v10830))
  t908 = (0x6 * extract<7:0>(v10830))
  t909 = (0x7 * extract<7:0>(v10830))
  t910 = (0x8 * extract<7:0>(v10830))
  t911 = (0x9 * extract<7:0>(v10830))
  t912 = (0xa * extract<7:0>(v10830))
  t913 = (0xb * extract<7:0>(v10830))
  t914 = (0xc * extract<7:0>(v10830))
  t915 = (0xd * extract<7:0>(v10830))
  t916 = (0xe * extract<7:0>(v10830))
  t917 = (0xf * extract<7:0>(v10830))
  t918 = (0x10 * extract<7:0>(v10830))
  t919 = (0x11 * extract<7:0>(v10830))
  t920 = (0x12 * extract<7:0>(v10830))
  t921 = (0x13 * extract<7:0>(v10830))
  t922 = (0x14 * extract<7:0>(v10830))
  t923 = (0x15 * extract<7:0>(v10830))
  t924 = (0x16 * extract<7:0>(v10830))
  t925 = (0x17 * extract<7:0>(v10830))
  t926 = (0x18 * extract<7:0>(v10830))
  t927 = (0x19 * extract<7:0>(v10830))
  t928 = (0x1a * extract<7:0>(v10830))
  t929 = (0x1b * extract<7:0>(v10830))
  t930 = (0x1c * extract<7:0>(v10830))
  t931 = (0x1d * extract<7:0>(v10830))
  t932 = (0x1e * extract<7:0>(v10830))
  t933 = (0x1f * extract<7:0>(v10830))
  t934 = (0x20 * extract<7:0>(v10830))
  t935 = (0x21 * extract<7:0>(v10830))
  t936 = (0x22 * extract<7:0>(v10830))
  t937 = (0x23 * extract<7:0>(v10830))
  t938 = (0x24 * extract<7:0>(v10830))
  t939 = (0x25 * extract<7:0>(v10830))
  t940 = (0x26 * extract<7:0>(v10830))
  t941 = (0x27 * extract<7:0>(v10830))
  t942 = (0x28 * extract<7:0>(v10830))
  t943 = (0x29 * extract<7:0>(v10830))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14130bc2b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141018a5b: mov rbp, rsp
    rbp = v2770;

    // 0x141018a65: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141018a6d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141018aaa: mov rsi, rdx
    rsi = v2852;

    // 0x141018b10: lea r9, [rax + rdx]
    r9 = v2798;

    // 0x141018b3c: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141018b44: add rcx, r14
    rcx = t1;

    // 0x141018b47: sub rcx, rax
    rcx = t2;

    // 0x141018b4a: sub rcx, rdx
    rcx = v3015;

    // 0x141018b4d: sub rcx, rdi
    rcx = v3023;

    // 0x141018b53: add r9, rdi
    r9 = v3039;

    // 0x141018b5a: add r9, rcx
    r9 = v3047;

    // 0x141018b5d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141018b65: mov rcx, rax
    rcx = v3067;

    // 0x141018b68: mov rdi, rax
    rdi = v3067;

    // 0x141018b7d: mov rax, rcx
    rax = v3084;

    // 0x141018b83: mov rsi, rax
    rsi = v3095;

    // 0x141018ba8: add rax, rsi
    rax = v3100;

    // 0x141018bb7: lea rcx, [rax + rdi]
    rcx = v3146;

    // 0x141018bbe: add rdi, rdi
    rdi = v3150;

    // 0x141018bc1: mov rsi, rcx
    rsi = v3148;

    // 0x141018bc4: sub rcx, rdi
    rcx = v3148;

    // 0x141018bc7: mov rdi, rax
    rdi = v3130;

    // 0x141018bdd: mov r10, rax
    r10 = v3130;

    // 0x141018c26: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141018c60: sub rsi, rcx
    rsi = v3390;

    // 0x141018c70: add rcx, rdx
    rcx = v3300;

    // 0x141018c77: add rax, rcx
    rax = v3416;

    // 0x141018c81: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141018c89: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141018caa: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141018cda: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141018cfe: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141018d64: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141018d73: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141018dbe: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141018dca: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141018df4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141018e5a: mov rax, r14
    rax = v3005;

    // 0x141018e5d: sub rax, r8
    rax = t3;

    // 0x141018e60: add rcx, rax
    rcx = t4;

    // 0x141018e6d: add rsi, rcx
    rsi = t5;

    // 0x141018e87: add rcx, rax
    rcx = t6;

    // 0x141018e94: add rsi, rcx
    rsi = t7;

    // 0x141018eae: add rcx, rax
    rcx = t8;

    // 0x141018ebb: add rsi, rcx
    rsi = t9;

    // 0x141018ed5: add rcx, rax
    rcx = t10;

    // 0x141018ee2: add rsi, rcx
    rsi = t11;

    // 0x141018efc: add rcx, rax
    rcx = t12;

    // 0x141018f09: add rsi, rcx
    rsi = t13;

    // 0x141018f23: add rcx, rax
    rcx = t14;

    // 0x141018f30: add rsi, rcx
    rsi = t15;

    // 0x141018f4a: add rcx, rax
    rcx = t16;

    // 0x141018f57: add rsi, rcx
    rsi = t17;

    // 0x141018f71: add rcx, rax
    rcx = t18;

    // 0x141018f7e: add rsi, rcx
    rsi = t19;

    // 0x141018f98: add rcx, rax
    rcx = t20;

    // 0x141018fa5: add rax, rcx
    rax = t21;

    // 0x141018fb9: mov rax, r13
    rax = v2792;

    // 0x1410190af: add rax, r14
    rax = t22;

    // 0x1410190b2: mov r12, r14
    r12 = v3005;

    // 0x1410190bc: sub r8, rax
    r8 = t23;

    // 0x1410190c9: add rcx, r8
    rcx = t24;

    // 0x1410190cc: mov r9, qword ptr [rbp - 0x70]
    r9 = v2822;

    // 0x1410190d0: or r9, rbx
    r9 = v4496;

    // 0x1410190d3: imul r9, rcx
    r9 = v4488;

    // 0x1410190e4: mov rsi, r13
    rsi = v2792;

    // 0x1410190e7: sub rsi, rax
    rsi = t25;

    // 0x1410190ea: add rsi, rcx
    rsi = t26;

    // 0x1410190ed: sub rsi, r9
    rsi = t27;

    // 0x1410190fa: add rcx, rsi
    rcx = t28;

    // 0x1410190fd: add r9, rax
    r9 = t29;

    // 0x141019104: add r9, rcx
    r9 = v4554;

    // 0x141019111: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3590;

    // 0x141019115: mov r8, rdx
    r8 = v4576;

    // 0x141019118: xor r8, r10
    r8 = t30;

    // 0x14101911b: imul r8, r10
    r8 = t31;

    // 0x14101911f: mov rsi, r8
    rsi = v4587;

    // 0x141019122: shr rsi, 0x3c
    rsi = t32;

    // 0x14101912d: mov rdi, r8
    rdi = v4587;

    // 0x141019132: shr rdi, cl
    rdi = t33;

    // 0x141019135: mov ecx, esi
    rcx = t34;

    // 0x141019137: shr rdi, cl
    rdi = t35;

    // 0x14101913a: xor rdi, r8
    rdi = t36;

    // 0x141019147: mov r11, rdx
    r11 = v4576;

    // 0x14101914a: mov r14, rdx
    r14 = v4576;

    // 0x14101914d: xor r11, r8
    r11 = t37;

    // 0x141019150: imul r11, r8
    r11 = t38;

    // 0x141019154: mov rsi, r11
    rsi = v4658;

    // 0x141019157: shr rsi, 0x3c
    rsi = t39;

    // 0x14101915b: mov rdx, r11
    rdx = v4658;

    // 0x141019160: shr rdx, cl
    rdx = t40;

    // 0x141019163: mov ecx, esi
    rcx = t41;

    // 0x141019165: shr rdx, cl
    rdx = t42;

    // 0x141019168: imul rdi, r10
    rdi = t43;

    // 0x141019176: mov rbx, r14
    rbx = v4649;

    // 0x141019179: mov r13, r14
    r13 = v4649;

    // 0x14101917c: xor rbx, r10
    rbx = t44;

    // 0x14101917f: imul rbx, r10
    rbx = t45;

    // 0x141019183: mov rsi, rbx
    rsi = v4709;

    // 0x141019186: shr rsi, 0x3c
    rsi = t46;

    // 0x14101918a: mov r14, rbx
    r14 = v4709;

    // 0x14101918f: shr r14, cl
    r14 = t47;

    // 0x141019192: mov ecx, esi
    rcx = t48;

    // 0x141019194: shr r14, cl
    r14 = t49;

    // 0x141019197: xor rdx, r11
    rdx = t50;

    // 0x14101919a: imul rdx, r8
    rdx = t51;

    // 0x14101919e: xor r14, rbx
    r14 = t52;

    // 0x1410191a1: imul r14, r10
    r14 = t53;

    // 0x1410191a5: xor rdx, rdi
    rdx = t54;

    // 0x1410191b9: add r8, rdx
    r8 = t55;

    // 0x1410191bc: xor r14, rdi
    r14 = t56;

    // 0x1410191cb: xor r10, r14
    r10 = t57;

    // 0x1410191ce: setne cl
    rcx = t58;

    // 0x1410191e2: mov rbx, r13
    rbx = v4700;

    // 0x1410191e5: xor rbx, r11
    rbx = t59;

    // 0x1410191e8: imul rbx, r11
    rbx = t60;

    // 0x1410191ec: mov rsi, rbx
    rsi = v4840;

    // 0x1410191ef: shr rsi, 0x3c
    rsi = t61;

    // 0x1410191f3: mov r14, rbx
    r14 = v4840;

    // 0x1410191f8: shr r14, cl
    r14 = t62;

    // 0x1410191fb: mov ecx, esi
    rcx = t63;

    // 0x1410191fd: shr r14, cl
    r14 = t64;

    // 0x141019200: xor r14, rbx
    r14 = t65;

    // 0x141019203: imul r14, r11
    r14 = t66;

    // 0x141019207: xor r14, rdi
    r14 = t67;

    // 0x141019216: xor rcx, r14
    rcx = t68;

    // 0x141019219: setne dl
    rdx = t69;

    // 0x141019225: or rcx, r10
    rcx = t70;

    // 0x141019228: sete bl
    rbx = t71;

    // 0x141019235: mov r11, r13
    r11 = v4700;

    // 0x141019238: xor r11, r10
    r11 = t72;

    // 0x14101923b: imul r11, r10
    r11 = t73;

    // 0x14101923f: mov rsi, r11
    rsi = v4948;

    // 0x141019242: shr rsi, 0x3c
    rsi = t74;

    // 0x141019246: mov r14, r11
    r14 = v4948;

    // 0x14101924b: shr r14, cl
    r14 = t75;

    // 0x14101924e: mov ecx, esi
    rcx = t76;

    // 0x141019250: shr r14, cl
    r14 = t77;

    // 0x141019253: xor r14, r11
    r14 = t78;

    // 0x141019256: imul r14, r10
    r14 = t79;

    // 0x14101925a: xor r14, rdi
    r14 = t80;

    // 0x14101927a: setne cl
    rcx = t81;

    // 0x141019289: sete al
    rax = t82;

    // 0x14101928c: and eax, ebx
    rax = t83;

    // 0x14101928e: mov rcx, rax
    rcx = v5039;

    // 0x1410192b2: imul r8, rcx
    r8 = t84;

    // 0x1410192d1: sub r9, r8
    r9 = t85;

    // 0x1410192e6: mov rax, rsi
    rax = v5019;

    // 0x1410192ec: imul rdx, r12
    rdx = t86;

    // 0x1410192f0: lea rcx, [rsi + rdx]
    rcx = v5149;

    // 0x1410192f4: and rcx, r10
    rcx = t87;

    // 0x1410192fb: shr rdx, 0x29
    rdx = t88;

    // 0x141019302: adc edx, esi
    rdx = t89;

    // 0x141019304: shl rdx, 0x29
    rdx = t90;

    // 0x141019308: or rdx, rcx
    rdx = t91;

    // 0x141019315: mov r10, rdx
    r10 = v5200;

    // 0x141019318: mov r13, rdx
    r13 = v5200;

    // 0x14101931b: xor r10, rdi
    r10 = t92;

    // 0x14101931e: imul r10, rdi
    r10 = t93;

    // 0x141019322: mov rsi, r10
    rsi = v5220;

    // 0x141019325: shr rsi, 0x3c
    rsi = t94;

    // 0x141019334: mov r11, r10
    r11 = v5220;

    // 0x14101933a: shr r11, cl
    r11 = t95;

    // 0x14101933d: mov ecx, esi
    rcx = t96;

    // 0x14101933f: shr r11, cl
    r11 = t97;

    // 0x141019342: xor r11, r10
    r11 = t98;

    // 0x141019345: imul r11, rdi
    r11 = t99;

    // 0x141019353: mov r10, rdx
    r10 = v5200;

    // 0x141019356: xor r10, rdi
    r10 = t100;

    // 0x141019359: imul r10, rdi
    r10 = t101;

    // 0x14101935d: mov rsi, r10
    rsi = v5293;

    // 0x141019360: shr rsi, 0x3c
    rsi = t102;

    // 0x141019364: mov rax, r10
    rax = v5293;

    // 0x14101936a: shr rax, cl
    rax = t103;

    // 0x14101936d: mov ecx, esi
    rcx = t104;

    // 0x14101936f: shr rax, cl
    rax = t105;

    // 0x141019372: xor rax, r10
    rax = t106;

    // 0x141019375: imul rax, rdi
    rax = t107;

    // 0x141019379: add r9, r8
    r9 = v5078;

    // 0x14101937c: xor rax, r11
    rax = t108;

    // 0x141019386: mov r10, rax
    r10 = v5346;

    // 0x141019389: sub r10, r9
    r10 = t109;

    // 0x141019396: mov rax, qword ptr [rbp - 0x28]
    rax = v3772;

    // 0x14101939a: mov r14, rax
    r14 = v5376;

    // 0x14101939d: xor r14, rbx
    r14 = t110;

    // 0x1410193a0: imul r14, rbx
    r14 = t111;

    // 0x1410193a4: mov rsi, r14
    rsi = v5387;

    // 0x1410193a7: shr rsi, 0x3c
    rsi = t112;

    // 0x1410193ab: mov rdi, r14
    rdi = v5387;

    // 0x1410193b1: shr rdi, cl
    rdi = t113;

    // 0x1410193b4: mov ecx, esi
    rcx = t114;

    // 0x1410193b6: shr rdi, cl
    rdi = t115;

    // 0x1410193c3: add rdx, r10
    rdx = t116;

    // 0x1410193c6: xor rdi, r14
    rdi = t117;

    // 0x1410193c9: imul rdi, rbx
    rdi = t118;

    // 0x1410193d7: mov rbx, rax
    rbx = v5376;

    // 0x1410193da: mov r8, rax
    r8 = v5376;

    // 0x1410193dd: xor rbx, r10
    rbx = t119;

    // 0x1410193e0: imul rbx, r10
    rbx = t120;

    // 0x1410193e4: mov rsi, rbx
    rsi = v5455;

    // 0x1410193e7: shr rsi, 0x3c
    rsi = t121;

    // 0x1410193eb: mov r14, rbx
    r14 = v5455;

    // 0x1410193f1: shr r14, cl
    r14 = t122;

    // 0x1410193f4: mov ecx, esi
    rcx = t123;

    // 0x1410193f6: shr r14, cl
    r14 = t124;

    // 0x1410193f9: xor r14, rbx
    r14 = t125;

    // 0x1410193fc: imul r14, r10
    r14 = t126;

    // 0x141019400: xor r14, rdi
    r14 = t127;

    // 0x141019410: sete al
    rax = t128;

    // 0x141019420: mov rbx, r8
    rbx = v5446;

    // 0x141019423: mov r15, r8
    r15 = v5446;

    // 0x141019426: xor rbx, r10
    rbx = t129;

    // 0x141019429: imul rbx, r10
    rbx = t130;

    // 0x14101942d: mov rsi, rbx
    rsi = v5536;

    // 0x141019430: shr rsi, 0x3c
    rsi = t131;

    // 0x141019434: mov r14, rbx
    r14 = v5536;

    // 0x14101943a: shr r14, cl
    r14 = t132;

    // 0x14101943d: mov ecx, esi
    rcx = t133;

    // 0x14101943f: shr r14, cl
    r14 = t134;

    // 0x141019442: xor r14, rbx
    r14 = t135;

    // 0x141019445: imul r14, r10
    r14 = t136;

    // 0x141019449: xor r14, rdi
    r14 = t137;

    // 0x141019459: sete r8b
    r8 = t138;

    // 0x14101946b: mov rbx, r15
    rbx = v5527;

    // 0x14101946e: xor rbx, r10
    rbx = t139;

    // 0x141019471: imul rbx, r10
    rbx = t140;

    // 0x141019475: mov rsi, rbx
    rsi = v5615;

    // 0x141019478: shr rsi, 0x3c
    rsi = t141;

    // 0x14101947c: mov r14, rbx
    r14 = v5615;

    // 0x141019482: shr r14, cl
    r14 = t142;

    // 0x141019485: mov ecx, esi
    rcx = t143;

    // 0x141019487: shr r14, cl
    r14 = t144;

    // 0x14101948a: xor r14, rbx
    r14 = t145;

    // 0x14101948d: imul r14, r10
    r14 = t146;

    // 0x141019491: xor r14, rdi
    r14 = t147;

    // 0x141019494: mov ebx, r8d
    rbx = t148;

    // 0x141019497: and bl, al
    rbx = t149;

    // 0x1410194a8: sete al
    rax = t150;

    // 0x1410194ab: mov r8d, eax
    r8 = t151;

    // 0x1410194be: mov r10, r13
    r10 = v5211;

    // 0x1410194c1: xor r10, rdi
    r10 = t152;

    // 0x1410194c4: imul r10, rdi
    r10 = t153;

    // 0x1410194c8: mov rsi, r10
    rsi = v5717;

    // 0x1410194cb: shr rsi, 0x3c
    rsi = t154;

    // 0x1410194cf: mov r14, r10
    r14 = v5717;

    // 0x1410194d5: shr r14, cl
    r14 = t155;

    // 0x1410194d8: mov ecx, esi
    rcx = t156;

    // 0x1410194da: shr r14, cl
    r14 = t157;

    // 0x1410194dd: xor r14, r10
    r14 = t158;

    // 0x1410194e0: imul r14, rdi
    r14 = t159;

    // 0x1410194e4: movzx eax, bl
    rax = t160;

    // 0x1410194ed: and eax, r8d
    rax = t161;

    // 0x1410194f0: mov r8d, eax
    r8 = t161;

    // 0x1410194f9: xor r14, r11
    r14 = t162;

    // 0x14101950b: sete al
    rax = t163;

    // 0x14101951b: mov r10, r13
    r10 = v5211;

    // 0x141019525: xor r10, rdi
    r10 = t164;

    // 0x141019528: imul r10, rdi
    r10 = t165;

    // 0x14101952c: mov rsi, r10
    rsi = v5845;

    // 0x14101952f: shr rsi, 0x3c
    rsi = t166;

    // 0x141019533: mov rbx, r10
    rbx = v5845;

    // 0x14101953d: shr rbx, cl
    rbx = t167;

    // 0x141019540: mov ecx, esi
    rcx = t168;

    // 0x141019542: shr rbx, cl
    rbx = t169;

    // 0x141019545: xor rbx, r10
    rbx = t170;

    // 0x141019548: imul rbx, rdi
    rbx = t171;

    // 0x14101954c: xor rbx, r11
    rbx = t172;

    // 0x14101955e: sete sil
    rsi = t173;

    // 0x141019562: mov r14d, esi
    r14 = t174;

    // 0x141019572: mov r10, r13
    r10 = v5211;

    // 0x141019575: xor r10, rdi
    r10 = t175;

    // 0x141019578: imul r10, rdi
    r10 = t176;

    // 0x14101957c: mov rsi, r10
    rsi = v5941;

    // 0x14101957f: shr rsi, 0x3c
    rsi = t177;

    // 0x141019583: mov rbx, r10
    rbx = v5941;

    // 0x141019589: shr rbx, cl
    rbx = t178;

    // 0x14101958c: mov ecx, esi
    rcx = t179;

    // 0x14101958e: shr rbx, cl
    rbx = t180;

    // 0x141019591: xor rbx, r10
    rbx = t181;

    // 0x141019594: imul rbx, rdi
    rbx = t182;

    // 0x141019598: xor rbx, r11
    rbx = t183;

    // 0x14101959b: mov ecx, r14d
    rcx = t174;

    // 0x14101959e: and cl, al
    rcx = t184;

    // 0x1410195b2: sete sil
    rsi = t185;

    // 0x1410195b9: movzx eax, cl
    rax = t186;

    // 0x1410195c2: and eax, esi
    rax = t187;

    // 0x1410195c4: or eax, r8d
    rax = t188;

    // 0x1410195d1: mov r12, rdx
    r12 = v5423;

    // 0x1410195d8: add r12, r9
    r12 = v5338;

    // 0x1410195e5: mov rax, qword ptr [rbp - 0x18]
    rax = v3590;

    // 0x1410195e9: mov r9, rax
    r9 = v6084;

    // 0x1410195ec: xor r9, rdi
    r9 = t189;

    // 0x1410195ef: imul r9, rdi
    r9 = t190;

    // 0x1410195f3: mov rsi, r9
    rsi = v6095;

    // 0x1410195f6: shr rsi, 0x3c
    rsi = t191;

    // 0x1410195fa: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x141019609: mov r10, r9
    r10 = v6095;

    // 0x14101960e: shr r10, cl
    r10 = t192;

    // 0x141019611: mov ecx, esi
    rcx = t193;

    // 0x141019613: shr r10, cl
    r10 = t194;

    // 0x141019616: xor r10, r9
    r10 = t195;

    // 0x141019619: imul r10, rdi
    r10 = t196;

    // 0x141019627: mov r11, rax
    r11 = v6084;

    // 0x14101962a: mov r8, rax
    r8 = v6084;

    // 0x14101962d: xor r11, r9
    r11 = t197;

    // 0x141019630: imul r11, r9
    r11 = t198;

    // 0x141019634: mov rsi, r11
    rsi = v6172;

    // 0x141019637: shr rsi, 0x3c
    rsi = t199;

    // 0x14101963b: mov rdi, r11
    rdi = v6172;

    // 0x141019640: shr rdi, cl
    rdi = t200;

    // 0x141019643: mov ecx, esi
    rcx = t201;

    // 0x141019645: shr rdi, cl
    rdi = t202;

    // 0x141019648: xor rdi, r11
    rdi = t203;

    // 0x14101964b: imul rdi, r9
    rdi = t204;

    // 0x141019651: mov rax, qword ptr [rbp - 0x20]
    rax = v2940;

    // 0x141019661: sub rdx, r12
    rdx = t205;

    // 0x141019672: mov r9, rdx
    r9 = v6251;

    // 0x141019675: xor r10, rdi
    r10 = t206;

    // 0x141019687: sete dl
    rdx = t207;

    // 0x141019697: mov r11, r8
    r11 = v6163;

    // 0x14101969a: xor r11, r10
    r11 = t208;

    // 0x14101969d: imul r11, r10
    r11 = t209;

    // 0x1410196a1: mov rsi, r11
    rsi = v6301;

    // 0x1410196a4: shr rsi, 0x3c
    rsi = t210;

    // 0x1410196a8: mov r14, r11
    r14 = v6301;

    // 0x1410196ad: shr r14, cl
    r14 = t211;

    // 0x1410196b0: mov ecx, esi
    rcx = t212;

    // 0x1410196b2: shr r14, cl
    r14 = t213;

    // 0x1410196b5: xor r14, r11
    r14 = t214;

    // 0x1410196b8: imul r14, r10
    r14 = t215;

    // 0x1410196bc: mov r10d, edx
    r10 = t216;

    // 0x1410196c2: xor r14, rdi
    r14 = t217;

    // 0x1410196d4: sete al
    rax = t218;

    // 0x1410196e7: mov r14, r8
    r14 = v6163;

    // 0x1410196ea: xor r14, r11
    r14 = t219;

    // 0x1410196ed: imul r14, r11
    r14 = t220;

    // 0x1410196f1: mov rsi, r14
    rsi = v6400;

    // 0x1410196f4: shr rsi, 0x3c
    rsi = t221;

    // 0x1410196f8: mov r15, r14
    r15 = v6400;

    // 0x1410196fd: shr r15, cl
    r15 = t222;

    // 0x141019700: mov ecx, esi
    rcx = t223;

    // 0x141019702: shr r15, cl
    r15 = t224;

    // 0x141019705: xor r15, r14
    r15 = t225;

    // 0x141019708: imul r15, r11
    r15 = t226;

    // 0x14101970c: xor r15, rdi
    r15 = t227;

    // 0x141019721: sete cl
    rcx = t228;

    // 0x141019727: mov r13d, eax
    r13 = t229;

    // 0x14101972a: and r13d, ecx
    r13 = t230;

    // 0x141019737: mov r14, r8
    r14 = v6163;

    // 0x14101973a: xor r14, r11
    r14 = t231;

    // 0x14101973d: imul r14, r11
    r14 = t232;

    // 0x141019741: mov rsi, r14
    rsi = v6495;

    // 0x141019744: shr rsi, 0x3c
    rsi = t233;

    // 0x141019748: mov rdx, r14
    rdx = v6495;

    // 0x14101974d: shr rdx, cl
    rdx = t234;

    // 0x141019750: mov ecx, esi
    rcx = t235;

    // 0x141019752: shr rdx, cl
    rdx = t236;

    // 0x14101975f: xor rdx, r14
    rdx = t237;

    // 0x141019762: imul rdx, r11
    rdx = t238;

    // 0x141019766: xor rdx, rdi
    rdx = t239;

    // 0x141019770: mov rcx, rdx
    rcx = v6558;

    // 0x141019773: mov rdx, r12
    rdx = v6074;

    // 0x14101977d: sub rcx, r12
    rcx = t240;

    // 0x141019780: mov r15, r9
    r15 = v6255;

    // 0x14101978a: sub rcx, r9
    rcx = v6591;

    // 0x141019797: add r10, rcx
    r10 = t241;

    // 0x1410197a4: mov r9, r8
    r9 = v6163;

    // 0x1410197a7: mov r11, r8
    r11 = v6163;

    // 0x1410197aa: xor r11, rdi
    r11 = t242;

    // 0x1410197ad: imul r11, rdi
    r11 = t243;

    // 0x1410197b1: mov rsi, r11
    rsi = v6643;

    // 0x1410197b4: shr rsi, 0x3c
    rsi = t244;

    // 0x1410197b8: mov r12, qword ptr [rbp - 0x88]
    r12 = v2794;

    // 0x1410197c8: mov r14, r11
    r14 = v6643;

    // 0x1410197cd: shr r14, cl
    r14 = t245;

    // 0x1410197d0: mov ecx, esi
    rcx = t246;

    // 0x1410197d2: shr r14, cl
    r14 = t247;

    // 0x1410197d5: xor r14, r11
    r14 = t248;

    // 0x1410197d8: imul r14, rdi
    r14 = t249;

    // 0x1410197e6: mov rax, r8
    rax = v6163;

    // 0x1410197e9: xor rax, rdi
    rax = t250;

    // 0x1410197ec: imul rax, rdi
    rax = t251;

    // 0x1410197f0: mov rsi, rax
    rsi = v6718;

    // 0x1410197f3: shr rsi, 0x3c
    rsi = t252;

    // 0x1410197f7: mov r11, rax
    r11 = v6718;

    // 0x1410197fc: shr r11, cl
    r11 = t253;

    // 0x1410197ff: mov ecx, esi
    rcx = t254;

    // 0x141019801: shr r11, cl
    r11 = t255;

    // 0x141019804: xor r11, rax
    r11 = t256;

    // 0x141019807: imul r11, rdi
    r11 = t257;

    // 0x14101980f: mov r8, qword ptr [rbp - 0x90]
    r8 = v3003;

    // 0x14101981c: mov r13, r12
    r13 = v6656;

    // 0x141019823: add rax, rdx
    rax = v6578;

    // 0x141019830: sub r15, rax
    r15 = t258;

    // 0x141019841: xor r11, r14
    r11 = t259;

    // 0x141019853: sete dl
    rdx = t260;

    // 0x141019856: mov r12d, edx
    r12 = t261;

    // 0x141019866: mov rsi, r9
    rsi = v6632;

    // 0x141019869: xor rsi, rdx
    rsi = t262;

    // 0x14101986c: imul rsi, rdx
    rsi = t263;

    // 0x141019870: mov rdi, rsi
    rdi = v6864;

    // 0x141019873: shr rdi, 0x3c
    rdi = t264;

    // 0x141019877: mov r11, rsi
    r11 = v6864;

    // 0x14101987c: shr r11, cl
    r11 = t265;

    // 0x14101987f: mov ecx, edi
    rcx = t266;

    // 0x141019881: shr r11, cl
    r11 = t267;

    // 0x141019884: xor r11, rsi
    r11 = t268;

    // 0x141019887: imul r11, rdx
    r11 = t269;

    // 0x14101988b: mov edi, r12d
    rdi = t261;

    // 0x141019891: xor r11, r14
    r11 = t270;

    // 0x1410198a3: sete dl
    rdx = t271;

    // 0x1410198a6: mov r12d, edx
    r12 = t272;

    // 0x1410198b3: mov rsi, r9
    rsi = v6632;

    // 0x1410198b6: xor rsi, r8
    rsi = t273;

    // 0x1410198b9: imul rsi, r8
    rsi = t274;

    // 0x1410198bd: mov rdx, rsi
    rdx = v6958;

    // 0x1410198c0: shr rdx, 0x3c
    rdx = t275;

    // 0x1410198c4: mov r11, rsi
    r11 = v6958;

    // 0x1410198c9: shr r11, cl
    r11 = t276;

    // 0x1410198cc: mov ecx, edx
    rcx = t277;

    // 0x1410198ce: shr r11, cl
    r11 = t278;

    // 0x1410198d1: xor r11, rsi
    r11 = t279;

    // 0x1410198d4: imul r11, r8
    r11 = t280;

    // 0x1410198d8: xor r11, r14
    r11 = t281;

    // 0x1410198ed: sete dl
    rdx = t282;

    // 0x1410198f3: mov ecx, r12d
    rcx = t272;

    // 0x1410198f6: mov r8d, r12d
    r8 = t272;

    // 0x1410198fd: and ecx, edx
    rcx = t283;

    // 0x141019901: mov r12, rcx
    r12 = v7050;

    // 0x14101990e: xor r9, rdx
    r9 = t284;

    // 0x141019911: imul r9, rdx
    r9 = t285;

    // 0x141019915: mov rsi, r9
    rsi = v7068;

    // 0x141019918: shr rsi, 0x3c
    rsi = t286;

    // 0x14101991c: mov r11, r9
    r11 = v7068;

    // 0x141019921: shr r11, cl
    r11 = t287;

    // 0x141019924: mov ecx, esi
    rcx = t288;

    // 0x141019926: shr r11, cl
    r11 = t289;

    // 0x141019929: xor r11, r9
    r11 = t290;

    // 0x14101992c: imul r11, rdx
    r11 = t291;

    // 0x141019930: xor r11, r14
    r11 = t292;

    // 0x14101993a: mov rcx, r11
    rcx = v7113;

    // 0x14101993d: sub rcx, qword ptr [rbp - 0xf0]
    rcx = t293;

    // 0x141019944: sub rcx, qword ptr [rbp - 0x98]
    rcx = v7133;

    // 0x14101994b: sub rcx, r10
    rcx = v7141;

    // 0x14101994e: sub rcx, r15
    rcx = v7149;

    // 0x14101995b: add rdx, rcx
    rdx = t294;

    // 0x14101995e: add rax, qword ptr [rbp - 0x78]
    rax = t295;

    // 0x141019962: add rax, r15
    rax = v7175;

    // 0x14101996f: add rcx, rax
    rcx = t296;

    // 0x141019976: add rcx, rdx
    rcx = v7193;

    // 0x141019979: mov r10, qword ptr [rbp - 0x128]
    r10 = v2673;

    // 0x141019990: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3005;

    // 0x141019997: mov r11, qword ptr [rbp - 0x130]
    r11 = v3538;

    // 0x14101999e: sub rcx, r11
    rcx = t297;

    // 0x1410199a1: add rcx, rax
    rcx = t298;

    // 0x1410199a4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3460;

    // 0x1410199a8: sub rbx, r11
    rbx = t299;

    // 0x1410199ab: mov rax, qword ptr [rbp - 0xc0]
    rax = v5039;

    // 0x1410199b2: or rax, qword ptr [rbp - 0x38]
    rax = v7265;

    // 0x1410199b6: or rax, qword ptr [rbp - 0xb8]
    rax = v7267;

    // 0x1410199bd: imul rax, rbx
    rax = t300;

    // 0x1410199c1: sub rcx, rax
    rcx = t301;

    // 0x1410199ce: add rdx, rcx
    rdx = t302;

    // 0x1410199d1: or r12, qword ptr [rbp - 0xa0]
    r12 = v6800;

    // 0x1410199d8: sub rbx, rax
    rbx = t303;

    // 0x1410199db: add rax, r11
    rax = t304;

    // 0x1410199e6: add rax, rdx
    rax = v7318;

    // 0x1410199e9: sub rbx, rdx
    rbx = v7310;

    // 0x1410199ec: mov rcx, r12
    rcx = v7303;

    // 0x1410199ef: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6529;

    // 0x1410199f6: or rcx, r9
    rcx = v7348;

    // 0x141019a01: add rbx, rax
    rbx = v7330;

    // 0x141019a0f: mov r15, qword ptr [rbp - 0x140]
    r15 = v3486;

    // 0x141019a16: sub rcx, r15
    rcx = v7382;

    // 0x141019a1e: mov r14, qword ptr [rbp - 0x148]
    r14 = v3473;

    // 0x141019a25: sbb rax, r14
    rax = v7394;

    // 0x141019a28: mov edx, dword ptr [rbp - 0x40]
    rdx = t305;

    // 0x141019a2b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3003;

    // 0x141019a32: and dl, dil
    rdx = t306;

    // 0x141019a35: mov esi, r8d
    rsi = t272;

    // 0x141019a38: and sil, dl
    rsi = t307;

    // 0x141019a5e: add rcx, r15
    rcx = v7384;

    // 0x141019a70: mov r14, r10
    r14 = v7213;

    // 0x141019a7e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3759;

    // 0x141019a82: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3499;

    // 0x141019a89: sub rdx, rcx
    rdx = t308;

    // 0x141019a99: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v2910;

    // 0x141019aa0: or rsi, rax
    rsi = v7558;

    // 0x141019aa3: or rsi, r9
    rsi = v7560;

    // 0x141019aa6: or rsi, r12
    rsi = v7567;

    // 0x141019aa9: mov rax, rdx
    rax = v7530;

    // 0x141019aac: imul rax, rsi
    rax = v7581;

    // 0x141019ab0: add rax, rcx
    rax = t309;

    // 0x141019ab3: mov rdx, rax
    rdx = v7587;

    // 0x141019abb: mov r9, qword ptr [rbp - 0x160]
    r9 = v3525;

    // 0x141019ac2: sub rax, r9
    rax = v7597;

    // 0x141019aca: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3512;

    // 0x141019ad1: sbb rcx, rdi
    rcx = v7609;

    // 0x141019adc: add rax, r9
    rax = v7599;

    // 0x141019aee: mov rax, qword ptr [rbp - 0x108]
    rax = v4407;

    // 0x141019afc: add rax, r11
    rax = v7237;

    // 0x141019b03: mov rax, qword ptr [rbp - 0x68]
    rax = v5019;

    // 0x141019b07: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3551;

    // 0x141019b0e: sub rax, rcx
    rax = t310;

    // 0x141019b15: add rax, rcx
    rax = v7713;

    // 0x141019b26: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3577;

    // 0x141019b2d: sub rax, rdi
    rax = v7748;

    // 0x141019b35: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3564;

    // 0x141019b3c: sbb rcx, rdx
    rcx = v7760;

    // 0x141019b47: add rax, rdi
    rax = v7750;

    // 0x141019b55: mov rax, qword ptr [rbp - 0x18]
    rax = v3590;

    // 0x141019b59: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4390;

    // 0x141019b60: sub rcx, rax
    rcx = t311;

    // 0x141019b67: add rcx, rax
    rcx = v7818;

    // 0x141019b7b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2792;

    // 0x141019b97: add rcx, rdx
    rcx = v7855;

    // 0x141019bab: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3616;

    // 0x141019bb2: sub rax, rdi
    rax = v7896;

    // 0x141019bba: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3603;

    // 0x141019bc1: sbb rcx, rdx
    rcx = v7908;

    // 0x141019bcc: add rax, rdi
    rax = v7898;

    // 0x141019bea: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3642;

    // 0x141019bf1: sub rcx, rdi
    rcx = v7968;

    // 0x141019bf9: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3629;

    // 0x141019c00: sbb rax, rdx
    rax = v7980;

    // 0x141019c0b: add rcx, rdi
    rcx = v7970;

    // 0x141019c22: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3668;

    // 0x141019c29: sub rax, r9
    rax = v8029;

    // 0x141019c31: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3655;

    // 0x141019c38: sbb rdx, rdi
    rdx = v8041;

    // 0x141019c43: add rax, r9
    rax = v8031;

    // 0x141019c5e: mov rdx, qword ptr [rbp - 0x220]
    rdx = v2944;

    // 0x141019c65: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3681;

    // 0x141019c6c: sub rcx, rdx
    rcx = t312;

    // 0x141019c79: add rax, rcx
    rax = t313;

    // 0x141019c7c: imul rax, rsi
    rax = v8124;

    // 0x141019c8d: add rcx, rax
    rcx = t314;

    // 0x141019c97: mov rax, qword ptr [rbp - 0x30]
    rax = v3067;

    // 0x141019c9b: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v3300;

    // 0x141019ca9: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5039;

    // 0x141019cb0: imul rbx, rax
    rbx = t315;

    // 0x141019cbe: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3005;

    // 0x141019cc5: imul rax, r15
    rax = t316;

    // 0x141019cc9: add r9, rbx
    r9 = t317;

    // 0x141019ccc: sub rax, r9
    rax = t318;

    // 0x141019cd9: add r10, rax
    r10 = t319;

    // 0x141019ce6: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5211;

    // 0x141019ced: mov rdx, r13
    rdx = v8230;

    // 0x141019cf0: xor rdx, rdi
    rdx = t320;

    // 0x141019cf3: imul rdx, rdi
    rdx = t321;

    // 0x141019cf7: mov rsi, rdx
    rsi = v8241;

    // 0x141019cfa: shr rsi, 0x3c
    rsi = t322;

    // 0x141019cfe: mov r11, rdx
    r11 = v8241;

    // 0x141019d01: mov al, byte ptr [rbp - 1]
    rax = t323;

    // 0x141019d04: mov ecx, eax
    rcx = t324;

    // 0x141019d06: shr r11, cl
    r11 = t325;

    // 0x141019d09: mov ecx, esi
    rcx = t326;

    // 0x141019d0b: shr r11, cl
    r11 = t327;

    // 0x141019d0e: xor r11, rdx
    r11 = t328;

    // 0x141019d11: imul r11, rdi
    r11 = t329;

    // 0x141019d1f: mov rcx, r13
    rcx = v8230;

    // 0x141019d22: xor rcx, rdi
    rcx = t330;

    // 0x141019d25: imul rcx, rdi
    rcx = t331;

    // 0x141019d29: mov rsi, rcx
    rsi = v8300;

    // 0x141019d2c: shr rsi, 0x3c
    rsi = t332;

    // 0x141019d30: mov rdx, rcx
    rdx = v8300;

    // 0x141019d33: mov r13, rcx
    r13 = v8300;

    // 0x141019d36: mov ecx, eax
    rcx = t333;

    // 0x141019d38: shr rdx, cl
    rdx = t334;

    // 0x141019d3b: mov ecx, esi
    rcx = t335;

    // 0x141019d3d: shr rdx, cl
    rdx = t336;

    // 0x141019d40: xor rdx, r13
    rdx = t337;

    // 0x141019d43: imul rdx, rdi
    rdx = t338;

    // 0x141019d47: xor rdx, r11
    rdx = t339;

    // 0x141019d54: xor rax, rdx
    rax = t340;

    // 0x141019d61: add rcx, rax
    rcx = t341;

    // 0x141019d64: mov rax, r15
    rax = v8196;

    // 0x141019d71: and rax, rsi
    rax = t342;

    // 0x141019d74: lea rdx, [rcx + r15]
    rdx = t343;

    // 0x141019d78: and rdx, rsi
    rdx = t344;

    // 0x141019d7b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5095;

    // 0x141019d83: shr r15, 0x29
    r15 = t345;

    // 0x141019d87: shr rcx, 0x29
    rcx = t346;

    // 0x141019d8e: adc ecx, r15d
    rcx = t347;

    // 0x141019d91: shl rcx, 0x29
    rcx = t348;

    // 0x141019d95: or rcx, rdx
    rcx = t349;

    // 0x141019da2: imul rax, rcx
    rax = t350;

    // 0x141019da6: add r9, r10
    r9 = v8202;

    // 0x141019da9: add r10, rbx
    r10 = v8190;

    // 0x141019dac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8169;

    // 0x141019db0: sub rdx, r10
    rdx = t351;

    // 0x141019db3: sub rax, r9
    rax = t352;

    // 0x141019db6: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v6050;

    // 0x141019dc1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7350;

    // 0x141019dc5: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6238;

    // 0x141019dcc: or rcx, r15
    rcx = v8493;

    // 0x141019dcf: sub rdx, rax
    rdx = v8469;

    // 0x141019dd6: add rax, r9
    rax = v8451;

    // 0x141019dd9: add rax, rdx
    rax = v8514;

    // 0x141019de3: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3694;

    // 0x141019dea: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4435;

    // 0x141019df1: sub rcx, rax
    rcx = t353;

    // 0x141019df8: add rcx, rax
    rcx = v8541;

    // 0x141019e0c: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3720;

    // 0x141019e13: sub rax, rdi
    rax = v8578;

    // 0x141019e1b: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3707;

    // 0x141019e22: sbb rcx, rdx
    rcx = v8590;

    // 0x141019e2d: add rax, rdi
    rax = v8580;

    // 0x141019e4b: mov rdi, qword ptr [rbp - 0x210]
    rdi = v3746;

    // 0x141019e52: sub rax, rdi
    rax = v8650;

    // 0x141019e5a: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3733;

    // 0x141019e61: sbb rcx, rdx
    rcx = v8662;

    // 0x141019e6c: add rax, rdi
    rax = v8652;

    // 0x141019e80: mov rax, qword ptr [rbp - 0x60]
    rax = v3759;

    // 0x141019e84: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4356;

    // 0x141019e8b: sub rcx, rax
    rcx = t354;

    // 0x141019e99: add rcx, rax
    rcx = v8720;

    // 0x141019ea3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3772;

    // 0x141019ea7: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4373;

    // 0x141019eae: sub rax, rcx
    rax = t355;

    // 0x141019eb5: add rax, rcx
    rax = v8766;

    // 0x141019ebf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x141019ec6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2940;

    // 0x141019ecc: or rcx, rsi
    rcx = v8394;

    // 0x141019ecf: or rcx, qword ptr [rbp - 0x158]
    rcx = v4816;

    // 0x141019ed6: or rcx, qword ptr [rbp - 0x150]
    rcx = t356;

    // 0x141019edd: or rcx, qword ptr [rbp - 0x138]
    rcx = t357;

    // 0x141019ee4: mov eax, dword ptr [rbp - 0x44]
    rax = t358;

    // 0x141019ee7: and al, dl
    rax = t359;

    // 0x141019ee9: mov r13d, dword ptr [rbp - 0xc]
    r13 = t360;

    // 0x141019eed: mov edx, r13d
    rdx = t360;

    // 0x141019ef0: and dl, al
    rdx = t361;

    // 0x141019ef5: mov r10d, dword ptr [rbp - 0xc4]
    r10 = t362;

    // 0x141019eff: or rcx, rax
    rcx = v8833;

    // 0x141019f02: mov r12d, dword ptr [rbp - 0xc8]
    r12 = t363;

    // 0x141019f09: mov al, byte ptr [rbp - 2]
    rax = t364;

    // 0x141019f0c: and al, r12b
    rax = t365;

    // 0x141019f0f: and al, byte ptr [rbp - 3]
    rax = t366;

    // 0x141019f12: mov edx, eax
    rdx = t367;

    // 0x141019f14: mov eax, dword ptr [rbp - 0x50]
    rax = t368;

    // 0x141019f17: mov r9d, dword ptr [rbp - 0x3c]
    r9 = t369;

    // 0x141019f1b: and al, r9b
    rax = t370;

    // 0x141019f1e: and al, byte ptr [rbp - 0x4c]
    rax = t371;

    // 0x141019f21: or al, dl
    rax = t372;

    // 0x141019f23: movzx eax, al
    rax = t373;

    // 0x141019f26: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2852;

    // 0x141019f2c: or rcx, r8
    rcx = v8874;

    // 0x141019f2f: or rcx, rax
    rcx = v8943;

    // 0x141019f3c: imul rsi, rcx
    rsi = t374;

    // 0x141019f4a: mov rax, rcx
    rax = v8950;

    // 0x141019f4d: mul rdx
    rax = t375;
    rdx = t376;

    // 0x141019f50: add rdx, rsi
    rdx = t377;

    // 0x141019f5d: add rax, rsi
    rax = t378;

    // 0x141019f6a: adc rsi, rdx
    rsi = t379;

    // 0x141019f6d: mov rdx, qword ptr [rbp - 0x228]
    rdx = v3798;

    // 0x141019f78: mov r11, qword ptr [rbp - 0x230]
    r11 = v3785;

    // 0x141019f86: add rdx, r11
    rdx = v9008;

    // 0x141019f89: add rdx, rsi
    rdx = v9002;

    // 0x141019f9a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7540;

    // 0x141019fa1: or r11, qword ptr [rbp - 0x70]
    r11 = v2822;

    // 0x141019fa5: mov rdx, qword ptr [rbp - 0x238]
    rdx = v3811;

    // 0x141019fac: mov rax, qword ptr [rbp - 0x68]
    rax = v5019;

    // 0x141019fb0: sub rdx, rax
    rdx = v9064;

    // 0x141019fb3: or r11, rbx
    r11 = v9057;

    // 0x141019fb6: imul r11, rdx
    r11 = v9068;

    // 0x141019fba: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3772;

    // 0x141019fbe: sub rsi, rax
    rsi = v9087;

    // 0x141019fc1: add rax, r11
    rax = v9083;

    // 0x141019fc4: sub rsi, r11
    rsi = t380;

    // 0x141019fc7: sub rdx, r11
    rdx = t381;

    // 0x141019fce: add rax, rsi
    rax = v9097;

    // 0x141019fd1: sub rdx, rsi
    rdx = v9113;

    // 0x141019fd9: add rdx, rax
    rdx = v9125;

    // 0x141019fed: imul rsi, rcx
    rsi = t382;

    // 0x141019ffb: mov rax, rcx
    rax = v8950;

    // 0x141019ffe: mul rdx
    rax = t383;
    rdx = t384;

    // 0x14101a001: add rdx, rsi
    rdx = t385;

    // 0x14101a00e: add rax, rcx
    rax = t386;

    // 0x14101a01b: adc rcx, rdx
    rcx = t387;

    // 0x14101a01e: mov rdx, qword ptr [rbp - 0x240]
    rdx = v3837;

    // 0x14101a029: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3824;

    // 0x14101a037: add rdx, rsi
    rdx = v9215;

    // 0x14101a03a: add rdx, rcx
    rdx = v9209;

    // 0x14101a055: mov rsi, qword ptr [rbp - 0x250]
    rsi = v3863;

    // 0x14101a05c: sub rax, rsi
    rax = v9264;

    // 0x14101a064: mov rdx, qword ptr [rbp - 0x258]
    rdx = v3850;

    // 0x14101a06b: sbb rcx, rdx
    rcx = v9276;

    // 0x14101a076: add rax, rsi
    rax = v9266;

    // 0x14101a094: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3447;

    // 0x14101a09b: add r8, qword ptr [rbp - 0x1e0]
    r8 = t388;

    // 0x14101a0a2: mov eax, dword ptr [rbp - 0xd0]
    rax = t160;

    // 0x14101a0a8: and al, r12b
    rax = t389;

    // 0x14101a0ab: mov ecx, dword ptr [rbp - 0xcc]
    rcx = t186;

    // 0x14101a0b1: and cl, r9b
    rcx = t390;

    // 0x14101a0b4: or cl, al
    rcx = t391;

    // 0x14101a0b6: mov edx, ecx
    rdx = t392;

    // 0x14101a0c5: mov r9, rsi
    r9 = v9336;

    // 0x14101a0cf: sub eax, r8d
    rax = t393;

    // 0x14101a0d6: add eax, r8d
    rax = t394;

    // 0x14101a0de: sub ecx, eax
    rcx = t395;

    // 0x14101a0e0: movzx edx, dl
    rdx = t396;

    // 0x14101a0eb: add ecx, eax
    rcx = t394;

    // 0x14101a0ed: mov ebx, r10d
    rbx = t362;

    // 0x14101a0f0: mov eax, ebx
    rax = t362;

    // 0x14101a0f2: mov edi, dword ptr [rbp - 0x44]
    rdi = t397;

    // 0x14101a0f5: and al, dil
    rax = t398;

    // 0x14101a0f8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2940;

    // 0x14101a0fc: and al, sil
    rax = t399;

    // 0x14101a10b: sub r8d, ecx
    r8 = t400;

    // 0x14101a115: add r8d, ecx
    r8 = t394;

    // 0x14101a11c: mov ecx, dword ptr [rbp - 8]
    rcx = t401;

    // 0x14101a11f: mov eax, ecx
    rax = t401;

    // 0x14101a127: mov r10d, dword ptr [rbp - 0x40]
    r10 = t402;

    // 0x14101a12b: and ecx, r10d
    rcx = t403;

    // 0x14101a131: and r10d, dword ptr [rbp - 0x48]
    r10 = t404;

    // 0x14101a138: mov ecx, ebx
    rcx = t362;

    // 0x14101a13c: and r13d, edi
    r13 = t405;

    // 0x14101a153: mov rcx, r9
    rcx = v9392;

    // 0x14101a159: add r8, qword ptr [rbp - 0x120]
    r8 = t406;

    // 0x14101a16d: add r9, qword ptr [rbp - 0x1f0]
    r9 = t407;

    // 0x14101a174: mov rax, r9
    rax = v9642;

    // 0x14101a177: shr rax, 0x20
    rax = t408;

    // 0x14101a17b: lea esi, [r8 - 0x279b]
    rsi = t409;

    // 0x14101a186: mov rdi, r8
    rdi = v9624;

    // 0x14101a189: shr r8, 0x30
    r8 = t410;

    // 0x14101a18d: sub r8d, eax
    r8 = t411;

    // 0x14101a19b: add r8d, eax
    r8 = t412;

    // 0x14101a1b8: add r13, qword ptr [rbp - 0x100]
    r13 = t413;

    // 0x14101a1bf: shr rdi, 0x10
    rdi = t414;

    // 0x14101a1c3: sub edi, r9d
    rdi = t415;

    // 0x14101a1c9: add edi, r9d
    rdi = t416;

    // 0x14101a1d0: mov r12, r14
    r12 = v7518;

    // 0x14101a1d3: mov r14, rbx
    r14 = v9715;

    // 0x14101a1dd: sub edx, r8d
    rdx = t417;

    // 0x14101a1ec: mov ebx, r13d
    rbx = t418;

    // 0x14101a1ef: sub ebx, r8d
    rbx = t419;

    // 0x14101a1f2: sub ebx, edx
    rbx = t419;

    // 0x14101a1f8: shr r9, 0x30
    r9 = t420;

    // 0x14101a200: sub r14d, r9d
    r14 = t421;

    // 0x14101a207: mov edi, r13d
    rdi = t422;

    // 0x14101a20a: shr edi, 0x10
    rdi = t423;

    // 0x14101a20d: sub edi, r9d
    rdi = t424;

    // 0x14101a210: sub edi, r14d
    rdi = t424;

    // 0x14101a220: mov eax, dword ptr [rbp - 0x18]
    rax = t394;

    // 0x14101a223: sub r15d, eax
    r15 = t425;

    // 0x14101a22a: add r15d, eax
    r15 = t394;

    // 0x14101a236: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9346;

    // 0x14101a23a: mov r15d, edx
    r15 = t426;

    // 0x14101a23d: shr r15d, 0x10
    r15 = t427;

    // 0x14101a247: sub eax, r15d
    rax = t428;

    // 0x14101a24e: add eax, r15d
    rax = t427;

    // 0x14101a257: sub r15d, eax
    r15 = t429;

    // 0x14101a25f: add r15d, eax
    r15 = t427;

    // 0x14101a267: sub eax, r15d
    rax = t430;

    // 0x14101a26d: add eax, r15d
    rax = t427;

    // 0x14101a276: sub r15d, eax
    r15 = t431;

    // 0x14101a27d: add r15d, eax
    r15 = t427;

    // 0x14101a289: shr rdx, 0x20
    rdx = t432;

    // 0x14101a28d: mov r15, qword ptr [rbp - 0x88]
    r15 = v2794;

    // 0x14101a29b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2852;

    // 0x14101a2a5: sub r11d, edx
    r11 = t433;

    // 0x14101a2ac: add r11d, edx
    r11 = t434;

    // 0x14101a2af: mov eax, dword ptr [rbp - 0x4c]
    rax = t435;

    // 0x14101a2b2: and eax, dword ptr [rbp - 0x3c]
    rax = t436;

    // 0x14101a2b5: mov ecx, dword ptr [rbp - 0x50]
    rcx = t437;

    // 0x14101a2b8: and ecx, eax
    rcx = t438;

    // 0x14101a2ba: or ecx, dword ptr [rbp - 0xd4]
    rcx = t439;

    // 0x14101a2c7: sub eax, r11d
    rax = t440;

    // 0x14101a2cd: add ecx, r11d
    rcx = t434;

    // 0x14101a2d5: sub eax, ecx
    rax = t441;

    // 0x14101a2dd: add eax, ecx
    rax = t434;

    // 0x14101a2df: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3003;

    // 0x14101a2e9: mov esi, dword ptr [rbp - 0x48]
    rsi = t272;

    // 0x14101a2ee: mov ecx, dword ptr [rbp - 8]
    rcx = t403;

    // 0x14101a2fc: sub r11d, eax
    r11 = t442;

    // 0x14101a303: add r11d, eax
    r11 = t434;

    // 0x14101a3ae: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9660;

    // 0x14101a3d5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9762;

    // 0x14101a3d9: sub eax, edx
    rax = t443;

    // 0x14101a3df: add eax, edx
    rax = t416;

    // 0x14101a3e9: add r8d, dword ptr [rbp - 0x70]
    r8 = t412;

    // 0x14101a3ed: add ebx, r8d
    rbx = t412;

    // 0x14101a3fc: add edi, r9d
    rdi = t444;

    // 0x14101a408: mov rax, qword ptr [rbp - 0x68]
    rax = v9715;

    // 0x14101a410: shr r13, 0x20
    r13 = t445;

    // 0x14101a414: sub r13d, eax
    r13 = t446;

    // 0x14101a430: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5039;

    // 0x14101a437: imul rax, rcx
    rax = t447;

    // 0x14101a445: imul rdx, rcx
    rdx = t448;

    // 0x14101a453: add rcx, rdx
    rcx = t449;

    // 0x14101a45b: sub rdx, rcx
    rdx = v10600;

    // 0x14101a468: add rsi, rdx
    rsi = t450;

    // 0x14101a473: sub rdx, rsi
    rdx = v10618;

    // 0x14101a480: add rdi, rdx
    rdi = t451;

    // 0x14101a48b: sub rdx, rdi
    rdx = v10640;

    // 0x14101a498: add r8, rdx
    r8 = t452;

    // 0x14101a4a3: sub rdx, r8
    rdx = v10662;

    // 0x14101a4b0: add r9, rdx
    r9 = t453;

    // 0x14101a4bb: add rax, qword ptr [rbp - 0x260]
    rax = t454;

    // 0x14101a4c2: add rax, rcx
    rax = v10706;

    // 0x14101a4c5: add rax, rsi
    rax = v10714;

    // 0x14101a4c8: add rax, rdi
    rax = v10722;

    // 0x14101a4cb: add rax, r8
    rax = v10730;

    // 0x14101a4ce: add rax, r9
    rax = v10738;

    // 0x14101a4d1: add rax, qword ptr [r12]
    rax = t455;

    // 0x14101a4df: add rcx, rax
    rcx = t456;

    // 0x14101a4e9: pop rbp
    rbp = v2057;

    // 0x140473da0: mov rsp, r12
    rsp = v9781;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7372;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7595;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7692;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7727;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7834;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8522;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8557;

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
    rbx = v8747;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8782;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9145;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140473db0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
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
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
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
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t499;
    *(uint8_t*)0x7fff001fef3e = t500;
    *(uint8_t*)0x7fff001fef3d = t501;
    *(uint8_t*)0x7fff001fef3c = t502;
    *(uint8_t*)0x7fff001fef3b = t503;
    *(uint8_t*)0x7fff001fef3a = t504;
    *(uint8_t*)0x7fff001fef39 = t505;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047743d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14130bc3c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14130bc4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141018a5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141018a8e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf1fd2946d3586729;

    // 0x141018a94: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2822;

    // 0x141018aa4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf1fd2946d358672a;

    // 0x141018aad: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2852;

    // 0x141018adc: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc600f6e95dfbf909;

    // 0x141018ae3: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2910;

    // 0x141018af6: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc600f6e95dfbf90a;

    // 0x141018b09: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x4d;
    *(uint8_t*)0x7fff001fec16 = 0xe6;
    *(uint8_t*)0x7fff001fec15 = 0x4f;
    *(uint8_t*)0x7fff001fec14 = 0x93;
    *(uint8_t*)0x7fff001fec13 = 0x27;
    *(uint8_t*)0x7fff001fec12 = 0xee;
    *(uint8_t*)0x7fff001fec11 = 0x2c;
    *(uint64_t*)0x7fff001fec10 = v2944;

    // 0x141018b35: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x799a921afb8c0ef4;

    // 0x141018b6b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3067;

    // 0x141018bf4: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141018bfd: cmp rsi, r10
    *(bytes<0>*)<sym> = v3209;

    // 0x141018c12: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xe1;
    *(uint8_t*)0x7fff001fec5e = 0x9d;
    *(uint8_t*)0x7fff001fec5d = 0x4d;
    *(uint8_t*)0x7fff001fec5c = 0x24;
    *(uint8_t*)0x7fff001fec5b = 0x66;
    *(uint8_t*)0x7fff001fec5a = 0x3f;
    *(uint8_t*)0x7fff001fec59 = 0xcc;
    *(uint64_t*)0x7fff001fec58 = v3300;

    // 0x141018c2e: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x40;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x3d;
    *(uint64_t*)0x7fff001febd0 = v3327;

    // 0x141018c4c: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2940;

    // 0x141018c7a: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141018c85: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3447;

    // 0x141018c8e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t541;
    *(uint8_t*)0x7fff001fedde = t542;
    *(uint8_t*)0x7fff001feddd = t543;
    *(uint8_t*)0x7fff001feddc = t544;
    *(uint8_t*)0x7fff001feddb = t545;
    *(uint8_t*)0x7fff001fedda = t546;
    *(uint8_t*)0x7fff001fedd9 = t547;
    *(uint64_t*)0x7fff001fedd8 = v3460;

    // 0x141018c97: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3473;

    // 0x141018ca3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3486;

    // 0x141018caf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t548;
    *(uint8_t*)0x7fff001fed8e = t549;
    *(uint8_t*)0x7fff001fed8d = t550;
    *(uint8_t*)0x7fff001fed8c = t551;
    *(uint8_t*)0x7fff001fed8b = t552;
    *(uint8_t*)0x7fff001fed8a = t553;
    *(uint8_t*)0x7fff001fed89 = t554;
    *(uint64_t*)0x7fff001fed88 = v3499;

    // 0x141018cbb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3512;

    // 0x141018cc7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3525;

    // 0x141018cd3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3538;

    // 0x141018cdf: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t555;
    *(uint8_t*)0x7fff001fecc6 = t556;
    *(uint8_t*)0x7fff001fecc5 = t557;
    *(uint8_t*)0x7fff001fecc4 = t558;
    *(uint8_t*)0x7fff001fecc3 = t559;
    *(uint8_t*)0x7fff001fecc2 = t560;
    *(uint8_t*)0x7fff001fecc1 = t561;
    *(uint64_t*)0x7fff001fecc0 = v3551;

    // 0x141018ceb: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3564;

    // 0x141018cf7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3577;

    // 0x141018d06: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t562;
    *(uint8_t*)0x7fff001fee1e = t563;
    *(uint8_t*)0x7fff001fee1d = t564;
    *(uint8_t*)0x7fff001fee1c = t565;
    *(uint8_t*)0x7fff001fee1b = t566;
    *(uint8_t*)0x7fff001fee1a = t567;
    *(uint8_t*)0x7fff001fee19 = t568;
    *(uint64_t*)0x7fff001fee18 = v3590;

    // 0x141018d12: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3603;

    // 0x141018d21: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3616;

    // 0x141018d30: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3629;

    // 0x141018d3f: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3642;

    // 0x141018d4e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3655;

    // 0x141018d5d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3668;

    // 0x141018d6c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t569;
    *(uint8_t*)0x7fff001fec66 = t570;
    *(uint8_t*)0x7fff001fec65 = t571;
    *(uint8_t*)0x7fff001fec64 = t572;
    *(uint8_t*)0x7fff001fec63 = t573;
    *(uint8_t*)0x7fff001fec62 = t574;
    *(uint8_t*)0x7fff001fec61 = t575;
    *(uint64_t*)0x7fff001fec60 = v3681;

    // 0x141018d7b: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t576;
    *(uint8_t*)0x7fff001fec3e = t577;
    *(uint8_t*)0x7fff001fec3d = t578;
    *(uint8_t*)0x7fff001fec3c = t579;
    *(uint8_t*)0x7fff001fec3b = t580;
    *(uint8_t*)0x7fff001fec3a = t581;
    *(uint8_t*)0x7fff001fec39 = t582;
    *(uint64_t*)0x7fff001fec38 = v3694;

    // 0x141018d8a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3707;

    // 0x141018d99: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3720;

    // 0x141018da8: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3733;

    // 0x141018db7: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3746;

    // 0x141018dc6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t583;
    *(uint8_t*)0x7fff001fedd6 = t584;
    *(uint8_t*)0x7fff001fedd5 = t585;
    *(uint8_t*)0x7fff001fedd4 = t586;
    *(uint8_t*)0x7fff001fedd3 = t587;
    *(uint8_t*)0x7fff001fedd2 = t588;
    *(uint8_t*)0x7fff001fedd1 = t589;
    *(uint64_t*)0x7fff001fedd0 = v3759;

    // 0x141018dd2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t590;
    *(uint8_t*)0x7fff001fee0e = t591;
    *(uint8_t*)0x7fff001fee0d = t592;
    *(uint8_t*)0x7fff001fee0c = t593;
    *(uint8_t*)0x7fff001fee0b = t594;
    *(uint8_t*)0x7fff001fee0a = t595;
    *(uint8_t*)0x7fff001fee09 = t596;
    *(uint64_t*)0x7fff001fee08 = v3772;

    // 0x141018dde: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3785;

    // 0x141018ded: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3798;

    // 0x141018dfc: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t597;
    *(uint8_t*)0x7fff001febfe = t598;
    *(uint8_t*)0x7fff001febfd = t599;
    *(uint8_t*)0x7fff001febfc = t600;
    *(uint8_t*)0x7fff001febfb = t601;
    *(uint8_t*)0x7fff001febfa = t602;
    *(uint8_t*)0x7fff001febf9 = t603;
    *(uint64_t*)0x7fff001febf8 = v3811;

    // 0x141018e0b: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3824;

    // 0x141018e1a: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3837;

    // 0x141018e29: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3850;

    // 0x141018e38: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3863;

    // 0x141018e49: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v3428;

    // 0x141018fb2: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141019058: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4356;

    // 0x141019067: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4373;

    // 0x141019076: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4390;

    // 0x141019085: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4407;

    // 0x141019090: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3003;

    // 0x14101909b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4435;

    // 0x1410190b5: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t604;
    *(uint8_t*)0x7fff001fed56 = t605;
    *(uint8_t*)0x7fff001fed55 = t606;
    *(uint8_t*)0x7fff001fed54 = t607;
    *(uint8_t*)0x7fff001fed53 = t608;
    *(uint8_t*)0x7fff001fed52 = t609;
    *(uint8_t*)0x7fff001fed51 = t610;
    *(uint64_t*)0x7fff001fed50 = v3005;

    // 0x141019135: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x141019163: mov ecx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x141019192: mov ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1410191a8: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t614;
    *(uint8_t*)0x7fff001fec56 = t615;
    *(uint8_t*)0x7fff001fec55 = t616;
    *(uint8_t*)0x7fff001fec54 = t617;
    *(uint8_t*)0x7fff001fec53 = t618;
    *(uint8_t*)0x7fff001fec52 = t619;
    *(uint8_t*)0x7fff001fec51 = t620;
    *(uint64_t*)0x7fff001fec50 = v4765;

    // 0x1410191d1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4816;

    // 0x1410191fb: mov ecx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x14101921c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4908;

    // 0x14101924e: mov ecx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141019269: cmp r14, rax
    *(bytes<0>*)<sym> = t623;

    // 0x14101927d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5021;

    // 0x14101928c: and eax, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x141019291: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t625;
    *(uint8_t*)0x7fff001fed76 = t626;
    *(uint8_t*)0x7fff001fed75 = t627;
    *(uint8_t*)0x7fff001fed74 = t628;
    *(uint8_t*)0x7fff001fed73 = t629;
    *(uint8_t*)0x7fff001fed72 = t630;
    *(uint8_t*)0x7fff001fed71 = t631;
    *(uint64_t*)0x7fff001fed70 = v5039;

    // 0x1410192b9: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x11;
    *(uint8_t*)0x7fff001fedae = 0x9c;
    *(uint8_t*)0x7fff001fedad = 0xd5;
    *(uint8_t*)0x7fff001fedac = 0xd2;
    *(uint8_t*)0x7fff001fedab = 0xc9;
    *(uint8_t*)0x7fff001fedaa = 0x4a;
    *(uint8_t*)0x7fff001feda9 = 0xd9;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1410192c3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5095;

    // 0x1410192e2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5019;

    // 0x1410192ff: cmp rcx, rax
    *(bytes<0>*)<sym> = v5155;

    // 0x141019302: adc edx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x14101933d: mov ecx, esi
    *(bytes<0>*)<sym> = t633;

    // 0x14101936d: mov ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x14101937f: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t635;
    *(uint8_t*)0x7fff001fec46 = t636;
    *(uint8_t*)0x7fff001fec45 = t637;
    *(uint8_t*)0x7fff001fec44 = t638;
    *(uint8_t*)0x7fff001fec43 = t639;
    *(uint8_t*)0x7fff001fec42 = t640;
    *(uint8_t*)0x7fff001fec41 = t641;
    *(uint64_t*)0x7fff001fec40 = v5346;

    // 0x1410193b4: mov ecx, esi
    *(bytes<0>*)<sym> = t642;

    // 0x1410193f4: mov ecx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x14101940d: cmp r14, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x141019413: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t645;
    *(uint8_t*)0x7fff001fee2e = t645;

    // 0x14101943d: mov ecx, esi
    *(bytes<0>*)<sym> = t646;

    // 0x141019456: cmp r14, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x14101945d: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t648;
    *(uint8_t*)0x7fff001fee2d = t648;

    // 0x141019485: mov ecx, esi
    *(bytes<0>*)<sym> = t649;

    // 0x141019494: mov ebx, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x1410194a5: cmp r14, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x1410194ab: mov r8d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x1410194ae: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t653;
    *(uint32_t*)0x7fff001fed68 = t652;

    // 0x1410194d8: mov ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x1410194e4: movzx eax, bl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1410194e7: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t657;
    *(uint8_t*)0x7fff001fed62 = t658;
    *(uint8_t*)0x7fff001fed61 = t659;
    *(uint8_t*)0x7fff001fed60 = v5762;
    *(uint32_t*)0x7fff001fed60 = v5763;

    // 0x1410194ed: and eax, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x1410194f3: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = t661;
    *(uint8_t*)0x7fff001fed5e = t662;
    *(uint8_t*)0x7fff001fed5d = t663;
    *(uint8_t*)0x7fff001fed5c = t664;
    *(uint32_t*)0x7fff001fed5c = v5773;

    // 0x141019508: cmp r14, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x14101950e: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = t666;
    *(uint32_t*)0x7fff001fede0 = t667;

    // 0x14101951e: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t668;
    *(uint8_t*)0x7fff001fed3e = t669;
    *(uint8_t*)0x7fff001fed3d = t670;
    *(uint8_t*)0x7fff001fed3c = t671;
    *(uint8_t*)0x7fff001fed3b = t672;
    *(uint8_t*)0x7fff001fed3a = t673;
    *(uint8_t*)0x7fff001fed39 = t674;
    *(uint64_t*)0x7fff001fed38 = v5211;

    // 0x141019539: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x7c;

    // 0x141019540: mov ecx, esi
    *(bytes<0>*)<sym> = t675;

    // 0x14101955b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x141019562: mov r14d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x141019565: mov dword ptr [rbp - 0x4c], esi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = t678;
    *(uint32_t*)0x7fff001fede4 = t677;

    // 0x14101958c: mov ecx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1410195aa: cmp rbx, rsi
    *(bytes<0>*)<sym> = t680;

    // 0x1410195b6: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t681;
    *(uint32_t*)0x7fff001fedf4 = t682;

    // 0x1410195b9: movzx eax, cl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x1410195bc: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = t685;
    *(uint8_t*)0x7fff001fed66 = t686;
    *(uint8_t*)0x7fff001fed65 = t687;
    *(uint8_t*)0x7fff001fed64 = v6023;
    *(uint32_t*)0x7fff001fed64 = v6024;

    // 0x1410195c2: and eax, esi
    *(bytes<0>*)<sym> = t688;

    // 0x1410195c4: or eax, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x1410195ca: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6050;

    // 0x141019611: mov ecx, esi
    *(bytes<0>*)<sym> = t690;

    // 0x141019643: mov ecx, esi
    *(bytes<0>*)<sym> = t691;

    // 0x141019667: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6238;

    // 0x141019684: cmp r10, rcx
    *(bytes<0>*)<sym> = t692;

    // 0x14101968a: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee24 = t693;
    *(uint32_t*)0x7fff001fee24 = t694;

    // 0x1410196b0: mov ecx, esi
    *(bytes<0>*)<sym> = t695;

    // 0x1410196bc: mov r10d, edx
    *(bytes<0>*)<sym> = t694;

    // 0x1410196d1: cmp r14, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x1410196d7: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t697;
    *(uint32_t*)0x7fff001fed6c = t698;

    // 0x141019700: mov ecx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x141019719: cmp r15, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x141019724: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t701;
    *(uint32_t*)0x7fff001fedec = t702;

    // 0x141019727: mov r13d, eax
    *(bytes<0>*)<sym> = t698;

    // 0x14101972a: and r13d, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x141019750: mov ecx, esi
    *(bytes<0>*)<sym> = t704;

    // 0x141019758: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6529;

    // 0x141019769: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t705;
    *(uint8_t*)0x7fff001fed16 = t706;
    *(uint8_t*)0x7fff001fed15 = t707;
    *(uint8_t*)0x7fff001fed14 = t708;
    *(uint8_t*)0x7fff001fed13 = t709;
    *(uint8_t*)0x7fff001fed12 = t710;
    *(uint8_t*)0x7fff001fed11 = t711;
    *(uint64_t*)0x7fff001fed10 = v6558;

    // 0x141019776: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t712;
    *(uint8_t*)0x7fff001fed46 = t713;
    *(uint8_t*)0x7fff001fed45 = t714;
    *(uint8_t*)0x7fff001fed44 = t715;
    *(uint8_t*)0x7fff001fed43 = t716;
    *(uint8_t*)0x7fff001fed42 = t717;
    *(uint8_t*)0x7fff001fed41 = t718;
    *(uint64_t*)0x7fff001fed40 = v6074;

    // 0x141019783: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v6255;

    // 0x1410197d0: mov ecx, esi
    *(bytes<0>*)<sym> = t719;

    // 0x1410197ff: mov ecx, esi
    *(bytes<0>*)<sym> = t720;

    // 0x141019836: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6800;

    // 0x141019850: cmp r11, rcx
    *(bytes<0>*)<sym> = t721;

    // 0x141019856: mov r12d, edx
    *(bytes<0>*)<sym> = t722;

    // 0x141019859: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = t723;
    *(uint32_t*)0x7fff001fedf0 = t722;

    // 0x14101987f: mov ecx, edi
    *(bytes<0>*)<sym> = t724;

    // 0x1410198a0: cmp r11, rcx
    *(bytes<0>*)<sym> = t725;

    // 0x1410198a6: mov r12d, edx
    *(bytes<0>*)<sym> = t726;

    // 0x1410198cc: mov ecx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x1410198e5: cmp r11, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1410198f0: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = t729;

    // 0x1410198f9: mov dword ptr [rbp - 0x48], r12d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = t730;
    *(uint32_t*)0x7fff001fede8 = v6944;

    // 0x1410198fd: and ecx, edx
    *(bytes<0>*)<sym> = t731;

    // 0x141019924: mov ecx, esi
    *(bytes<0>*)<sym> = t732;

    // 0x141019933: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t733;
    *(uint8_t*)0x7fff001fed36 = t734;
    *(uint8_t*)0x7fff001fed35 = t735;
    *(uint8_t*)0x7fff001fed34 = t736;
    *(uint8_t*)0x7fff001fed33 = t737;
    *(uint8_t*)0x7fff001fed32 = t738;
    *(uint8_t*)0x7fff001fed31 = t739;
    *(uint64_t*)0x7fff001fed30 = v7113;

    // 0x141019980: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v7205;

    // 0x1410199f9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7350;

    // 0x141019a28: mov edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t722;

    // 0x141019a44: mov dword ptr [rbp - 0xa0], r8d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141019a64: mov qword ptr [r10 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t747;
    *(uint8_t*)0x7fff001fee4e = t748;
    *(uint8_t*)0x7fff001fee4d = t749;
    *(uint8_t*)0x7fff001fee4c = t750;
    *(uint8_t*)0x7fff001fee4b = t751;
    *(uint8_t*)0x7fff001fee4a = t752;
    *(uint8_t*)0x7fff001fee49 = t753;
    *(uint64_t*)0x7fff001fee48 = v7372;

    // 0x141019a68: mov qword ptr [r10 + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v7477;

    // 0x141019a6c: mov qword ptr [r10 + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7469;

    // 0x141019a92: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7540;

    // 0x141019ae2: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t754;
    *(uint8_t*)0x7fff001fee76 = t755;
    *(uint8_t*)0x7fff001fee75 = t756;
    *(uint8_t*)0x7fff001fee74 = t757;
    *(uint8_t*)0x7fff001fee73 = t758;
    *(uint8_t*)0x7fff001fee72 = t759;
    *(uint8_t*)0x7fff001fee71 = t760;
    *(uint64_t*)0x7fff001fee70 = v7595;

    // 0x141019ae6: mov qword ptr [r10 + 0x40], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v7637;

    // 0x141019aea: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7629;

    // 0x141019aff: mov qword ptr [r10 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7692;

    // 0x141019b18: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t761;
    *(uint8_t*)0x7fff001fee96 = t762;
    *(uint8_t*)0x7fff001fee95 = t763;
    *(uint8_t*)0x7fff001fee94 = t764;
    *(uint8_t*)0x7fff001fee93 = t765;
    *(uint8_t*)0x7fff001fee92 = t766;
    *(uint8_t*)0x7fff001fee91 = t767;
    *(uint64_t*)0x7fff001fee90 = v7727;

    // 0x141019b4d: mov qword ptr [r10 + 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v7788;

    // 0x141019b51: mov qword ptr [r10 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7780;

    // 0x141019b6a: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t768;
    *(uint8_t*)0x7fff001feece = t769;
    *(uint8_t*)0x7fff001feecd = t770;
    *(uint8_t*)0x7fff001feecc = t771;
    *(uint8_t*)0x7fff001feecb = t772;
    *(uint8_t*)0x7fff001feeca = t773;
    *(uint8_t*)0x7fff001feec9 = t774;
    *(uint64_t*)0x7fff001feec8 = v7834;

    // 0x141019b9a: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7875;

    // 0x141019bd2: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7936;

    // 0x141019bd9: mov qword ptr [r10 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v7928;

    // 0x141019c11: mov qword ptr [r10 + 0xd0], rax
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8008;

    // 0x141019c49: mov qword ptr [r10 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8000;

    // 0x141019c50: mov qword ptr [r10 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8069;

    // 0x141019c57: mov qword ptr [r10 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8061;

    // 0x141019c90: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t775;
    *(uint8_t*)0x7fff001fef2e = t776;
    *(uint8_t*)0x7fff001fef2d = t777;
    *(uint8_t*)0x7fff001fef2c = t778;
    *(uint8_t*)0x7fff001fef2b = t779;
    *(uint8_t*)0x7fff001fef2a = t780;
    *(uint8_t*)0x7fff001fef29 = t781;
    *(uint64_t*)0x7fff001fef28 = v8146;

    // 0x141019ca5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x1e;
    *(uint8_t*)0x7fff001fee06 = 0x62;
    *(uint8_t*)0x7fff001fee05 = 0xb2;
    *(uint8_t*)0x7fff001fee04 = 0xdb;
    *(uint64_t*)0x7fff001fee00 = v8169;

    // 0x141019d04: mov ecx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x141019d09: mov ecx, esi
    *(bytes<0>*)<sym> = t783;

    // 0x141019d36: mov ecx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x141019d3b: mov ecx, esi
    *(bytes<0>*)<sym> = t784;

    // 0x141019d8b: cmp rdx, rax
    *(bytes<0>*)<sym> = t785;

    // 0x141019d8e: adc ecx, r15d
    *(bytes<0>*)<sym> = t786;

    // 0x141019ddc: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t787;
    *(uint8_t*)0x7fff001fef36 = t788;
    *(uint8_t*)0x7fff001fef35 = t789;
    *(uint8_t*)0x7fff001fef34 = t790;
    *(uint8_t*)0x7fff001fef33 = t791;
    *(uint8_t*)0x7fff001fef32 = t792;
    *(uint8_t*)0x7fff001fef31 = t793;
    *(uint64_t*)0x7fff001fef30 = v8522;

    // 0x141019dfb: mov qword ptr [r14 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t794;
    *(uint8_t*)0x7fff001fef3e = t795;
    *(uint8_t*)0x7fff001fef3d = t796;
    *(uint8_t*)0x7fff001fef3c = t797;
    *(uint8_t*)0x7fff001fef3b = t798;
    *(uint8_t*)0x7fff001fef3a = t799;
    *(uint8_t*)0x7fff001fef39 = t800;
    *(uint64_t*)0x7fff001fef38 = v8557;

    // 0x141019e33: mov qword ptr [r14 + 0x118], rcx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8618;

    // 0x141019e3a: mov qword ptr [r14 + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8610;

    // 0x141019e72: mov qword ptr [r14 + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8690;

    // 0x141019e79: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8682;

    // 0x141019e8e: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7303;

    // 0x141019e9c: mov qword ptr [r14 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t801;
    *(uint8_t*)0x7fff001fef96 = t802;
    *(uint8_t*)0x7fff001fef95 = t803;
    *(uint8_t*)0x7fff001fef94 = t804;
    *(uint8_t*)0x7fff001fef93 = t805;
    *(uint8_t*)0x7fff001fef92 = t806;
    *(uint8_t*)0x7fff001fef91 = t807;
    *(uint64_t*)0x7fff001fef90 = v8747;

    // 0x141019eb8: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t808;
    *(uint8_t*)0x7fff001fef9e = t809;
    *(uint8_t*)0x7fff001fef9d = t810;
    *(uint8_t*)0x7fff001fef9c = t811;
    *(uint8_t*)0x7fff001fef9b = t812;
    *(uint8_t*)0x7fff001fef9a = t813;
    *(uint8_t*)0x7fff001fef99 = t814;
    *(uint64_t*)0x7fff001fef98 = v8782;

    // 0x141019ee4: mov eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t702;

    // 0x141019ee9: mov r13d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t694;

    // 0x141019ef5: mov r10d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t698;

    // 0x141019f02: mov r12d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t652;

    // 0x141019f12: mov edx, eax
    *(bytes<0>*)<sym> = t815;

    // 0x141019f14: mov eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t667;

    // 0x141019f17: mov r9d, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t682;

    // 0x141019f23: movzx eax, al
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x141019f8c: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9012;

    // 0x141019f93: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9025;

    // 0x141019fdc: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t818;
    *(uint8_t*)0x7fff001fefb6 = t819;
    *(uint8_t*)0x7fff001fefb5 = t820;
    *(uint8_t*)0x7fff001fefb4 = t821;
    *(uint8_t*)0x7fff001fefb3 = t822;
    *(uint8_t*)0x7fff001fefb2 = t823;
    *(uint8_t*)0x7fff001fefb1 = t824;
    *(uint64_t*)0x7fff001fefb0 = v9145;

    // 0x14101a03d: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9219;

    // 0x14101a044: mov qword ptr [r14 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9232;

    // 0x14101a07c: mov qword ptr [r14 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9304;

    // 0x14101a083: mov qword ptr [r14 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9296;

    // 0x14101a0b6: mov edx, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x14101a0cb: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t826;
    *(uint8_t*)0x7fff001fee0e = t827;
    *(uint8_t*)0x7fff001fee0d = t828;
    *(uint8_t*)0x7fff001fee0c = t829;
    *(uint8_t*)0x7fff001fee0b = t830;
    *(uint8_t*)0x7fff001fee0a = t831;
    *(uint8_t*)0x7fff001fee09 = t832;
    *(uint64_t*)0x7fff001fee08 = v9346;

    // 0x14101a0cf: sub eax, r8d
    *(bytes<0>*)<sym> = t833;

    // 0x14101a0d6: add eax, r8d
    *(bytes<0>*)<sym> = t834;

    // 0x14101a0de: sub ecx, eax
    *(bytes<0>*)<sym> = t835;

    // 0x14101a0e0: movzx edx, dl
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x14101a0e5: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14101a0f2: mov edi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t702;

    // 0x14101a10b: sub r8d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x14101a118: mov dword ptr [rbp - 0x18], r8d
    *(uint8_t*)0x7fff001fee1b = t830;
    *(uint8_t*)0x7fff001fee1a = t831;
    *(uint8_t*)0x7fff001fee19 = t832;
    *(uint32_t*)0x7fff001fee18 = v9420;

    // 0x14101a11c: mov ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t729;

    // 0x14101a127: mov r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t722;

    // 0x14101a12b: and ecx, r10d
    *(bytes<0>*)<sym> = t839;

    // 0x14101a12e: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t840;
    *(uint8_t*)0x7fff001fee2a = t841;
    *(uint8_t*)0x7fff001fee29 = t842;
    *(uint32_t*)0x7fff001fee28 = v9549;

    // 0x14101a131: and r10d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t843;

    // 0x14101a13c: and r13d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x14101a145: mov dword ptr [rbp - 0xc], r13d
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x14101a17b: lea esi, [r8 - 0x279b]
    *(bytes<0>*)<sym> = t845;

    // 0x14101a182: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t846;
    *(uint8_t*)0x7fff001fee16 = t847;
    *(uint8_t*)0x7fff001fee15 = t848;
    *(uint8_t*)0x7fff001fee14 = t849;
    *(uint8_t*)0x7fff001fee13 = t850;
    *(uint8_t*)0x7fff001fee12 = t851;
    *(uint8_t*)0x7fff001fee11 = t852;
    *(uint64_t*)0x7fff001fee10 = v9660;

    // 0x14101a18d: sub r8d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x14101a193: mov dword ptr [rbp - 0x60], r15d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14101a19b: add r8d, eax
    *(bytes<0>*)<sym> = t854;

    // 0x14101a1c3: sub edi, r9d
    *(bytes<0>*)<sym> = t855;

    // 0x14101a1c9: add edi, r9d
    *(bytes<0>*)<sym> = t856;

    // 0x14101a1cc: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t857;
    *(uint8_t*)0x7fff001fedbe = t858;
    *(uint8_t*)0x7fff001fedbd = t859;
    *(uint8_t*)0x7fff001fedbc = t860;
    *(uint8_t*)0x7fff001fedbb = t861;
    *(uint8_t*)0x7fff001fedba = t862;
    *(uint8_t*)0x7fff001fedb9 = t863;
    *(uint64_t*)0x7fff001fedb8 = v9762;

    // 0x14101a1d6: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x6d;
    *(uint8_t*)0x7fff001fedce = 0x9c;
    *(uint8_t*)0x7fff001fedcd = 0x29;
    *(uint8_t*)0x7fff001fedcc = 0xb;
    *(uint8_t*)0x7fff001fedcb = 0xd0;
    *(uint8_t*)0x7fff001fedca = 0x73;
    *(uint8_t*)0x7fff001fedc9 = 0x54;
    *(uint64_t*)0x7fff001fedc8 = v9715;

    // 0x14101a1dd: sub edx, r8d
    *(bytes<0>*)<sym> = t864;

    // 0x14101a1e9: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14101a1ec: mov ebx, r13d
    *(bytes<0>*)<sym> = t865;

    // 0x14101a1ef: sub ebx, r8d
    *(bytes<0>*)<sym> = t866;

    // 0x14101a200: sub r14d, r9d
    *(bytes<0>*)<sym> = t867;

    // 0x14101a207: mov edi, r13d
    *(bytes<0>*)<sym> = t865;

    // 0x14101a20a: shr edi, 0x10
    *(bytes<0>*)<sym> = t868;

    // 0x14101a20d: sub edi, r9d
    *(bytes<0>*)<sym> = t869;

    // 0x14101a223: sub r15d, eax
    *(bytes<0>*)<sym> = t870;

    // 0x14101a22d: mov word ptr [r12 + 0x198], r15w
    *(uint8_t*)0x7fff001fefd9 = t832;
    *(uint16_t*)0x7fff001fefd8 = t871;

    // 0x14101a23a: mov r15d, edx
    *(bytes<0>*)<sym> = t872;

    // 0x14101a23d: shr r15d, 0x10
    *(bytes<0>*)<sym> = t873;

    // 0x14101a247: sub eax, r15d
    *(bytes<0>*)<sym> = t874;

    // 0x14101a257: sub r15d, eax
    *(bytes<0>*)<sym> = t875;

    // 0x14101a267: sub eax, r15d
    *(bytes<0>*)<sym> = t876;

    // 0x14101a276: sub r15d, eax
    *(bytes<0>*)<sym> = t877;

    // 0x14101a280: mov word ptr [r12 + 0x19a], r15w
    *(uint8_t*)0x7fff001fefdb = t878;
    *(uint8_t*)0x7fff001fefda = t879;
    *(uint16_t*)0x7fff001fefda = t880;

    // 0x14101a2a5: sub r11d, edx
    *(bytes<0>*)<sym> = t881;

    // 0x14101a2ac: add r11d, edx
    *(bytes<0>*)<sym> = t882;

    // 0x14101a2af: mov eax, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t677;

    // 0x14101a2b2: and eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t883;

    // 0x14101a2b5: mov ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t667;

    // 0x14101a2b8: and ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x14101a2ba: or ecx, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t885;

    // 0x14101a2c7: sub eax, r11d
    *(bytes<0>*)<sym> = t886;

    // 0x14101a2d5: sub eax, ecx
    *(bytes<0>*)<sym> = t887;

    // 0x14101a2fc: sub r11d, eax
    *(bytes<0>*)<sym> = t888;

    // 0x14101a306: mov dword ptr [r12 + 0x19c], r11d
    *(uint8_t*)0x7fff001fefdf = t889;
    *(uint8_t*)0x7fff001fefde = t890;
    *(uint8_t*)0x7fff001fefdd = t891;
    *(uint8_t*)0x7fff001fefdc = t892;
    *(uint32_t*)0x7fff001fefdc = v10104;

    // 0x14101a32f: mov word ptr [r12 + 0x1a0], ax
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint8_t*)0x7fff001fefe0 = 0x12;
    *(uint16_t*)0x7fff001fefe0 = 0x7412;

    // 0x14101a356: mov word ptr [r12 + 0x1a2], ax
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0xd5;
    *(uint16_t*)0x7fff001fefe2 = 0x4ed5;

    // 0x14101a37f: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0xfb;
    *(uint8_t*)0x7fff001fefe6 = 0xae;
    *(uint8_t*)0x7fff001fefe5 = 0x12;
    *(uint8_t*)0x7fff001fefe4 = 0x8f;
    *(uint32_t*)0x7fff001fefe4 = 0xfbae128f;

    // 0x14101a3a5: mov word ptr [r12 + 0x1a8], ax
    *(uint8_t*)0x7fff001fefe9 = 0xa3;
    *(uint8_t*)0x7fff001fefe8 = 0x46;
    *(uint16_t*)0x7fff001fefe8 = 0xa346;

    // 0x14101a3c7: mov word ptr [r12 + 0x1aa], ax
    *(uint8_t*)0x7fff001fefeb = 0x27;
    *(uint8_t*)0x7fff001fefea = 0x9b;
    *(uint16_t*)0x7fff001fefea = 0x279b;

    // 0x14101a3d9: sub eax, edx
    *(bytes<0>*)<sym> = t893;

    // 0x14101a3e1: mov dword ptr [r12 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = t861;
    *(uint8_t*)0x7fff001fefee = t862;
    *(uint8_t*)0x7fff001fefed = t863;
    *(uint8_t*)0x7fff001fefec = t894;
    *(uint32_t*)0x7fff001fefec = v9761;

    // 0x14101a3f0: mov word ptr [r12 + 0x1b0], bx
    *(uint8_t*)0x7fff001feff1 = t895;
    *(uint8_t*)0x7fff001feff0 = t896;
    *(uint16_t*)0x7fff001feff0 = t897;

    // 0x14101a3fc: add edi, r9d
    *(bytes<0>*)<sym> = t898;

    // 0x14101a3ff: mov word ptr [r12 + 0x1b2], di
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint16_t*)0x7fff001feff2 = t901;

    // 0x14101a414: sub r13d, eax
    *(bytes<0>*)<sym> = t902;

    // 0x14101a41e: mov dword ptr [r12 + 0x1b4], r13d
    *(uint8_t*)0x7fff001feff7 = 0x6d;
    *(uint8_t*)0x7fff001feff6 = 0x9c;
    *(uint8_t*)0x7fff001feff5 = 0x29;
    *(uint8_t*)0x7fff001feff4 = 0xb;
    *(uint32_t*)0x7fff001feff4 = 0x6d9c290b;

    // 0x140473da3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x140473da8;

    // 0x140473db0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x140473db4;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t903;
    *(uint8_t*)0xe19d4d24663fccee = t903;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t904;
    *(uint8_t*)0xe19d4d24663fccee = t904;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t905;
    *(uint8_t*)0xe19d4d24663fccee = t905;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t906;
    *(uint8_t*)0xe19d4d24663fccee = t906;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t907;
    *(uint8_t*)0xe19d4d24663fccee = t907;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t908;
    *(uint8_t*)0xe19d4d24663fccee = t908;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t909;
    *(uint8_t*)0xe19d4d24663fccee = t909;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t910;
    *(uint8_t*)0xe19d4d24663fccee = t910;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t911;
    *(uint8_t*)0xe19d4d24663fccee = t911;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t912;
    *(uint8_t*)0xe19d4d24663fccee = t912;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t913;
    *(uint8_t*)0xe19d4d24663fccee = t913;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t914;
    *(uint8_t*)0xe19d4d24663fccee = t914;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t915;
    *(uint8_t*)0xe19d4d24663fccee = t915;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t916;
    *(uint8_t*)0xe19d4d24663fccee = t916;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t917;
    *(uint8_t*)0xe19d4d24663fccee = t917;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t918;
    *(uint8_t*)0xe19d4d24663fccee = t918;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t919;
    *(uint8_t*)0xe19d4d24663fccee = t919;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t920;
    *(uint8_t*)0xe19d4d24663fccee = t920;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t921;
    *(uint8_t*)0xe19d4d24663fccee = t921;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t922;
    *(uint8_t*)0xe19d4d24663fccee = t922;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t923;
    *(uint8_t*)0xe19d4d24663fccee = t923;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t924;
    *(uint8_t*)0xe19d4d24663fccee = t924;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t925;
    *(uint8_t*)0xe19d4d24663fccee = t925;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t926;
    *(uint8_t*)0xe19d4d24663fccee = t926;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t927;
    *(uint8_t*)0xe19d4d24663fccee = t927;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t928;
    *(uint8_t*)0xe19d4d24663fccee = t928;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t929;
    *(uint8_t*)0xe19d4d24663fccee = t929;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t930;
    *(uint8_t*)0xe19d4d24663fccee = t930;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t931;
    *(uint8_t*)0xe19d4d24663fccee = t931;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t932;
    *(uint8_t*)0xe19d4d24663fccee = t932;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t933;
    *(uint8_t*)0xe19d4d24663fccee = t933;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t934;
    *(uint8_t*)0xe19d4d24663fccee = t934;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t935;
    *(uint8_t*)0xe19d4d24663fccee = t935;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t936;
    *(uint8_t*)0xe19d4d24663fccee = t936;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t937;
    *(uint8_t*)0xe19d4d24663fccee = t937;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t938;
    *(uint8_t*)0xe19d4d24663fccee = t938;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t939;
    *(uint8_t*)0xe19d4d24663fccee = t939;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t940;
    *(uint8_t*)0xe19d4d24663fccee = t940;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t941;
    *(uint8_t*)0xe19d4d24663fccee = t941;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t942;
    *(uint8_t*)0xe19d4d24663fccee = t942;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t943;
    *(uint8_t*)0xe19d4d24663fccee = t943;
```

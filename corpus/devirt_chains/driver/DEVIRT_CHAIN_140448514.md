# Devirtualized pseudocode — chain driver_140448514

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140448514` |
| seed | `0x5745d982f71f3e53` |
| insns_emulated | `3830` |
| expected_insns | `1171` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922fc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1086 |
| raw mem_writes | 6480 |
| stmts after lifting | 2456 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 725 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x14017994c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922fca
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2820 + v2839)
    t3 = (v2841 - v2811)
    t4 = (v2820 + v3342)
    t5 = (v3344 - v2811)
    t6 = (v3352 - v3239)
    t7 = (v3239 + v2805)
    t8 = (v3372 + v2811)
    t9 = (v3380 + v3368)
   t10 = (v5037 ^ v5033)
   t11 = (v5039 * v5033)
   t12 = (v5050 >> 0x3c)
   t13 = (v5059 >> 0x20)
   t14 = (v5061 >> (zext<64>(extract<7:0>(v5052)) & 0x3f))
   t15 = (v5068 ^ v5046)
   t16 = (v5083 * v5033)
   t17 = (v5096 ^ v5094)
   t18 = (v5100 * v5094)
   t19 = (v5111 >> 0x3c)
   t20 = (v5120 >> 0x20)
   t21 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t22 = (v5129 ^ v5107)
   t23 = (v5035 ^ v5145)
   t24 = (v5147 * v5145)
   t25 = (v5158 >> 0x3c)
   t26 = (v5167 >> 0x20)
   t27 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t28 = (v5143 * v5094)
   t29 = (v5176 ^ v5154)
   t30 = (v5187 * v5145)
   t31 = (v5194 ^ v5090)
   t32 = (v5207 ^ v5205)
   t33 = (v5209 * v5205)
   t34 = (v5220 >> 0x3c)
   t35 = (v5229 >> 0x20)
   t36 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t37 = (v5245 ^ v5198)
   t38 = (v5238 ^ v5216)
   t39 = (v5254 * v5205)
   t40 = (v5261 ^ v5090)
   t41 = (v5272 ^ v5265)
   t42 = (v5183 ^ v5090)
   t43 = (v5299 + v5281)
   t44 = (v5274 | v5247)
   t45 = concat(0x0, ((v5321 == 1) ? 0x1 : 0x0))
   t46 = (v5361 ^ v5359)
   t47 = (v5363 * v5359)
   t48 = (v5374 >> 0x3c)
   t49 = (v5383 >> 0x20)
   t50 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
   t51 = (v5392 ^ v5370)
   t52 = (v5414 * v5359)
   t53 = (v5421 ^ v5090)
   t54 = concat(0x0, ((v5447 == 1) ? 0x1 : 0x0))
   t55 = (v5455 ^ v5453)
   t56 = (v5457 * v5453)
   t57 = (v5468 >> 0x3c)
   t58 = (v5477 >> 0x20)
   t59 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t60 = zext<?>(v5493)
   t61 = (v5486 ^ v5464)
   t62 = (v5514 * v5453)
   t63 = (v5527 ^ v5525)
   t64 = (v5529 * v5525)
   t65 = (v5540 >> 0x3c)
   t66 = (v5549 >> 0x20)
   t67 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t68 = (v5558 ^ v5536)
   t69 = (v5565 * v5525)
   t70 = (v5572 ^ v5521)
   t71 = (v5583 ^ v5576)
   t72 = (v5594 ^ v5592)
   t73 = (v5596 * v5592)
   t74 = (v5607 >> 0x3c)
   t75 = (v5616 >> 0x20)
   t76 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t77 = (v5625 ^ v5603)
   t78 = (v5632 * v5592)
   t79 = (v5301 * v5501)
   t80 = (v5684 - v5643)
   t81 = (v5639 ^ v5521)
   t82 = (v5705 ^ v5698)
   t83 = concat(0x0, ((v5719 == 1) ? 0x1 : 0x0))
   t84 = (v5732 ^ v5730)
   t85 = (v5734 * v5730)
   t86 = (v5745 >> 0x3c)
   t87 = (v5754 >> 0x20)
   t88 = (v5756 >> (zext<64>(extract<7:0>(v5747)) & 0x3f))
   t89 = (v5763 ^ v5741)
   t90 = (v5770 * v5730)
   t91 = (v5777 ^ v5521)
   t92 = (v5788 ^ v5781)
   t93 = (v5790 | v5585)
   t94 = (v5714 | v5797)
   t95 = concat(0x0, ((v5827 == 0) ? 0x1 : 0x0))
   t96 = zext<?>(v5831)
   t97 = (v5917 - v5924)
   t98 = (v5940 + v5932)
   t99 = (v5966 ^ v5962)
  t100 = (v5968 * v5962)
  t101 = (v5979 >> 0x3c)
  t102 = (v5988 >> 0x20)
  t103 = (v5990 >> (zext<64>(extract<7:0>(v5981)) & 0x3f))
  t104 = (v5997 ^ v5975)
  t105 = (v6013 ^ v6011)
  t106 = (v6015 * v6011)
  t107 = (v6026 >> 0x3c)
  t108 = (v6035 >> 0x20)
  t109 = (v6037 >> (zext<64>(extract<7:0>(v6028)) & 0x3f))
  t110 = (v6004 * v5962)
  t111 = (v6044 ^ v6022)
  t112 = (v6055 * v6011)
  t113 = (v6062 ^ v6051)
  t114 = (v6075 ^ v6073)
  t115 = (v6077 * v6073)
  t116 = (v6088 >> 0x3c)
  t117 = (v6097 >> 0x20)
  t118 = (v6099 >> (zext<64>(extract<7:0>(v6090)) & 0x3f))
  t119 = (v6113 ^ v6066)
  t120 = (v6106 ^ v6084)
  t121 = (v6122 * v6073)
  t122 = (v6129 ^ v6051)
  t123 = (v6140 ^ v6133)
  t124 = (v6160 - v5954)
  t125 = (v6142 | v6115)
  t126 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
  t127 = (v6205 ^ v6203)
  t128 = (v6209 * v6203)
  t129 = (v6220 >> 0x3c)
  t130 = (v6229 >> 0x20)
  t131 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t132 = (v6238 ^ v6216)
  t133 = (v6245 * v6203)
  t134 = (v6252 ^ v6051)
  t135 = (v6263 ^ v6256)
  t136 = concat(0x0, ((v6277 == 1) ? 0x1 : 0x0))
  t137 = (v6296 ^ v6294)
  t138 = (v6298 * v6294)
  t139 = (v6309 >> 0x3c)
  t140 = (v6318 >> 0x20)
  t141 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t142 = (v6327 ^ v6305)
  t143 = (v6356 * v6294)
  t144 = (v6363 ^ v6051)
  t145 = (v6367 - v5954)
  t146 = (v6390 + v6382)
  t147 = (v6612 - v6604)
  t148 = (v6812 - v5954)
  t149 = (v6846 + v6838)
  t150 = (v6604 + v4430)
  t151 = (v6872 + v6864)
  t152 = (v6972 >> 0x2e)
  t153 = (v6945 * v5494)
  t154 = (v6985 - v6981)
  t155 = (v7003 - v6995)
  t156 = (v7005 + v6987)
  t157 = (v7021 - v6995)
  t158 = (v6974 + v7023)
  t159 = (v7052 - v6981)
  t160 = (v7076 + v7068)
  t161 = (v7103 >> 0x14)
  t162 = (v7105 + v7023)
  t163 = (v6995 + v6981)
  t164 = (v7222 + v7214)
  t165 = (v7266 - v7268)
  t166 = concat(extract<63:8>(v6981), 0x1)
  t167 = concat(extract<63:8>(v7247), ((v7312 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v7247), (((v7312 == 0) ? 0x1 : 0x0) | 0x1))
  t169 = concat(extract<63:8>(v7247), ((((v7312 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f))
  t170 = zext<?>(v7358)
  t171 = zext<?>(v7372)
  t172 = (v7391 * v7270)
  t173 = (v7398 + v7268)
  t174 = (v7410 * v7412)
  t175 = zext<?>(v7474)
  t176 = zext<?>(v7479)
  t177 = zext<?>(v7487)
  t178 = zext<?>(v7492)
  t179 = zext<?>(v7503)
  t180 = zext<?>(v7506)
  t181 = zext<?>(v7514)
  t182 = zext<?>(v7517)
  t183 = zext<?>(v7532)
  t184 = zext<?>(v7542)
  t185 = (v7550 >> 0x1f)
  t186 = zext<?>(v7559)
  t187 = zext<?>(v7562)
  t188 = (v7579 >> 0x1f)
  t189 = zext<?>(v7588)
  t190 = zext<?>(v7591)
  t191 = zext<?>(v7606)
  t192 = zext<?>(v7609)
  t193 = zext<?>(v7617)
  t194 = zext<?>(v7622)
  t195 = concat(0x0, (((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0))
  t197 = (v7472 >> 0x3e)
  t198 = (v7681 >> 0x3e)
  t199 = zext<?>(v7690)
  t200 = concat(extract<63:8>(v7674), (extract<7:0>(v7674) | extract<7:0>(v7683)))
  t201 = concat(extract<63:8>(v7691), (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683))))
  t202 = zext<?>(v7708)
  t203 = zext<?>(v7717)
  t204 = zext<?>(v7724)
  t205 = (v7718 << 0x1f)
  t206 = (v7732 | v7543)
  t207 = zext<?>(v7746)
  t208 = zext<?>(v7749)
  t209 = concat(0x7fffff, (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7767)
  t211 = concat(extract<63:8>(v7768), ((v7781 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, ((((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)))
  t213 = concat(0x0, (((((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, ((((((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683)))))
  t215 = concat(extract<63:8>(v7750), (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7817)
  t217 = zext<?>(v7826)
  t218 = concat(extract<63:8>(v7725), ((v7840 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0)))
  t220 = concat(extract<63:8>(v7750), ((((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0) | ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0))))
  t221 = concat(0x0, (((((((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683)))) - ((((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0) | ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0)))))
  t222 = zext<?>(v7867)
  t223 = (v7868 << 0x3e)
  t224 = (v7739 & v7877)
  t225 = (v7879 | v7870)
  t226 = (v7893 - v7886)
  t227 = concat(0x0, (((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7939)
  t229 = (v7940 << 0x1f)
  t230 = (v7950 | v7543)
  t231 = zext<?>(v7966)
  t232 = zext<?>(v7974)
  t233 = zext<?>(v7983)
  t234 = concat(0x7fffff, (((~(v7993) & ~(v7997)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v8001)
  t236 = concat(extract<63:8>(v8002), ((v8015 == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, ((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) & ((v8015 == 1) ? 0x1 : 0x0)))
  t238 = concat(0x0, (((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) & ((v8015 == 1) ? 0x1 : 0x0)) | (((~(v7993) & ~(v7997)) == 1) ? 0x1 : 0x0)))
  t239 = concat(0x0, ((((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) & ((v8015 == 1) ? 0x1 : 0x0)) | (((~(v7993) & ~(v7997)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683)))))
  t240 = concat(0x7fff001ff0, (((~(v8043) & ~(v8047)) == 1) ? 0x1 : 0x0))
  t241 = concat(0x7fff001ff0, ((((~(v8043) & ~(v8047)) == 1) ? 0x1 : 0x0) | ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0))))
  t242 = (v7957 & v7877)
  t243 = concat(0x0, (((((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) & ((v8015 == 1) ? 0x1 : 0x0)) | (((~(v7993) & ~(v7997)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683)))) - ((((~(v8043) & ~(v8047)) == 1) ? 0x1 : 0x0) | ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0)))))
  t244 = zext<?>(v8139)
  t245 = (v8140 << 0x3e)
  t246 = (v8123 | v8142)
  t247 = (v8167 - v8149)
  t248 = (v8169 * v8160)
  t249 = (v8177 + v8149)
  t250 = (v8149 - v7886)
  t251 = (v8199 + v7886)
  t252 = (v8191 - v8199)
  t253 = (v8211 - v8199)
  t254 = (v8308 * v8310)
  t255 = (v8316 * v8312)
  t256 = (v8318 + v8306)
  t257 = (v8340 * v8312)
  t258 = (v8342 + v8332)
  t259 = (v8390 - v8388)
  t260 = concat(0x0, ((v8413 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v8417)
  t262 = zext<?>(v8420)
  t263 = zext<?>(v8446)
  t264 = (v8483 - v8481)
  t265 = (v8532 - v8534)
  t266 = (v8548 - v8534)
  t267 = (v8568 + v8566)
  t268 = (v8534 + v4430)
  t269 = (v8598 + v8590)
  t270 = (v8627 * v8310)
  t271 = (v8633 * v8310)
  t272 = (v8639 + v8635)
  t273 = (v8661 + v8653)
  t274 = (v8683 + v8675)
  t275 = (v8705 + v8697)
  t276 = (v8629 + v3416)
  t277 = (v8759 + v8751)
  t278 = (v8761 + v8051)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2805)
  t364 = extract<55:48>(v2805)
  t365 = extract<47:40>(v2805)
  t366 = extract<39:32>(v2805)
  t367 = extract<31:24>(v2805)
  t368 = extract<23:16>(v2805)
  t369 = extract<15:8>(v2805)
  t370 = extract<63:56>(v3388)
  t371 = extract<55:48>(v3388)
  t372 = extract<47:40>(v3388)
  t373 = extract<39:32>(v3388)
  t374 = extract<31:24>(v3388)
  t375 = extract<23:16>(v3388)
  t376 = extract<15:8>(v3388)
  t377 = extract<63:56>(v4443)
  t378 = extract<55:48>(v4443)
  t379 = extract<47:40>(v4443)
  t380 = extract<39:32>(v4443)
  t381 = extract<31:24>(v4443)
  t382 = extract<23:16>(v4443)
  t383 = extract<15:8>(v4443)
  t384 = extract<63:56>(v4456)
  t385 = extract<55:48>(v4456)
  t386 = extract<47:40>(v4456)
  t387 = extract<39:32>(v4456)
  t388 = extract<31:24>(v4456)
  t389 = extract<23:16>(v4456)
  t390 = extract<15:8>(v4456)
  t391 = extract<63:56>(v4469)
  t392 = extract<55:48>(v4469)
  t393 = extract<47:40>(v4469)
  t394 = extract<39:32>(v4469)
  t395 = extract<31:24>(v4469)
  t396 = extract<23:16>(v4469)
  t397 = extract<15:8>(v4469)
  t398 = extract<63:56>(v4482)
  t399 = extract<55:48>(v4482)
  t400 = extract<47:40>(v4482)
  t401 = extract<39:32>(v4482)
  t402 = extract<31:24>(v4482)
  t403 = extract<23:16>(v4482)
  t404 = extract<15:8>(v4482)
  t405 = extract<63:56>(v4497)
  t406 = extract<55:48>(v4497)
  t407 = extract<47:40>(v4497)
  t408 = extract<39:32>(v4497)
  t409 = extract<31:24>(v4497)
  t410 = extract<23:16>(v4497)
  t411 = extract<15:8>(v4497)
  t412 = extract<63:56>(v4510)
  t413 = extract<55:48>(v4510)
  t414 = extract<47:40>(v4510)
  t415 = extract<39:32>(v4510)
  t416 = extract<31:24>(v4510)
  t417 = extract<23:16>(v4510)
  t418 = extract<15:8>(v4510)
  t419 = extract<63:56>(v4523)
  t420 = extract<55:48>(v4523)
  t421 = extract<47:40>(v4523)
  t422 = extract<39:32>(v4523)
  t423 = extract<31:24>(v4523)
  t424 = extract<23:16>(v4523)
  t425 = extract<15:8>(v4523)
  t426 = extract<63:56>(v4495)
  t427 = extract<55:48>(v4495)
  t428 = extract<47:40>(v4495)
  t429 = extract<39:32>(v4495)
  t430 = extract<31:24>(v4495)
  t431 = extract<23:16>(v4495)
  t432 = extract<15:8>(v4495)
  t433 = extract<63:56>(v5281)
  t434 = extract<55:48>(v5281)
  t435 = extract<47:40>(v5281)
  t436 = extract<39:32>(v5281)
  t437 = extract<31:24>(v5281)
  t438 = extract<23:16>(v5281)
  t439 = extract<15:8>(v5281)
  t440 = extract<63:56>(v5327)
  t441 = extract<55:48>(v5327)
  t442 = extract<47:40>(v5327)
  t443 = extract<39:32>(v5327)
  t444 = extract<31:24>(v5327)
  t445 = extract<23:16>(v5327)
  t446 = extract<15:8>(v5327)
  t447 = extract<63:56>(v5344)
  t448 = extract<55:48>(v5344)
  t449 = extract<47:40>(v5344)
  t450 = extract<39:32>(v5344)
  t451 = extract<31:24>(v5344)
  t452 = extract<23:16>(v5344)
  t453 = extract<15:8>(v5344)
  t454 = (v5425 - v5432)
  t455 = (extract<31:0>(v5451) & extract<31:0>(v5357))
  t456 = extract<63:56>(v5494)
  t457 = extract<55:48>(v5494)
  t458 = extract<47:40>(v5494)
  t459 = extract<39:32>(v5494)
  t460 = extract<31:24>(v5493)
  t461 = extract<23:16>(v5493)
  t462 = extract<15:8>(v5493)
  t463 = extract<31:0>(v5721)
  t464 = extract<63:56>(v5797)
  t465 = extract<55:48>(v5797)
  t466 = extract<47:40>(v5797)
  t467 = extract<39:32>(v5797)
  t468 = extract<31:24>(v5797)
  t469 = extract<23:16>(v5797)
  t470 = extract<15:8>(v5797)
  t471 = (extract<31:0>(v5829) & 0x1)
  t472 = extract<63:56>(v6272)
  t473 = extract<55:48>(v6272)
  t474 = extract<47:40>(v6272)
  t475 = extract<39:32>(v6272)
  t476 = extract<31:24>(v6272)
  t477 = extract<23:16>(v6272)
  t478 = extract<15:8>(v6272)
  t479 = extract<63:56>(v6899)
  t480 = extract<55:48>(v6899)
  t481 = extract<47:40>(v6899)
  t482 = extract<39:32>(v6899)
  t483 = extract<31:24>(v6899)
  t484 = extract<23:16>(v6899)
  t485 = extract<15:8>(v6899)
  t486 = extract<63:56>(v7247)
  t487 = extract<55:48>(v7247)
  t488 = extract<47:40>(v7247)
  t489 = extract<39:32>(v7247)
  t490 = extract<31:24>(v7247)
  t491 = extract<23:16>(v7247)
  t492 = extract<15:8>(v7247)
  t493 = extract<63:56>((v6272 | v6187))
  t494 = extract<55:48>((v6272 | v6187))
  t495 = extract<47:40>((v6272 | v6187))
  t496 = extract<39:32>((v6272 | v6187))
  t497 = extract<31:24>((v6272 | v6187))
  t498 = extract<23:16>((v6272 | v6187))
  t499 = extract<15:8>((v6272 | v6187))
  t500 = (v6272 | v6187)
  t501 = ((((v7312 == 0) ? 0x1 : 0x0) | 0x1) & 0x7f)
  t502 = zext<?>(v7357)
  t503 = extract<63:56>(v7359)
  t504 = extract<55:48>(v7359)
  t505 = extract<47:40>(v7359)
  t506 = extract<39:32>(v7359)
  t507 = extract<31:24>(v7358)
  t508 = extract<23:16>(v7358)
  t509 = extract<15:8>(v7358)
  t510 = (0x1 & v7358)
  t511 = extract<63:56>(v7422)
  t512 = extract<55:48>(v7422)
  t513 = extract<47:40>(v7422)
  t514 = extract<39:32>(v7422)
  t515 = extract<31:24>(v7422)
  t516 = extract<23:16>(v7422)
  t517 = extract<15:8>(v7422)
  t518 = extract<31:0>(v7472)
  t519 = (v7474 | extract<31:0>(v7477))
  t520 = extract<31:0>((v6970 + v7477))
  t521 = (v7487 - v7479)
  t522 = extract<31:0>(v7477)
  t523 = (v7503 & 0x7fffffff)
  t524 = (v7514 & 0x7fffffff)
  t525 = extract<31:24>(v7517)
  t526 = extract<23:16>(v7517)
  t527 = extract<15:8>(v7517)
  t528 = (v7487 & 0x7fffffff)
  t529 = (v7492 & 0x7fffffff)
  t530 = extract<31:0>(v7552)
  t531 = (v7559 & 0x7fffffff)
  t532 = extract<31:24>(v7562)
  t533 = extract<23:16>(v7562)
  t534 = extract<15:8>(v7562)
  t535 = extract<7:0>(v7562)
  t536 = extract<31:0>(v7581)
  t537 = (v7588 & 0x7fffffff)
  t538 = extract<31:24>(v7591)
  t539 = extract<23:16>(v7591)
  t540 = extract<15:8>(v7591)
  t541 = (v7606 | extract<31:0>(v7552))
  t542 = extract<31:0>((v7581 + v7552))
  t543 = (v7617 - v7609)
  t544 = extract<31:24>(v7532)
  t545 = extract<23:16>(v7532)
  t546 = extract<15:8>(v7532)
  t547 = (v7506 - v7532)
  t548 = (v7542 - v7532)
  t549 = extract<31:0>((v7674 + v7683))
  t550 = (v7622 - extract<31:0>(v7672))
  t551 = extract<31:0>((v7709 + v7655))
  t552 = (v7717 & 0x7fffffff)
  t553 = extract<31:0>((v7655 + v7618))
  t554 = (v7746 & 0x7fffffff)
  t555 = (v7562 - v7749)
  t556 = (extract<31:0>(v7581) + extract<31:0>(v7655))
  t557 = (v7767 & 0x7fffffff)
  t558 = (v7724 - v7749)
  t559 = (v7609 + extract<31:0>(v7672))
  t560 = -(v7817)
  t561 = (v7826 & 0x7fffffff)
  t562 = (((((((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683)))) - ((((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0) | ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0))))
  t563 = zext<?>(v7866)
  t564 = extract<63:56>(v7905)
  t565 = extract<55:48>(v7905)
  t566 = extract<47:40>(v7905)
  t567 = extract<39:32>(v7905)
  t568 = extract<31:24>(v7905)
  t569 = extract<23:16>(v7905)
  t570 = extract<15:8>(v7905)
  t571 = (v7517 - v7532)
  t572 = (v7708 + extract<31:0>(v7937))
  t573 = (v7939 & 0x7fffffff)
  t574 = (v7617 + extract<31:0>(v7937))
  t575 = (v7974 & 0x7fffffff)
  t576 = (v7591 - v7983)
  t577 = (extract<31:0>(v7552) + extract<31:0>(v7937))
  t578 = (v8001 & 0x7fffffff)
  t579 = (v7966 - v7983)
  t580 = extract<63:56>(v8051)
  t581 = extract<55:48>(v8051)
  t582 = extract<47:40>(v8051)
  t583 = extract<39:32>(v8051)
  t584 = extract<31:24>(v8051)
  t585 = extract<23:16>(v8051)
  t586 = extract<15:8>(v8051)
  t587 = extract<63:56>(v8064)
  t588 = extract<55:48>(v8064)
  t589 = extract<47:40>(v8064)
  t590 = extract<39:32>(v8064)
  t591 = extract<31:24>(v8064)
  t592 = extract<23:16>(v8064)
  t593 = extract<15:8>(v8064)
  t594 = extract<63:56>(v7402)
  t595 = extract<55:48>(v7402)
  t596 = extract<47:40>(v7402)
  t597 = extract<39:32>(v7402)
  t598 = extract<31:24>(v7402)
  t599 = extract<23:16>(v7402)
  t600 = extract<15:8>(v7402)
  t601 = extract<63:56>(v8088)
  t602 = extract<55:48>(v8088)
  t603 = extract<47:40>(v8088)
  t604 = extract<39:32>(v8088)
  t605 = extract<31:24>(v8088)
  t606 = extract<23:16>(v8088)
  t607 = extract<15:8>(v8088)
  t608 = (((((((~(v7931) & ~(v7935)) == 1) ? 0x1 : 0x0) & ((v8015 == 1) ? 0x1 : 0x0)) | (((~(v7993) & ~(v7997)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7674 + v7683)) - (extract<7:0>(v7674) | extract<7:0>(v7683)))) - ((((~(v8043) & ~(v8047)) == 1) ? 0x1 : 0x0) | ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7840 == 1) ? 0x1 : 0x0))))
  t609 = zext<?>(v8138)
  t610 = extract<63:56>(v8249)
  t611 = extract<55:48>(v8249)
  t612 = extract<47:40>(v8249)
  t613 = extract<39:32>(v8249)
  t614 = extract<31:24>(v8249)
  t615 = extract<23:16>(v8249)
  t616 = extract<15:8>(v8249)
  t617 = extract<63:56>(v8358)
  t618 = extract<55:48>(v8358)
  t619 = extract<47:40>(v8358)
  t620 = extract<39:32>(v8358)
  t621 = extract<31:24>(v8358)
  t622 = extract<23:16>(v8358)
  t623 = extract<15:8>(v8358)
  t624 = extract<63:56>(v8189)
  t625 = extract<55:48>(v8189)
  t626 = extract<47:40>(v8189)
  t627 = extract<39:32>(v8189)
  t628 = extract<31:24>(v8189)
  t629 = extract<23:16>(v8189)
  t630 = extract<15:8>(v8189)
  t631 = (v8417 & extract<31:0>(v8415))
  t632 = (0x1 | v8420)
  t633 = extract<63:56>(v8513)
  t634 = extract<55:48>(v8513)
  t635 = extract<47:40>(v8513)
  t636 = extract<39:32>(v8513)
  t637 = extract<31:24>(v8513)
  t638 = extract<23:16>(v8513)
  t639 = extract<15:8>(v8513)
  t640 = extract<63:56>(v8608)
  t641 = extract<55:48>(v8608)
  t642 = extract<47:40>(v8608)
  t643 = extract<39:32>(v8608)
  t644 = extract<31:24>(v8608)
  t645 = extract<23:16>(v8608)
  t646 = extract<15:8>(v8608)
  t647 = extract<7:0>(v8835)
  t648 = (0x2 * extract<7:0>(v8835))
  t649 = (0x3 * extract<7:0>(v8835))
  t650 = (0x4 * extract<7:0>(v8835))
  t651 = (0x5 * extract<7:0>(v8835))
  t652 = (0x6 * extract<7:0>(v8835))
  t653 = (0x7 * extract<7:0>(v8835))
  t654 = (0x8 * extract<7:0>(v8835))
  t655 = (0x9 * extract<7:0>(v8835))
  t656 = (0xa * extract<7:0>(v8835))
  t657 = (0xb * extract<7:0>(v8835))
  t658 = (0xc * extract<7:0>(v8835))
  t659 = (0xd * extract<7:0>(v8835))
  t660 = (0xe * extract<7:0>(v8835))
  t661 = (0xf * extract<7:0>(v8835))
  t662 = (0x10 * extract<7:0>(v8835))
  t663 = (0x11 * extract<7:0>(v8835))
  t664 = (0x12 * extract<7:0>(v8835))
  t665 = (0x13 * extract<7:0>(v8835))
  t666 = (0x14 * extract<7:0>(v8835))
  t667 = (0x15 * extract<7:0>(v8835))
  t668 = (0x16 * extract<7:0>(v8835))
  t669 = (0x17 * extract<7:0>(v8835))
  t670 = (0x18 * extract<7:0>(v8835))
  t671 = (0x19 * extract<7:0>(v8835))
  t672 = (0x1a * extract<7:0>(v8835))
  t673 = (0x1b * extract<7:0>(v8835))
  t674 = (0x1c * extract<7:0>(v8835))
  t675 = (0x1d * extract<7:0>(v8835))
  t676 = (0x1e * extract<7:0>(v8835))
  t677 = (0x1f * extract<7:0>(v8835))
  t678 = (0x20 * extract<7:0>(v8835))
  t679 = (0x21 * extract<7:0>(v8835))
  t680 = (0x22 * extract<7:0>(v8835))
  t681 = (0x23 * extract<7:0>(v8835))
  t682 = (0x24 * extract<7:0>(v8835))
  t683 = (0x25 * extract<7:0>(v8835))
  t684 = (0x26 * extract<7:0>(v8835))
  t685 = (0x27 * extract<7:0>(v8835))
  t686 = (0x28 * extract<7:0>(v8835))
  t687 = (0x29 * extract<7:0>(v8835))
  t688 = (0x2a * extract<7:0>(v8835))
  t689 = (0x2b * extract<7:0>(v8835))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140075d7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142559cde: mov rbp, rsp
    rbp = v2770;

    // 0x142559ce8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142559cf4: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x142559cfc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142559d1b: sub rax, rbx
    rax = t1;

    // 0x142559d2c: lea r8, [rax + r10]
    r8 = t2;

    // 0x142559d3d: mov rsi, rcx
    rsi = v2843;

    // 0x142559d40: mov r15, rcx
    r15 = v2843;

    // 0x142559d43: xor rsi, rdx
    rsi = v2845;

    // 0x142559d4a: mov rcx, rsi
    rcx = v2858;

    // 0x142559d51: mov rdi, rsi
    rdi = v2858;

    // 0x142559d5b: sub r8, r11
    r8 = t3;

    // 0x142559d65: mov r9, rdi
    r9 = v2902;

    // 0x142559d72: mov rsi, r15
    rsi = v2849;

    // 0x142559d75: mov r13, r15
    r13 = v2849;

    // 0x142559d78: xor rsi, rdx
    rsi = v2908;

    // 0x142559d7f: mov rcx, rsi
    rcx = v2921;

    // 0x142559d86: mov rdi, rsi
    rdi = v2921;

    // 0x142559d8d: shr rdi, cl
    rdi = v2936;

    // 0x142559d9a: mov r15, r9
    r15 = v2906;

    // 0x142559dc5: mov rdi, r13
    rdi = v2912;

    // 0x142559dcc: xor rdi, rsi
    rdi = v3005;

    // 0x142559dd3: mov rcx, rdi
    rcx = v3027;

    // 0x142559dda: mov r9, rdi
    r9 = v3027;

    // 0x142559e29: mov rsi, r13
    rsi = v2912;

    // 0x142559e2c: xor rsi, rdx
    rsi = v3135;

    // 0x142559e33: mov rcx, rsi
    rcx = v3146;

    // 0x142559e3a: mov rdi, rsi
    rdi = v3146;

    // 0x142559e76: imul r8, rdx
    r8 = v2887;

    // 0x142559e7a: mov r9, rdx
    r9 = v3232;

    // 0x142559ea3: mov rsi, rdx
    rsi = v3276;

    // 0x142559eb8: mov r15, rdx
    r15 = v3297;

    // 0x142559eca: mov r13, r14
    r13 = v2807;

    // 0x142559ed7: or rdx, rsi
    rdx = v3320;

    // 0x142559eda: mov r14, rsi
    r14 = v3278;

    // 0x142559ee4: add rax, rcx
    rax = t4;

    // 0x142559ee7: sub rax, r11
    rax = t5;

    // 0x142559eea: sub rax, r8
    rax = t6;

    // 0x142559eed: imul rax, rdx
    rax = v3360;

    // 0x142559ef1: add r8, rbx
    r8 = t7;

    // 0x142559ef4: add r8, r11
    r8 = t8;

    // 0x142559ef7: add r8, rax
    r8 = t9;

    // 0x142559f0e: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142559f20: mov rax, r10
    rax = v3429;

    // 0x142559f33: mov rax, rdi
    rax = v3416;

    // 0x142559f49: imul rsi, r9
    rsi = v3449;

    // 0x142559f4d: mov r8, r9
    r8 = v3243;

    // 0x142559f6e: sub rdx, rdi
    rdx = v3523;

    // 0x142559f82: add rbx, rdi
    rbx = v3510;

    // 0x142559fc6: imul rsi, r8
    rsi = v3599;

    // 0x142559fe5: sub rdx, rdi
    rdx = v3646;

    // 0x142559ffd: add r10, rdi
    r10 = v3665;

    // 0x14255a025: add rdi, rax
    rdi = v3723;

    // 0x14255a04c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14255a05b: sub rcx, rdx
    rcx = v3791;

    // 0x14255a071: add rdi, rdx
    rdi = v3838;

    // 0x14255a078: add rdi, rax
    rdi = v3846;

    // 0x14255a084: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x14255a088: mov rdi, rcx
    rdi = v3879;

    // 0x14255a095: lea rax, [rbx + rbp]
    rax = v2782;

    // 0x14255a0b8: lea rax, [r10 + rbp]
    rax = v2782;

    // 0x14255a0de: mov r13, rdx
    r13 = v4003;

    // 0x14255a0f0: add r13, rax
    r13 = v4016;

    // 0x14255a0fa: mov r9, r11
    r9 = v4039;

    // 0x14255a101: add r9, r13
    r9 = v4031;

    // 0x14255a145: mov rax, r9
    rax = v4052;

    // 0x14255a1d4: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x14255a1ef: mov r10, rsi
    r10 = v4080;

    // 0x14255a1f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4062;

    // 0x14255a203: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x14255a20b: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x14255a217: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x14255a223: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14255a22f: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x14255a23e: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x14255a246: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x14255a255: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x14255a261: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x14255a281: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3388;

    // 0x14255a34a: btr r12, 0x3f
    r12 = v4738;

    // 0x14255a34f: or r12, rax
    r12 = v4886;

    // 0x14255a363: mov r14, qword ptr [rbp - 0x70]
    r14 = v3318;

    // 0x14255a387: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v4936;

    // 0x14255a39f: mov rax, qword ptr [rbp - 0xe0]
    rax = v3416;

    // 0x14255a3bc: mov r15, qword ptr [rbp - 0x58]
    r15 = v3299;

    // 0x14255a3c4: sub rdx, rcx
    rdx = v4993;

    // 0x14255a3d4: lea rsi, [r12 + rcx]
    rsi = v4888;

    // 0x14255a3d8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3340;

    // 0x14255a3ea: mov r9, qword ptr [rbp - 0x28]
    r9 = v4469;

    // 0x14255a3ee: mov r8, r9
    r8 = v5035;

    // 0x14255a3f1: xor r8, rdi
    r8 = t10;

    // 0x14255a3f4: imul r8, rdi
    r8 = t11;

    // 0x14255a3f8: mov rcx, r8
    rcx = v5046;

    // 0x14255a3fb: shr rcx, 0x3c
    rcx = t12;

    // 0x14255a3ff: mov rdx, r8
    rdx = v5046;

    // 0x14255a402: shr rdx, 0x20
    rdx = t13;

    // 0x14255a406: shr rdx, cl
    rdx = t14;

    // 0x14255a409: add rax, rsi
    rax = v5025;

    // 0x14255a40c: xor rdx, r8
    rdx = t15;

    // 0x14255a40f: imul rdx, rdi
    rdx = t16;

    // 0x14255a41d: mov rdi, r9
    rdi = v5035;

    // 0x14255a420: mov r11, r9
    r11 = v5035;

    // 0x14255a423: xor rdi, rsi
    rdi = t17;

    // 0x14255a426: imul rdi, rsi
    rdi = t18;

    // 0x14255a42a: mov rcx, rdi
    rcx = v5107;

    // 0x14255a42d: shr rcx, 0x3c
    rcx = t19;

    // 0x14255a431: mov r8, rdi
    r8 = v5107;

    // 0x14255a434: shr r8, 0x20
    r8 = t20;

    // 0x14255a438: shr r8, cl
    r8 = t21;

    // 0x14255a43b: xor r8, rdi
    r8 = t22;

    // 0x14255a43e: mov r10, r8
    r10 = v5136;

    // 0x14255a44b: xor r9, r8
    r9 = t23;

    // 0x14255a44e: imul r9, r8
    r9 = t24;

    // 0x14255a452: mov rcx, r9
    rcx = v5154;

    // 0x14255a455: shr rcx, 0x3c
    rcx = t25;

    // 0x14255a459: mov rdi, r9
    rdi = v5154;

    // 0x14255a45c: shr rdi, 0x20
    rdi = t26;

    // 0x14255a460: shr rdi, cl
    rdi = t27;

    // 0x14255a463: imul r10, rsi
    r10 = t28;

    // 0x14255a467: xor rdi, r9
    rdi = t29;

    // 0x14255a46a: imul rdi, r8
    rdi = t30;

    // 0x14255a46e: xor rdi, rdx
    rdi = t31;

    // 0x14255a47b: mov r8, r11
    r8 = v5098;

    // 0x14255a47e: xor r8, rsi
    r8 = t32;

    // 0x14255a481: imul r8, rsi
    r8 = t33;

    // 0x14255a485: mov rcx, r8
    rcx = v5216;

    // 0x14255a488: shr rcx, 0x3c
    rcx = t34;

    // 0x14255a48c: mov r9, r8
    r9 = v5216;

    // 0x14255a48f: shr r9, 0x20
    r9 = t35;

    // 0x14255a493: shr r9, cl
    r9 = t36;

    // 0x14255a4a0: xor rcx, rdi
    rcx = t37;

    // 0x14255a4a3: xor r9, r8
    r9 = t38;

    // 0x14255a4a6: imul r9, rsi
    r9 = t39;

    // 0x14255a4aa: xor r9, rdx
    r9 = t40;

    // 0x14255a4b7: xor r8, r9
    r8 = t41;

    // 0x14255a4ba: xor r10, rdx
    r10 = t42;

    // 0x14255a4ce: add rsi, r10
    rsi = t43;

    // 0x14255a4d3: or r8, rcx
    r8 = t44;

    // 0x14255a4d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3906;

    // 0x14255a4da: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3944;

    // 0x14255a4e1: mov rcx, qword ptr [r8 + rcx]
    rcx = v4495;

    // 0x14255a4e9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3961;

    // 0x14255a4f0: mov r8, qword ptr [rbp - 0x98]
    r8 = v3988;

    // 0x14255a4f7: mov rcx, qword ptr [r8 + rcx]
    rcx = v4495;

    // 0x14255a502: sete dil
    rdi = t45;

    // 0x14255a510: mov r9, r11
    r9 = v5098;

    // 0x14255a513: xor r9, r8
    r9 = t46;

    // 0x14255a516: imul r9, r8
    r9 = t47;

    // 0x14255a51a: mov rcx, r9
    rcx = v5370;

    // 0x14255a51d: shr rcx, 0x3c
    rcx = t48;

    // 0x14255a521: mov r10, r9
    r10 = v5370;

    // 0x14255a524: shr r10, 0x20
    r10 = t49;

    // 0x14255a528: shr r10, cl
    r10 = t50;

    // 0x14255a535: mov r12, qword ptr [rbp - 0x48]
    r12 = v3858;

    // 0x14255a53d: xor r10, r9
    r10 = t51;

    // 0x14255a540: imul r10, r8
    r10 = t52;

    // 0x14255a544: xor r10, rdx
    r10 = t53;

    // 0x14255a556: sete cl
    rcx = t54;

    // 0x14255a559: mov r9, rcx
    r9 = v5449;

    // 0x14255a566: mov r8, r11
    r8 = v5098;

    // 0x14255a569: xor r8, rax
    r8 = t55;

    // 0x14255a56c: imul r8, rax
    r8 = t56;

    // 0x14255a570: mov rcx, r8
    rcx = v5464;

    // 0x14255a573: shr rcx, 0x3c
    rcx = t57;

    // 0x14255a577: mov rdx, r8
    rdx = v5464;

    // 0x14255a57a: shr rdx, 0x20
    rdx = t58;

    // 0x14255a57e: shr rdx, cl
    rdx = t59;

    // 0x14255a581: and r9d, edi
    r9 = t60;

    // 0x14255a584: mov r10, r9
    r10 = v5494;

    // 0x14255a58b: xor rdx, r8
    rdx = t61;

    // 0x14255a58e: imul rdx, rax
    rdx = t62;

    // 0x14255a59c: mov rdi, r11
    rdi = v5098;

    // 0x14255a59f: xor rdi, rax
    rdi = t63;

    // 0x14255a5a2: imul rdi, rax
    rdi = t64;

    // 0x14255a5a6: mov rcx, rdi
    rcx = v5536;

    // 0x14255a5a9: shr rcx, 0x3c
    rcx = t65;

    // 0x14255a5ad: mov r8, rdi
    r8 = v5536;

    // 0x14255a5b0: shr r8, 0x20
    r8 = t66;

    // 0x14255a5b4: shr r8, cl
    r8 = t67;

    // 0x14255a5b7: xor r8, rdi
    r8 = t68;

    // 0x14255a5ba: imul r8, rax
    r8 = t69;

    // 0x14255a5be: xor r8, rdx
    r8 = t70;

    // 0x14255a5cb: xor rdi, r8
    rdi = t71;

    // 0x14255a5d8: mov r8, r11
    r8 = v5098;

    // 0x14255a5db: xor r8, rax
    r8 = t72;

    // 0x14255a5de: imul r8, rax
    r8 = t73;

    // 0x14255a5e2: mov rcx, r8
    rcx = v5603;

    // 0x14255a5e5: shr rcx, 0x3c
    rcx = t74;

    // 0x14255a5e9: mov r9, r8
    r9 = v5603;

    // 0x14255a5ec: shr r9, 0x20
    r9 = t75;

    // 0x14255a5f0: shr r9, cl
    r9 = t76;

    // 0x14255a5f3: xor r9, r8
    r9 = t77;

    // 0x14255a5f6: imul r9, rax
    r9 = t78;

    // 0x14255a5fa: imul rsi, r10
    rsi = t79;

    // 0x14255a5fe: mov r12, r14
    r12 = v4908;

    // 0x14255a60c: mov r14, r15
    r14 = v5001;

    // 0x14255a620: sub rax, rsi
    rax = t80;

    // 0x14255a627: xor r9, rdx
    r9 = t81;

    // 0x14255a636: xor r8, r9
    r8 = t82;

    // 0x14255a639: sete cl
    rcx = t83;

    // 0x14255a64c: mov r10, r11
    r10 = v5098;

    // 0x14255a64f: xor r10, r9
    r10 = t84;

    // 0x14255a652: imul r10, r9
    r10 = t85;

    // 0x14255a656: mov rcx, r10
    rcx = v5741;

    // 0x14255a659: shr rcx, 0x3c
    rcx = t86;

    // 0x14255a65d: mov r11, r10
    r11 = v5741;

    // 0x14255a660: shr r11, 0x20
    r11 = t87;

    // 0x14255a664: shr r11, cl
    r11 = t88;

    // 0x14255a667: xor r11, r10
    r11 = t89;

    // 0x14255a66a: imul r11, r9
    r11 = t90;

    // 0x14255a66e: xor r11, rdx
    r11 = t91;

    // 0x14255a67b: xor rcx, r11
    rcx = t92;

    // 0x14255a67e: or rcx, rdi
    rcx = t93;

    // 0x14255a68a: or r8, rcx
    r8 = t94;

    // 0x14255a68d: setne dl
    rdx = t95;

    // 0x14255a690: and edx, dword ptr [rbp - 0x88]
    rdx = t96;

    // 0x14255a6a0: mov r9, qword ptr [rbp - 0x30]
    r9 = v2912;

    // 0x14255a6a4: xor r9, rdi
    r9 = v5839;

    // 0x14255a6ab: mov rcx, r9
    rcx = v5850;

    // 0x14255a6b2: mov r8, r9
    r8 = v5850;

    // 0x14255a6bc: mov rcx, r15
    rcx = v5001;

    // 0x14255a6d3: add rax, rsi
    rax = v5643;

    // 0x14255a6d6: sub r8, rax
    r8 = t97;

    // 0x14255a6e3: add r14, r8
    r14 = t98;

    // 0x14255a6ea: add r14, rax
    r14 = v5924;

    // 0x14255a6f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v4510;

    // 0x14255a6fb: mov rsi, r9
    rsi = v5964;

    // 0x14255a6fe: xor rsi, rdx
    rsi = t99;

    // 0x14255a701: imul rsi, rdx
    rsi = t100;

    // 0x14255a705: mov rcx, rsi
    rcx = v5975;

    // 0x14255a708: shr rcx, 0x3c
    rcx = t101;

    // 0x14255a70c: mov rax, rsi
    rax = v5975;

    // 0x14255a70f: shr rax, 0x20
    rax = t102;

    // 0x14255a713: shr rax, cl
    rax = t103;

    // 0x14255a716: xor rax, rsi
    rax = t104;

    // 0x14255a723: mov r8, r9
    r8 = v5964;

    // 0x14255a726: xor r8, rdi
    r8 = t105;

    // 0x14255a729: imul r8, rdi
    r8 = t106;

    // 0x14255a72d: mov rcx, r8
    rcx = v6022;

    // 0x14255a730: shr rcx, 0x3c
    rcx = t107;

    // 0x14255a734: mov rsi, r8
    rsi = v6022;

    // 0x14255a737: shr rsi, 0x20
    rsi = t108;

    // 0x14255a73b: shr rsi, cl
    rsi = t109;

    // 0x14255a73e: imul rax, rdx
    rax = t110;

    // 0x14255a742: xor rsi, r8
    rsi = t111;

    // 0x14255a745: imul rsi, rdi
    rsi = t112;

    // 0x14255a749: xor rsi, rax
    rsi = t113;

    // 0x14255a756: mov rdi, r9
    rdi = v5964;

    // 0x14255a759: xor rdi, rdx
    rdi = t114;

    // 0x14255a75c: imul rdi, rdx
    rdi = t115;

    // 0x14255a760: mov rcx, rdi
    rcx = v6084;

    // 0x14255a763: shr rcx, 0x3c
    rcx = t116;

    // 0x14255a767: mov r8, rdi
    r8 = v6084;

    // 0x14255a76a: shr r8, 0x20
    r8 = t117;

    // 0x14255a76e: shr r8, cl
    r8 = t118;

    // 0x14255a77b: xor rcx, rsi
    rcx = t119;

    // 0x14255a77e: xor r8, rdi
    r8 = t120;

    // 0x14255a781: imul r8, rdx
    r8 = t121;

    // 0x14255a785: xor r8, rax
    r8 = t122;

    // 0x14255a792: xor r15, r8
    r15 = t123;

    // 0x14255a798: mov rsi, rbx
    rsi = v5027;

    // 0x14255a7a8: sub r11, r14
    r11 = t124;

    // 0x14255a7b6: or r15, rcx
    r15 = t125;

    // 0x14255a7b9: sete dl
    rdx = t126;

    // 0x14255a7c9: mov rdi, r9
    rdi = v5964;

    // 0x14255a7cc: mov r10, r9
    r10 = v5964;

    // 0x14255a7cf: xor rdi, rsi
    rdi = t127;

    // 0x14255a7d2: imul rdi, rsi
    rdi = t128;

    // 0x14255a7d6: mov rcx, rdi
    rcx = v6216;

    // 0x14255a7d9: shr rcx, 0x3c
    rcx = t129;

    // 0x14255a7dd: mov r8, rdi
    r8 = v6216;

    // 0x14255a7e0: shr r8, 0x20
    r8 = t130;

    // 0x14255a7e4: shr r8, cl
    r8 = t131;

    // 0x14255a7e7: xor r8, rdi
    r8 = t132;

    // 0x14255a7ea: imul r8, rsi
    r8 = t133;

    // 0x14255a7ee: xor r8, rax
    r8 = t134;

    // 0x14255a7fd: xor rsi, r8
    rsi = t135;

    // 0x14255a804: sete cl
    rcx = t136;

    // 0x14255a807: mov r9, rcx
    r9 = v6290;

    // 0x14255a814: mov rdi, r10
    rdi = v6207;

    // 0x14255a817: xor rdi, rsi
    rdi = t137;

    // 0x14255a81a: imul rdi, rsi
    rdi = t138;

    // 0x14255a81e: mov rcx, rdi
    rcx = v6305;

    // 0x14255a821: shr rcx, 0x3c
    rcx = t139;

    // 0x14255a825: mov r8, rdi
    r8 = v6305;

    // 0x14255a828: shr r8, 0x20
    r8 = t140;

    // 0x14255a82c: shr r8, cl
    r8 = t141;

    // 0x14255a835: mov rbx, r9
    rbx = v6336;

    // 0x14255a83c: xor r8, rdi
    r8 = t142;

    // 0x14255a83f: imul r8, rsi
    r8 = t143;

    // 0x14255a843: xor r8, rax
    r8 = t144;

    // 0x14255a846: sub r8, r14
    r8 = t145;

    // 0x14255a849: sub r8, r11
    r8 = v6374;

    // 0x14255a856: add rax, r8
    rax = t146;

    // 0x14255a863: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x14255a867: mov rdi, r13
    rdi = v6402;

    // 0x14255a86a: xor rdi, rsi
    rdi = v6400;

    // 0x14255a871: mov rcx, rdi
    rcx = v6413;

    // 0x14255a878: mov rdx, rdi
    rdx = v6413;

    // 0x14255a88c: mov r9, r13
    r9 = v6402;

    // 0x14255a88f: xor r9, r8
    r9 = v6442;

    // 0x14255a896: mov rcx, r9
    rcx = v6453;

    // 0x14255a89d: mov r10, r9
    r10 = v6453;

    // 0x14255a8cf: mov rdi, r13
    rdi = v6402;

    // 0x14255a8d2: xor rdi, rsi
    rdi = v6520;

    // 0x14255a8d9: mov rcx, rdi
    rcx = v6531;

    // 0x14255a8e0: mov r9, rdi
    r9 = v6531;

    // 0x14255a905: mov r9, qword ptr [rbp - 0x90]
    r9 = v3578;

    // 0x14255a916: add rsi, r14
    rsi = v5954;

    // 0x14255a923: sub rdi, rsi
    rdi = t147;

    // 0x14255a945: mov r9, r13
    r9 = v6402;

    // 0x14255a948: xor r9, r8
    r9 = v6655;

    // 0x14255a94f: mov rcx, r9
    rcx = v6666;

    // 0x14255a956: mov r10, r9
    r10 = v6666;

    // 0x14255a97e: mov r10, r8
    r10 = v6730;

    // 0x14255a98b: mov r9, r13
    r9 = v6402;

    // 0x14255a98e: xor r9, r8
    r9 = v6734;

    // 0x14255a995: mov rcx, r9
    rcx = v6745;

    // 0x14255a99c: mov r13, r9
    r13 = v6745;

    // 0x14255a9a3: shr r13, cl
    r13 = v6760;

    // 0x14255a9bd: mov rcx, r13
    rcx = v6794;

    // 0x14255a9c0: sub rcx, r14
    rcx = t148;

    // 0x14255a9c3: sub rcx, r11
    rcx = v6814;

    // 0x14255a9c6: sub rcx, rax
    rcx = v6822;

    // 0x14255a9c9: sub rcx, rdi
    rcx = v6830;

    // 0x14255a9d6: add rax, rcx
    rax = t149;

    // 0x14255a9d9: add rsi, qword ptr [rbp - 0x50]
    rsi = t150;

    // 0x14255a9dd: add rsi, rdi
    rsi = v6856;

    // 0x14255a9ea: add rcx, rsi
    rcx = t151;

    // 0x14255a9f1: mov rbx, r10
    rbx = v6776;

    // 0x14255a9fb: add rcx, rax
    rcx = v6874;

    // 0x14255aa19: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3416;

    // 0x14255aa3d: mov r11, qword ptr [rbp - 0x80]
    r11 = v5327;

    // 0x14255aa41: mov rsi, r11
    rsi = v6970;

    // 0x14255aa44: shr rsi, cl
    rsi = t152;

    // 0x14255aa47: imul rdx, qword ptr [rbp - 0x40]
    rdx = t153;

    // 0x14255aa56: sub rcx, rdx
    rcx = t154;

    // 0x14255aa5c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4443;

    // 0x14255aa63: sub r10, rax
    r10 = t155;

    // 0x14255aa66: add r10, rcx
    r10 = t156;

    // 0x14255aa69: mov rdi, rcx
    rdi = v6987;

    // 0x14255aa6c: sub rdi, rax
    rdi = t157;

    // 0x14255aa6f: add rsi, rdi
    rsi = t158;

    // 0x14255aa87: sub rcx, rdx
    rcx = t159;

    // 0x14255aa8a: sub rcx, rsi
    rcx = v7060;

    // 0x14255aa97: add r8, rcx
    r8 = t160;

    // 0x14255aa9a: mov rcx, r12
    rcx = v5647;

    // 0x14255aaa3: mov r9, r11
    r9 = v6970;

    // 0x14255aaa6: shr r9, cl
    r9 = t161;

    // 0x14255aaa9: add r9, rdi
    r9 = t162;

    // 0x14255aaac: add rax, rdx
    rax = t163;

    // 0x14255aaaf: sub r9, rsi
    r9 = v7112;

    // 0x14255aab2: sub r10, rsi
    r10 = v7013;

    // 0x14255aab5: add rax, rsi
    rax = v7120;

    // 0x14255aab8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5888;

    // 0x14255aac0: sub r9, r8
    r9 = v7128;

    // 0x14255aac3: sub r10, r8
    r10 = v7136;

    // 0x14255aac6: add rax, r8
    rax = v7144;

    // 0x14255aac9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6336;

    // 0x14255aacd: or rcx, qword ptr [rbp - 0x38]
    rcx = v6170;

    // 0x14255aadc: sub r10, r9
    r10 = v7166;

    // 0x14255aadf: add rax, r9
    rax = v7174;

    // 0x14255aaec: add rcx, rax
    rcx = t164;

    // 0x14255aaef: mov rax, rbx
    rax = v6886;

    // 0x14255aaf2: or rax, qword ptr [rbp - 0x30]
    rax = v6622;

    // 0x14255aafa: mov r9, rax
    r9 = v7234;

    // 0x14255aafd: add rcx, r10
    rcx = v7224;

    // 0x14255ab04: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4456;

    // 0x14255ab0b: mov r8, qword ptr [rbp - 0x18]
    r8 = v4510;

    // 0x14255ab0f: sub rsi, r8
    rsi = t165;

    // 0x14255ab1d: mov dl, byte ptr [rbp - 0xd8]
    rdx = t166;

    // 0x14255ab29: setne cl
    rcx = t167;

    // 0x14255ab2c: or cl, dl
    rcx = t168;

    // 0x14255ab2e: and cl, al
    rcx = t169;

    // 0x14255ab30: mov r13, r10
    r13 = v7282;

    // 0x14255ab33: or r13, qword ptr [rbp - 0x100]
    r13 = v3320;

    // 0x14255ab3a: or r13, rdi
    r13 = v7332;

    // 0x14255ab41: movzx eax, cl
    rax = t170;

    // 0x14255ab4b: and r13d, eax
    r13 = t171;

    // 0x14255ab52: or r13, r9
    r13 = v7373;

    // 0x14255ab55: imul r13, rsi
    r13 = t172;

    // 0x14255ab59: add r13, r8
    r13 = t173;

    // 0x14255ab66: mov rax, qword ptr [rbp - 0x28]
    rax = v4469;

    // 0x14255ab6a: imul rcx, rax
    rcx = t174;

    // 0x14255ab72: add rcx, rax
    rcx = v7412;

    // 0x14255ab83: mov rax, qword ptr [rbp - 0xd0]
    rax = v3799;

    // 0x14255ab92: add rcx, rax
    rcx = v7443;

    // 0x14255ab99: mov rdi, r11
    rdi = v6970;

    // 0x14255ab9c: mov eax, edi
    rax = t175;

    // 0x14255ab9e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4497;

    // 0x14255aba5: or eax, ecx
    rax = t176;

    // 0x14255aba7: lea r10d, [r11 + rcx]
    r10 = t177;

    // 0x14255abab: mov esi, r10d
    rsi = t177;

    // 0x14255abae: sub r10d, eax
    r10 = t178;

    // 0x14255abb6: mov edx, ecx
    rdx = t179;

    // 0x14255abb8: and edx, eax
    rdx = t180;

    // 0x14255abba: mov ebx, edi
    rbx = t181;

    // 0x14255abbc: and ebx, eax
    rbx = t182;

    // 0x14255abc4: and esi, eax
    rsi = t183;

    // 0x14255abc6: mov ebx, esi
    rbx = t183;

    // 0x14255abc8: and r10d, eax
    r10 = t184;

    // 0x14255abcb: mov r9, rcx
    r9 = v7477;

    // 0x14255abce: shr r9, 0x1f
    r9 = t185;

    // 0x14255abd2: mov esi, r9d
    rsi = t186;

    // 0x14255abd5: and esi, eax
    rsi = t187;

    // 0x14255abe2: mov r12, r11
    r12 = v6970;

    // 0x14255abe5: shr r12, 0x1f
    r12 = t188;

    // 0x14255abe9: mov eax, r12d
    rax = t189;

    // 0x14255abec: and eax, esi
    rax = t190;

    // 0x14255abf4: mov esi, r12d
    rsi = t191;

    // 0x14255abf7: or esi, r9d
    rsi = t192;

    // 0x14255abfa: lea r8d, [r12 + r9]
    r8 = t193;

    // 0x14255abfe: mov r15d, r8d
    r15 = t193;

    // 0x14255ac01: sub r15d, esi
    r15 = t194;

    // 0x14255ac06: mov r14d, ebx
    r14 = t183;

    // 0x14255ac0e: seta al
    rax = t195;

    // 0x14255ac16: seta bl
    rbx = t196;

    // 0x14255ac19: shr rdi, 0x3e
    rdi = t197;

    // 0x14255ac1d: mov rdx, rcx
    rdx = v7477;

    // 0x14255ac20: shr rdx, 0x3e
    rdx = t198;

    // 0x14255ac24: lea r14d, [rdi + rdx]
    r14 = t199;

    // 0x14255ac28: or dil, dl
    rdi = t200;

    // 0x14255ac2b: sub r14b, dil
    r14 = t201;

    // 0x14255ac2e: sub r15d, ebx
    r15 = t202;

    // 0x14255ac31: lea edi, [r15 + rax]
    rdi = t203;

    // 0x14255ac35: mov edx, edi
    rdx = t203;

    // 0x14255ac3d: and edx, r11d
    rdx = t204;

    // 0x14255ac40: shl rdi, 0x1f
    rdi = t205;

    // 0x14255ac44: or rdi, r10
    rdi = t206;

    // 0x14255ac47: lea ecx, [rax + r8]
    rcx = t207;

    // 0x14255ac4b: and ecx, r11d
    rcx = t208;

    // 0x14255ac54: seta r11b
    r11 = t209;

    // 0x14255ac58: add r12d, eax
    r12 = t210;

    // 0x14255ac62: sete r12b
    r12 = t211;

    // 0x14255ac66: and al, r12b
    rax = t212;

    // 0x14255ac69: or al, r11b
    rax = t213;

    // 0x14255ac6c: add al, r14b
    rax = t214;

    // 0x14255ac71: seta cl
    rcx = t215;

    // 0x14255ac74: add esi, ebx
    rsi = t216;

    // 0x14255ac76: neg esi
    rsi = t217;

    // 0x14255ac7e: sete dl
    rdx = t218;

    // 0x14255ac81: and bl, dl
    rbx = t219;

    // 0x14255ac83: or cl, bl
    rcx = t220;

    // 0x14255ac85: sub al, cl
    rax = t221;

    // 0x14255ac87: movzx ecx, al
    rcx = t222;

    // 0x14255ac8a: shl rcx, 0x3e
    rcx = t223;

    // 0x14255ac98: and rdi, rax
    rdi = t224;

    // 0x14255ac9b: or rdi, rcx
    rdi = t225;

    // 0x14255ac9e: mov r11, qword ptr [rbp - 0x110]
    r11 = v4482;

    // 0x14255aca5: sub r11, rdi
    r11 = t226;

    // 0x14255aca8: mov rcx, qword ptr [rbp - 8]
    rcx = v7339;

    // 0x14255acac: imul rcx, r11
    rcx = v7895;

    // 0x14255acb6: mov edx, dword ptr [rbp - 0x10]
    rdx = t183;

    // 0x14255acbf: seta cl
    rcx = t227;

    // 0x14255acc2: add r15d, ecx
    r15 = t228;

    // 0x14255acc5: mov edx, r15d
    rdx = t228;

    // 0x14255acc8: shl r15, 0x1f
    r15 = t229;

    // 0x14255accc: or r15, r10
    r15 = t230;

    // 0x14255acd4: and edx, esi
    rdx = t231;

    // 0x14255acd6: add r8d, ecx
    r8 = t232;

    // 0x14255acd9: and r8d, esi
    r8 = t233;

    // 0x14255ace3: seta sil
    rsi = t234;

    // 0x14255ace7: add r9d, ecx
    r9 = t235;

    // 0x14255acf1: sete r9b
    r9 = t236;

    // 0x14255acf5: and cl, r9b
    rcx = t237;

    // 0x14255acf8: or cl, sil
    rcx = t238;

    // 0x14255acfb: add cl, r14b
    rcx = t239;

    // 0x14255ad01: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x14255ad08: mov r14, qword ptr [rbp - 0x78]
    r14 = v6899;

    // 0x14255ad10: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7247;

    // 0x14255ad1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7422;

    // 0x14255ad2a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7453;

    // 0x14255ad36: seta dl
    rdx = t240;

    // 0x14255ad39: or dl, bl
    rdx = t241;

    // 0x14255ad3b: and r15, rax
    r15 = t242;

    // 0x14255ad3e: sub cl, dl
    rcx = t243;

    // 0x14255ad40: movzx eax, cl
    rax = t244;

    // 0x14255ad43: shl rax, 0x3e
    rax = t245;

    // 0x14255ad47: or r15, rax
    r15 = t246;

    // 0x14255ad4a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7359;

    // 0x14255ad51: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7245;

    // 0x14255ad55: or rcx, rsi
    rcx = v8156;

    // 0x14255ad58: mov rax, qword ptr [rbp - 0xf8]
    rax = v4497;

    // 0x14255ad5f: sub rax, r15
    rax = t247;

    // 0x14255ad62: imul rax, rcx
    rax = t248;

    // 0x14255ad66: add rax, r15
    rax = t249;

    // 0x14255ad69: mov r8, rax
    r8 = v8181;

    // 0x14255ad6c: sub r15, rdi
    r15 = t250;

    // 0x14255ad6f: mov rdx, qword ptr [rbp - 8]
    rdx = v7905;

    // 0x14255ad73: lea rax, [rdx + rdi]
    rax = t251;

    // 0x14255ad77: sub r15, rdx
    r15 = t252;

    // 0x14255ad7a: mov rcx, r11
    rcx = v7895;

    // 0x14255ad7d: sub rcx, rdx
    rcx = t253;

    // 0x14255ad80: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7184;

    // 0x14255ad8b: add rax, r15
    rax = v8201;

    // 0x14255ad8e: sub rcx, r15
    rcx = v8213;

    // 0x14255ad91: mov r15, rsi
    r15 = v8158;

    // 0x14255ad98: add rcx, rax
    rcx = v8227;

    // 0x14255ada3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5666;

    // 0x14255ada7: mov rax, qword ptr [rbp - 0x38]
    rax = v6170;

    // 0x14255adab: or rax, rdi
    rax = v8268;

    // 0x14255adae: or rax, rsi
    rax = v8158;

    // 0x14255adb1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6336;

    // 0x14255adb5: mov r13, qword ptr [rbp - 0x58]
    r13 = v5888;

    // 0x14255adb9: or rcx, r13
    rcx = v8288;

    // 0x14255adbc: or rcx, rax
    rcx = v8279;

    // 0x14255adbf: mov r10, rcx
    r10 = v8297;

    // 0x14255adc2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4888;

    // 0x14255adc9: mov rax, rdx
    rax = v8306;

    // 0x14255adcc: mov r9, qword ptr [rbp - 0x40]
    r9 = v5494;

    // 0x14255add0: imul rax, r9
    rax = t254;

    // 0x14255adde: imul rcx, rax
    rcx = t255;

    // 0x14255ade2: add rcx, rdx
    rcx = t256;

    // 0x14255ade5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2792;

    // 0x14255adf6: imul rdx, rax
    rdx = t257;

    // 0x14255adfa: add rdx, rsi
    rdx = t258;

    // 0x14255ae01: add rdx, rcx
    rdx = v8322;

    // 0x14255ae14: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2805;

    // 0x14255ae1b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5344;

    // 0x14255ae22: sub rsi, rcx
    rsi = t259;

    // 0x14255ae2f: sete al
    rax = t260;

    // 0x14255ae32: mov ebx, dword ptr [rbp - 0xa8]
    rbx = t261;

    // 0x14255ae38: and ebx, eax
    rbx = t262;

    // 0x14255ae4e: or eax, ebx
    rax = t263;

    // 0x14255ae50: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3102;

    // 0x14255ae57: or edx, eax
    rdx = t263;

    // 0x14255ae5b: or rdx, r11
    rdx = v8221;

    // 0x14255ae62: mov rax, rcx
    rax = v8388;

    // 0x14255ae65: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4523;

    // 0x14255ae6c: sub rcx, rax
    rcx = t264;

    // 0x14255ae6f: add rax, rdx
    rax = v8481;

    // 0x14255ae72: sub rcx, rdx
    rcx = v8485;

    // 0x14255ae79: add rcx, rax
    rcx = v8493;

    // 0x14255ae8e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5281;

    // 0x14255ae95: sub rax, rdx
    rax = t265;

    // 0x14255ae9d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6794;

    // 0x14255aea4: sub rcx, rdx
    rcx = t266;

    // 0x14255aea7: sub rcx, rax
    rcx = v8550;

    // 0x14255aeaa: mov rsi, rcx
    rsi = v8558;

    // 0x14255aeb7: add rcx, rsi
    rcx = t267;

    // 0x14255aec2: add rdx, qword ptr [rbp - 0x50]
    rdx = t268;

    // 0x14255aec6: add rdx, rax
    rdx = v8582;

    // 0x14255aed3: add rax, rdx
    rax = t269;

    // 0x14255aed6: add rax, rcx
    rax = v8600;

    // 0x14255aeeb: imul rax, r9
    rax = t270;

    // 0x14255aef9: imul rdx, r9
    rdx = t271;

    // 0x14255af07: add rcx, rdx
    rcx = t272;

    // 0x14255af0e: sub rdx, rcx
    rdx = v8635;

    // 0x14255af1b: add rsi, rdx
    rsi = t273;

    // 0x14255af22: sub rdx, rsi
    rdx = v8653;

    // 0x14255af2f: add rdi, rdx
    rdi = t274;

    // 0x14255af36: sub rdx, rdi
    rdx = v8675;

    // 0x14255af43: add r8, rdx
    r8 = t275;

    // 0x14255af4a: add rax, qword ptr [rbp - 0xe0]
    rax = t276;

    // 0x14255af51: add rax, rcx
    rax = v8719;

    // 0x14255af54: add rax, rsi
    rax = v8727;

    // 0x14255af57: add rax, rdi
    rax = v8735;

    // 0x14255af5a: add rax, r8
    rax = v8743;

    // 0x14255af67: add rcx, rax
    rcx = t277;

    // 0x14255af6a: add rcx, r14
    rcx = t278;

    // 0x14255af74: pop rbp
    rbp = v2057;

    // 0x140485090: mov rsp, r12
    rsp = v8049;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8064;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7402;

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
    rsi = v8088;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8249;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8358;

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
    rbx = v8189;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8513;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404850a0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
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
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x14044852b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140075d90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140075da1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142559cdd: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142559cf0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x142559d1e: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x142559dab: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142559db2: mov dword ptr [rbp - 0xec], esi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x142559dc8: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2912;

    // 0x142559dee: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x142559dfe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142559e05: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3102;

    // 0x142559e19: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x142559e5a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142559e60: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142559e6e: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x142559e87: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6851b1e8ba921f09;

    // 0x142559e9d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6851b1e8ba921f0a;

    // 0x142559eb2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfecff500a8cf02ea;

    // 0x142559ec7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfecff500a8cf02e9;

    // 0x142559ed0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3320;

    // 0x142559efa: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v3388;

    // 0x142559f16: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3416;

    // 0x142559f50: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3243;

    // 0x142559f92: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x5ec0b552552b5582;

    // 0x142559fdd: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3299;

    // 0x142559ff5: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v3340;

    // 0x14255a00a: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3318;

    // 0x14255a054: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3799;

    // 0x14255a07b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3858;

    // 0x14255a09f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3906;

    // 0x14255a0a6: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3578;

    // 0x14255a0b1: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3944;

    // 0x14255a0c2: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3961;

    // 0x14255a0d0: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3988;

    // 0x14255a0ec: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4016;

    // 0x14255a111: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4062;

    // 0x14255a15a: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a164: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a16e: mov dword ptr [rbp - 8], r10d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14255a1a4: mov dword ptr [rbp - 0x68], r15d
    *(uint32_t*)0x7fff001fedc8 = 0x2db14;

    // 0x14255a1ab: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a1b4: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a1fc: cmp qword ptr [rbp - 0x50], rdx
    *(bytes<0>*)<sym> = v4016;

    // 0x14255a207: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xcb;
    *(uint8_t*)0x7fff001fede6 = 0x40;
    *(uint8_t*)0x7fff001fede5 = 0x3d;
    *(uint8_t*)0x7fff001fede4 = 0x26;
    *(uint8_t*)0x7fff001fede3 = 0xcf;
    *(uint8_t*)0x7fff001fede2 = 0xec;
    *(uint8_t*)0x7fff001fede1 = 0xac;
    *(uint64_t*)0x7fff001fede0 = v4430;

    // 0x14255a210: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t377;
    *(uint8_t*)0x7fff001fed96 = t378;
    *(uint8_t*)0x7fff001fed95 = t379;
    *(uint8_t*)0x7fff001fed94 = t380;
    *(uint8_t*)0x7fff001fed93 = t381;
    *(uint8_t*)0x7fff001fed92 = t382;
    *(uint8_t*)0x7fff001fed91 = t383;
    *(uint64_t*)0x7fff001fed90 = v4443;

    // 0x14255a21c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t384;
    *(uint8_t*)0x7fff001fed86 = t385;
    *(uint8_t*)0x7fff001fed85 = t386;
    *(uint8_t*)0x7fff001fed84 = t387;
    *(uint8_t*)0x7fff001fed83 = t388;
    *(uint8_t*)0x7fff001fed82 = t389;
    *(uint8_t*)0x7fff001fed81 = t390;
    *(uint64_t*)0x7fff001fed80 = v4456;

    // 0x14255a22b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v4469;

    // 0x14255a237: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v4482;

    // 0x14255a24e: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t405;
    *(uint8_t*)0x7fff001fed3e = t406;
    *(uint8_t*)0x7fff001fed3d = t407;
    *(uint8_t*)0x7fff001fed3c = t408;
    *(uint8_t*)0x7fff001fed3b = t409;
    *(uint8_t*)0x7fff001fed3a = t410;
    *(uint8_t*)0x7fff001fed39 = t411;
    *(uint64_t*)0x7fff001fed38 = v4497;

    // 0x14255a25d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v4510;

    // 0x14255a269: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t419;
    *(uint8_t*)0x7fff001fed16 = t420;
    *(uint8_t*)0x7fff001fed15 = t421;
    *(uint8_t*)0x7fff001fed14 = t422;
    *(uint8_t*)0x7fff001fed13 = t423;
    *(uint8_t*)0x7fff001fed12 = t424;
    *(uint8_t*)0x7fff001fed11 = t425;
    *(uint64_t*)0x7fff001fed10 = v4523;

    // 0x14255a270: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x14255a288: mov qword ptr [r12 + r13], r11
    *(uint8_t*)0x7fff001fed2f = t426;
    *(uint8_t*)0x7fff001fed2e = t427;
    *(uint8_t*)0x7fff001fed2d = t428;
    *(uint8_t*)0x7fff001fed2c = t429;
    *(uint8_t*)0x7fff001fed2b = t430;
    *(uint8_t*)0x7fff001fed2a = t431;
    *(uint8_t*)0x7fff001fed29 = t432;
    *(uint64_t*)0x7fff001fed28 = v4495;

    // 0x14255a28c: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4080;

    // 0x14255a2c1: cmp dword ptr [rbp - 0x68], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a30b: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a318: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a339: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255a352: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x46;
    *(uint8_t*)0x7fff001fed6e = 0x50;
    *(uint8_t*)0x7fff001fed6d = 0x54;
    *(uint8_t*)0x7fff001fed6c = 0x5b;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v4888;

    // 0x14255a4bd: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t433;
    *(uint8_t*)0x7fff001fed76 = t434;
    *(uint8_t*)0x7fff001fed75 = t435;
    *(uint8_t*)0x7fff001fed74 = t436;
    *(uint8_t*)0x7fff001fed73 = t437;
    *(uint8_t*)0x7fff001fed72 = t438;
    *(uint8_t*)0x7fff001fed71 = t439;
    *(uint64_t*)0x7fff001fed70 = v5281;

    // 0x14255a4e5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v5327;

    // 0x14255a4fb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t447;
    *(uint8_t*)0x7fff001fed7e = t448;
    *(uint8_t*)0x7fff001fed7d = t449;
    *(uint8_t*)0x7fff001fed7c = t450;
    *(uint8_t*)0x7fff001fed7b = t451;
    *(uint8_t*)0x7fff001fed7a = t452;
    *(uint8_t*)0x7fff001fed79 = t453;
    *(uint64_t*)0x7fff001fed78 = v5344;

    // 0x14255a539: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v5075;

    // 0x14255a553: cmp r10, rax
    *(bytes<0>*)<sym> = t454;

    // 0x14255a581: and r9d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x14255a587: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v5494;

    // 0x14255a612: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5666;

    // 0x14255a63c: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t463;

    // 0x14255a681: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t464;
    *(uint8_t*)0x7fff001fed9e = t465;
    *(uint8_t*)0x7fff001fed9d = t466;
    *(uint8_t*)0x7fff001fed9c = t467;
    *(uint8_t*)0x7fff001fed9b = t468;
    *(uint8_t*)0x7fff001fed9a = t469;
    *(uint8_t*)0x7fff001fed99 = t470;
    *(uint64_t*)0x7fff001fed98 = v5797;

    // 0x14255a690: and edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t471;

    // 0x14255a6c4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5888;

    // 0x14255a7ae: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6170;

    // 0x14255a800: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
    *(uint64_t*)0x7fff001fee20 = v6272;

    // 0x14255a838: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6336;

    // 0x14255a92a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6622;

    // 0x14255a977: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x29f23793707c707;

    // 0x14255a9b6: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0x36;
    *(uint8_t*)0x7fff001feda5 = 0xc2;
    *(uint8_t*)0x7fff001feda4 = 0x22;
    *(uint8_t*)0x7fff001feda3 = 0x66;
    *(uint8_t*)0x7fff001feda2 = 0xd0;
    *(uint8_t*)0x7fff001feda1 = 0xe2;
    *(uint64_t*)0x7fff001feda0 = v6794;

    // 0x14255a9f4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6776;

    // 0x14255a9fe: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t479;
    *(uint8_t*)0x7fff001fedbe = t480;
    *(uint8_t*)0x7fff001fedbd = t481;
    *(uint8_t*)0x7fff001fedbc = t482;
    *(uint8_t*)0x7fff001fedbb = t483;
    *(uint8_t*)0x7fff001fedba = t484;
    *(uint8_t*)0x7fff001fedb9 = t485;
    *(uint64_t*)0x7fff001fedb8 = v6899;

    // 0x14255aad1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7184;

    // 0x14255ab00: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t486;
    *(uint8_t*)0x7fff001fedce = t487;
    *(uint8_t*)0x7fff001fedcd = t488;
    *(uint8_t*)0x7fff001fedcc = t489;
    *(uint8_t*)0x7fff001fedcb = t490;
    *(uint8_t*)0x7fff001fedca = t491;
    *(uint8_t*)0x7fff001fedc9 = t492;
    *(uint64_t*)0x7fff001fedc8 = v7247;

    // 0x14255ab25: or qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
    *(uint64_t*)0x7fff001fee20 = t500;

    // 0x14255ab3d: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v7339;

    // 0x14255ab41: movzx eax, cl
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x14255ab44: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t503;
    *(uint8_t*)0x7fff001fed5e = t504;
    *(uint8_t*)0x7fff001fed5d = t505;
    *(uint8_t*)0x7fff001fed5c = t506;
    *(uint8_t*)0x7fff001fed5b = t507;
    *(uint8_t*)0x7fff001fed5a = t508;
    *(uint8_t*)0x7fff001fed59 = t509;
    *(uint64_t*)0x7fff001fed58 = v7359;

    // 0x14255ab4b: and r13d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x14255ab4e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7245;

    // 0x14255ab75: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v7422;

    // 0x14255ab95: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v7453;

    // 0x14255ab9c: mov eax, edi
    *(bytes<0>*)<sym> = t518;

    // 0x14255aba5: or eax, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x14255aba7: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t520;

    // 0x14255abae: sub r10d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14255abb6: mov edx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x14255abb8: and edx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x14255abba: mov ebx, edi
    *(bytes<0>*)<sym> = t518;

    // 0x14255abbc: and ebx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x14255abbe: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = t525;
    *(uint8_t*)0x7fff001fed82 = t526;
    *(uint8_t*)0x7fff001fed81 = t527;
    *(uint32_t*)0x7fff001fed80 = v7517;

    // 0x14255abc4: and esi, eax
    *(bytes<0>*)<sym> = t528;

    // 0x14255abc8: and r10d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x14255abd2: mov esi, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x14255abd5: and esi, eax
    *(bytes<0>*)<sym> = t531;

    // 0x14255abd7: mov dword ptr [rbp - 0xe4], esi
    *(uint8_t*)0x7fff001fed4f = t532;
    *(uint8_t*)0x7fff001fed4e = t533;
    *(uint8_t*)0x7fff001fed4d = t534;
    *(uint8_t*)0x7fff001fed4c = t535;
    *(uint32_t*)0x7fff001fed4c = v7562;

    // 0x14255abe9: mov eax, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x14255abec: and eax, esi
    *(bytes<0>*)<sym> = t537;

    // 0x14255abee: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = t538;
    *(uint8_t*)0x7fff001fed62 = t539;
    *(uint8_t*)0x7fff001fed61 = t540;
    *(uint32_t*)0x7fff001fed60 = v7591;

    // 0x14255abf4: mov esi, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x14255abf7: or esi, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x14255abfa: lea r8d, [r12 + r9]
    *(bytes<0>*)<sym> = t542;

    // 0x14255ac01: sub r15d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x14255ac09: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint32_t*)0x7fff001fee20 = v7532;

    // 0x14255ac0c: cmp edx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x14255ac13: cmp r10d, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x14255ac24: lea r14d, [rdi + rdx]
    *(bytes<0>*)<sym> = t549;

    // 0x14255ac2e: sub r15d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x14255ac31: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t551;

    // 0x14255ac3d: and edx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x14255ac47: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t553;

    // 0x14255ac4b: and ecx, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x14255ac4e: cmp dword ptr [rbp - 0xe4], ecx
    *(bytes<0>*)<sym> = t555;

    // 0x14255ac58: add r12d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x14255ac5b: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t557;

    // 0x14255ac6f: cmp edx, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x14255ac74: add esi, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x14255ac76: neg esi
    *(bytes<0>*)<sym> = t560;

    // 0x14255ac78: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t561;

    // 0x14255ac87: movzx ecx, al
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x14255acb0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t564;
    *(uint8_t*)0x7fff001fee2e = t565;
    *(uint8_t*)0x7fff001fee2d = t566;
    *(uint8_t*)0x7fff001fee2c = t567;
    *(uint8_t*)0x7fff001fee2b = t568;
    *(uint8_t*)0x7fff001fee2a = t569;
    *(uint8_t*)0x7fff001fee29 = t570;
    *(uint64_t*)0x7fff001fee28 = v7905;

    // 0x14255acb9: cmp dword ptr [rbp - 0xb0], edx
    *(bytes<0>*)<sym> = t571;

    // 0x14255acc2: add r15d, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14255acd4: and edx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x14255acd6: add r8d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x14255acd9: and r8d, esi
    *(bytes<0>*)<sym> = t575;

    // 0x14255acdc: cmp dword ptr [rbp - 0xd0], r8d
    *(bytes<0>*)<sym> = t576;

    // 0x14255ace7: add r9d, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x14255acea: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t578;

    // 0x14255acfe: cmp edx, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x14255ad0c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v8051;

    // 0x14255ad14: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
    *(uint64_t*)0x7fff001fee48 = v8064;

    // 0x14255ad19: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t594;
    *(uint8_t*)0x7fff001fee76 = t595;
    *(uint8_t*)0x7fff001fee75 = t596;
    *(uint8_t*)0x7fff001fee74 = t597;
    *(uint8_t*)0x7fff001fee73 = t598;
    *(uint8_t*)0x7fff001fee72 = t599;
    *(uint8_t*)0x7fff001fee71 = t600;
    *(uint64_t*)0x7fff001fee70 = v7402;

    // 0x14255ad22: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t601;
    *(uint8_t*)0x7fff001feece = t602;
    *(uint8_t*)0x7fff001feecd = t603;
    *(uint8_t*)0x7fff001feecc = t604;
    *(uint8_t*)0x7fff001feecb = t605;
    *(uint8_t*)0x7fff001feeca = t606;
    *(uint8_t*)0x7fff001feec9 = t607;
    *(uint64_t*)0x7fff001feec8 = v8088;

    // 0x14255ad2e: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8101;

    // 0x14255ad40: movzx eax, cl
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x14255ad9b: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t610;
    *(uint8_t*)0x7fff001fef2e = t611;
    *(uint8_t*)0x7fff001fef2d = t612;
    *(uint8_t*)0x7fff001fef2c = t613;
    *(uint8_t*)0x7fff001fef2b = t614;
    *(uint8_t*)0x7fff001fef2a = t615;
    *(uint8_t*)0x7fff001fef29 = t616;
    *(uint64_t*)0x7fff001fef28 = v8249;

    // 0x14255ae04: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t617;
    *(uint8_t*)0x7fff001fef36 = t618;
    *(uint8_t*)0x7fff001fef35 = t619;
    *(uint8_t*)0x7fff001fef34 = t620;
    *(uint8_t*)0x7fff001fef33 = t621;
    *(uint8_t*)0x7fff001fef32 = t622;
    *(uint8_t*)0x7fff001fef31 = t623;
    *(uint64_t*)0x7fff001fef30 = v8358;

    // 0x14255ae0c: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t624;
    *(uint8_t*)0x7fff001fef96 = t625;
    *(uint8_t*)0x7fff001fef95 = t626;
    *(uint8_t*)0x7fff001fef94 = t627;
    *(uint8_t*)0x7fff001fef93 = t628;
    *(uint8_t*)0x7fff001fef92 = t629;
    *(uint8_t*)0x7fff001fef91 = t630;
    *(uint64_t*)0x7fff001fef90 = v8189;

    // 0x14255ae27: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v5797;

    // 0x14255ae32: mov ebx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t463;

    // 0x14255ae38: and ebx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x14255ae4e: or eax, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x14255ae7c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v8513;

    // 0x14255aed9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v8608;

    // 0x140485093: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x140485098;

    // 0x1404850a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1404850a4;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t647;
    *(uint8_t*)0x4650545b62921b7e = t647;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t648;
    *(uint8_t*)0x4650545b62921b7e = t648;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t649;
    *(uint8_t*)0x4650545b62921b7e = t649;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t650;
    *(uint8_t*)0x4650545b62921b7e = t650;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t651;
    *(uint8_t*)0x4650545b62921b7e = t651;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t652;
    *(uint8_t*)0x4650545b62921b7e = t652;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t653;
    *(uint8_t*)0x4650545b62921b7e = t653;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t654;
    *(uint8_t*)0x4650545b62921b7e = t654;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t655;
    *(uint8_t*)0x4650545b62921b7e = t655;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t656;
    *(uint8_t*)0x4650545b62921b7e = t656;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t657;
    *(uint8_t*)0x4650545b62921b7e = t657;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t658;
    *(uint8_t*)0x4650545b62921b7e = t658;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t659;
    *(uint8_t*)0x4650545b62921b7e = t659;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t660;
    *(uint8_t*)0x4650545b62921b7e = t660;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t661;
    *(uint8_t*)0x4650545b62921b7e = t661;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t662;
    *(uint8_t*)0x4650545b62921b7e = t662;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t663;
    *(uint8_t*)0x4650545b62921b7e = t663;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t664;
    *(uint8_t*)0x4650545b62921b7e = t664;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t665;
    *(uint8_t*)0x4650545b62921b7e = t665;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t666;
    *(uint8_t*)0x4650545b62921b7e = t666;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t667;
    *(uint8_t*)0x4650545b62921b7e = t667;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t668;
    *(uint8_t*)0x4650545b62921b7e = t668;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t669;
    *(uint8_t*)0x4650545b62921b7e = t669;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t670;
    *(uint8_t*)0x4650545b62921b7e = t670;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t671;
    *(uint8_t*)0x4650545b62921b7e = t671;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t672;
    *(uint8_t*)0x4650545b62921b7e = t672;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t673;
    *(uint8_t*)0x4650545b62921b7e = t673;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t674;
    *(uint8_t*)0x4650545b62921b7e = t674;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t675;
    *(uint8_t*)0x4650545b62921b7e = t675;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t676;
    *(uint8_t*)0x4650545b62921b7e = t676;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t677;
    *(uint8_t*)0x4650545b62921b7e = t677;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t678;
    *(uint8_t*)0x4650545b62921b7e = t678;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t679;
    *(uint8_t*)0x4650545b62921b7e = t679;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t680;
    *(uint8_t*)0x4650545b62921b7e = t680;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t681;
    *(uint8_t*)0x4650545b62921b7e = t681;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t682;
    *(uint8_t*)0x4650545b62921b7e = t682;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t683;
    *(uint8_t*)0x4650545b62921b7e = t683;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t684;
    *(uint8_t*)0x4650545b62921b7e = t684;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t685;
    *(uint8_t*)0x4650545b62921b7e = t685;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t686;
    *(uint8_t*)0x4650545b62921b7e = t686;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t687;
    *(uint8_t*)0x4650545b62921b7e = t687;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t688;
    *(uint8_t*)0x4650545b62921b7e = t688;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t689;
    *(uint8_t*)0x4650545b62921b7e = t689;
```

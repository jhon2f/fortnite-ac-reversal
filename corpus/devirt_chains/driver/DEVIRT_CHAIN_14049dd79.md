# Devirtualized pseudocode — chain driver_14049dd79

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049dd79` |
| seed | `0x983a3a35ed531db6` |
| insns_emulated | `4000` |
| expected_insns | `1242` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcd07` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1161 |
| raw mem_writes | 6782 |
| stmts after lifting | 2635 |
| constant-only writes before fold | 1539 |
| constant-only writes after fold  | 1539 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 848 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x600000000400
   rdx = 0x80000000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcd09
```

## CSE common sub-expressions

```
    t1 = (v5312 ^ v5308)
    t2 = (v5314 * v5308)
    t3 = (v5325 >> 0x3c)
    t4 = (v5334 >> 0x20)
    t5 = (v5336 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
    t6 = (v5352 ^ v5350)
    t7 = (v5354 * v5350)
    t8 = (v5365 >> 0x3c)
    t9 = (v5374 >> 0x20)
   t10 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t11 = (v5343 ^ v5321)
   t12 = (v5390 * v5308)
   t13 = (v5383 ^ v5361)
   t14 = (v5401 * v5350)
   t15 = (v5414 ^ v5412)
   t16 = (v5416 * v5412)
   t17 = (v5427 >> 0x3c)
   t18 = (v5436 >> 0x20)
   t19 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t20 = (v5445 ^ v5423)
   t21 = (v5452 * v5412)
   t22 = (v5459 ^ v5397)
   t23 = (v5472 ^ v5470)
   t24 = (v5474 * v5470)
   t25 = (v5485 >> 0x3c)
   t26 = (v5494 >> 0x20)
   t27 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
   t28 = (v5510 ^ v5463)
   t29 = (v5503 ^ v5481)
   t30 = (v5519 * v5470)
   t31 = (v5526 ^ v5397)
   t32 = (v5537 ^ v5530)
   t33 = (v5408 ^ v5397)
   t34 = (v5564 + v5546)
   t35 = (v5539 | v5512)
   t36 = concat(0x0, ((v5586 == 1) ? 0x1 : 0x0))
   t37 = (v5592 ^ v5590)
   t38 = (v5594 * v5590)
   t39 = (v5605 >> 0x3c)
   t40 = (v5614 >> 0x20)
   t41 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
   t42 = (v5623 ^ v5601)
   t43 = (v5630 * v5590)
   t44 = (v5637 ^ v5397)
   t45 = concat(0x0, ((v5656 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5662)
   t47 = (v5566 * v5670)
   t48 = (v5907 - v5870)
   t49 = (v6087 - v6094)
   t50 = (v6110 + v6102)
   t51 = (v6193 - v6204)
   t52 = (v6220 + v6212)
   t53 = (v6234 - v6204)
   t54 = (v6303 - v6204)
   t55 = (v6362 + v6354)
   t56 = (v6814 - v6204)
   t57 = (v6848 + v6840)
   t58 = (v6204 + v2792)
   t59 = (v6890 + v6882)
   t60 = zext<?>(v6925)
   t61 = zext<?>(v6930)
   t62 = zext<?>(v6938)
   t63 = zext<?>(v6947)
   t64 = zext<?>(v6954)
   t65 = (v6972 >> 0x14)
   t66 = zext<?>(v6981)
   t67 = (v6989 * v6991)
   t68 = (v6991 - v6928)
   t69 = (v7016 * v6997)
   t70 = (v7018 + v6928)
   t71 = (v6993 - v7033)
   t72 = zext<?>(v7099)
   t73 = zext<?>(v7102)
   t74 = zext<?>(v7110)
   t75 = zext<?>(v7118)
   t76 = (v7135 >> 0x15)
   t77 = zext<?>(v7144)
   t78 = zext<?>(v7147)
   t79 = zext<?>(v7155)
   t80 = concat(0x0, (((~(v7173) & ~(v7177)) == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((~(v7190) & ~(v7194)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v7205)
   t83 = zext<?>(v7216)
   t84 = zext<?>(v7225)
   t85 = (v7226 << 0x15)
   t86 = (v7119 | v7236)
   t87 = (v7250 >> 0x29)
   t88 = zext<?>(v7268)
   t89 = zext<?>(v7276)
   t90 = zext<?>(v7284)
   t91 = (v7292 >> 0x2a)
   t92 = zext<?>(v7301)
   t93 = zext<?>(v7304)
   t94 = zext<?>(v7339)
   t95 = concat(0x0, (((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v7372)
   t97 = concat(0x0, ((v7393 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v7397)
   t99 = zext<?>(v7400)
  t100 = zext<?>(v7408)
  t101 = concat(0x0, (((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v7433)
  t103 = zext<?>(v7436)
  t104 = zext<?>(v7445)
  t105 = concat(0x0, ((v7466 == 1) ? 0x1 : 0x0))
  t106 = (v7470 & v7243)
  t107 = zext<?>(v7479)
  t108 = zext<?>(v7482)
  t109 = zext<?>(v7490)
  t110 = zext<?>(v7498)
  t111 = zext<?>(v7509)
  t112 = zext<?>(v7517)
  t113 = zext<?>(v7526)
  t114 = zext<?>(v7535)
  t115 = (v7527 << 0x2a)
  t116 = (v7472 | v7543)
  t117 = (v7568 >> 0x3f)
  t118 = zext<?>(v7577)
  t119 = (v7585 >> 0x3e)
  t120 = concat(extract<63:8>(v7578), (((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v7393 == 1) ? 0x1 : 0x0) & v7369))
  t122 = concat(0x0, ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) | (((v7393 == 1) ? 0x1 : 0x0) & v7369)))
  t123 = zext<?>(v7639)
  t124 = concat(extract<63:8>(v7566), ((v7653 == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v7566), (((v7653 == 1) ? 0x1 : 0x0) & ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) | (((v7393 == 1) ? 0x1 : 0x0) & v7369))))
  t126 = concat(extract<63:8>(v7566), ((((v7653 == 1) ? 0x1 : 0x0) & ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) | (((v7393 == 1) ? 0x1 : 0x0) & v7369))) | (((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0)))
  t127 = concat(extract<63:8>(v7566), (((((v7653 == 1) ? 0x1 : 0x0) & ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) | (((v7393 == 1) ? 0x1 : 0x0) & v7369))) | (((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7570)))
  t128 = concat(extract<63:8>(v7578), (((~(v7680) & ~(v7684)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((v7466 == 1) ? 0x1 : 0x0) & v7202))
  t130 = concat(0x0, ((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) | (((v7466 == 1) ? 0x1 : 0x0) & v7202)))
  t131 = zext<?>(v7702)
  t132 = zext<?>(v7711)
  t133 = concat(extract<63:8>(v7640), ((v7725 == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v7640), (((v7725 == 1) ? 0x1 : 0x0) & ((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) | (((v7466 == 1) ? 0x1 : 0x0) & v7202))))
  t135 = concat(extract<63:8>(v7640), ((((v7725 == 1) ? 0x1 : 0x0) & ((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) | (((v7466 == 1) ? 0x1 : 0x0) & v7202))) | (((~(v7680) & ~(v7684)) == 1) ? 0x1 : 0x0)))
  t136 = concat(extract<63:8>(v7640), (((((v7725 == 1) ? 0x1 : 0x0) & ((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) | (((v7466 == 1) ? 0x1 : 0x0) & v7202))) | (((~(v7680) & ~(v7684)) == 1) ? 0x1 : 0x0)) ^ (((((v7653 == 1) ? 0x1 : 0x0) & ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) | (((v7393 == 1) ? 0x1 : 0x0) & v7369))) | (((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7570))))
  t137 = zext<?>(v7751)
  t138 = (v7752 << 0x3f)
  t139 = ((extract<0:0>((v7550 >> 0x3f)) == 0) ? v7550 : (v7550 & (v7550 - 0x8000000000000000)))
  t140 = (v7762 - v7764)
  t141 = (v7766 + v7754)
  t142 = (v7792 - v7784)
  t143 = zext<?>(v7843)
  t144 = zext<?>(v7846)
  t145 = zext<?>(v7854)
  t146 = zext<?>(v7857)
  t147 = zext<?>(v7865)
  t148 = zext<?>(v7874)
  t149 = zext<?>(v7877)
  t150 = zext<?>(v7885)
  t151 = zext<?>(v7894)
  t152 = zext<?>(v7897)
  t153 = zext<?>(v7906)
  t154 = (v7914 >> 0x1f)
  t155 = zext<?>(v7923)
  t156 = zext<?>(v7926)
  t157 = (v7934 >> 0x1e)
  t158 = zext<?>(v7945)
  t159 = concat(0x0, (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7984)
  t161 = zext<?>(v7995)
  t162 = zext<?>(v8004)
  t163 = (v8005 << 0x1f)
  t164 = (v7907 | v8015)
  t165 = zext<?>(v8029)
  t166 = zext<?>(v8037)
  t167 = (v7936 >> 0x3d)
  t168 = zext<?>(v8052)
  t169 = zext<?>(v8061)
  t170 = concat(0x7fffff, ((v8075 == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, ((((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0)))
  t172 = concat(0x7fffff, (((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x7fffff, ((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) | ((((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0))))
  t174 = concat(0x7fffff, (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) | ((((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8045)))
  t175 = concat(extract<63:8>(v7587), (extract<7:0>(v7587) + zext<?>(v8130)))
  t176 = (v8144 & v8022)
  t177 = (v8146 - v7058)
  t178 = concat(extract<63:8>(v7587), ((extract<7:0>(v7587) + zext<?>(v8130)) - (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) | ((((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8045))))
  t179 = concat(extract<63:8>(v7587), (((extract<7:0>(v7587) + zext<?>(v8130)) - (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) | ((((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8045))) + 0x1))
  t180 = zext<?>(v8177)
  t181 = (v8178 << 0x3e)
  t182 = (v8153 + v8180)
  t183 = (v8268 - v8270)
  t184 = (v8272 * v8316)
  t185 = (v8323 + v8270)
  t186 = (v8335 - v3153)
  t187 = (v8345 + v8337)
  t188 = (v8347 * v8316)
  t189 = (v8379 * v8293)
  t190 = (v8369 + v8381)
  t191 = (v8397 - v8385)
  t192 = (v8414 + v8404)
  t193 = (v8371 - v8428)
  t194 = (v8446 - v8412)
  t195 = (v8485 + v8477)
  t196 = concat(extract<63:8>(v8359), 0x1)
  t197 = (v8778 * v8780)
  t198 = (v8780 - v8771)
  t199 = (v8786 + v8794)
  t200 = (v8796 * v8293)
  t201 = (v8771 + v8798)
  t202 = (v8782 - v8802)
  t203 = (v8810 + v8794)
  t204 = (v8786 - v8840)
  t205 = (v7982 - v8832)
  t206 = (v8856 + v8794)
  t207 = (v8878 + v8794)
  t208 = (v8964 + v8956)
  t209 = (v8999 - v9001)
  t210 = (v9023 - v9015)
  t211 = (v9037 - v9015)
  t212 = (v9057 + v9055)
  t213 = (v9015 + v2792)
  t214 = (v9083 + v9075)
  t215 = (v9116 * v8293)
  t216 = (v9122 * v8293)
  t217 = (v9128 + v9124)
  t218 = (v9150 + v9142)
  t219 = (v9172 + v9164)
  t220 = (v9194 + v9186)
  t221 = (v9216 + v9208)
  t222 = (v9238 + v9230)
  t223 = (v9118 + v2996)
  t224 = (v9300 + v8639)
  t225 = (v9316 + v9308)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2403)
  t290 = extract<55:48>(v2403)
  t291 = extract<47:40>(v2403)
  t292 = extract<39:32>(v2403)
  t293 = extract<31:24>(v2403)
  t294 = extract<23:16>(v2403)
  t295 = extract<15:8>(v2403)
  t296 = extract<63:56>(v2059)
  t297 = extract<55:48>(v2059)
  t298 = extract<47:40>(v2059)
  t299 = extract<39:32>(v2059)
  t300 = extract<31:24>(v2059)
  t301 = extract<23:16>(v2059)
  t302 = extract<15:8>(v2059)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v2805)
  t311 = extract<55:48>(v2805)
  t312 = extract<47:40>(v2805)
  t313 = extract<39:32>(v2805)
  t314 = extract<31:24>(v2805)
  t315 = extract<23:16>(v2805)
  t316 = extract<15:8>(v2805)
  t317 = extract<63:56>(v2935)
  t318 = extract<55:48>(v2935)
  t319 = extract<47:40>(v2935)
  t320 = extract<39:32>(v2935)
  t321 = extract<31:24>(v2935)
  t322 = extract<23:16>(v2935)
  t323 = extract<15:8>(v2935)
  t324 = extract<63:56>(v2983)
  t325 = extract<55:48>(v2983)
  t326 = extract<47:40>(v2983)
  t327 = extract<39:32>(v2983)
  t328 = extract<31:24>(v2983)
  t329 = extract<23:16>(v2983)
  t330 = extract<15:8>(v2983)
  t331 = extract<63:56>(v3009)
  t332 = extract<55:48>(v3009)
  t333 = extract<47:40>(v3009)
  t334 = extract<39:32>(v3009)
  t335 = extract<31:24>(v3009)
  t336 = extract<23:16>(v3009)
  t337 = extract<15:8>(v3009)
  t338 = extract<63:56>(v3035)
  t339 = extract<55:48>(v3035)
  t340 = extract<47:40>(v3035)
  t341 = extract<39:32>(v3035)
  t342 = extract<31:24>(v3035)
  t343 = extract<23:16>(v3035)
  t344 = extract<15:8>(v3035)
  t345 = extract<63:56>(v3074)
  t346 = extract<55:48>(v3074)
  t347 = extract<47:40>(v3074)
  t348 = extract<39:32>(v3074)
  t349 = extract<31:24>(v3074)
  t350 = extract<23:16>(v3074)
  t351 = extract<15:8>(v3074)
  t352 = extract<63:56>(v2981)
  t353 = extract<55:48>(v2981)
  t354 = extract<47:40>(v2981)
  t355 = extract<39:32>(v2981)
  t356 = extract<31:24>(v2981)
  t357 = extract<23:16>(v2981)
  t358 = extract<15:8>(v2981)
  t359 = extract<63:56>(v5546)
  t360 = extract<55:48>(v5546)
  t361 = extract<47:40>(v5546)
  t362 = extract<39:32>(v5546)
  t363 = extract<31:24>(v5546)
  t364 = extract<23:16>(v5546)
  t365 = extract<15:8>(v5546)
  t366 = (v5641 - v5648)
  t367 = (extract<31:0>(v5660) & extract<31:0>(v5588))
  t368 = extract<63:56>(v5663)
  t369 = extract<55:48>(v5663)
  t370 = extract<47:40>(v5663)
  t371 = extract<39:32>(v5663)
  t372 = extract<31:24>(v5662)
  t373 = extract<23:16>(v5662)
  t374 = extract<15:8>(v5662)
  t375 = extract<63:56>(v6904)
  t376 = extract<55:48>(v6904)
  t377 = extract<47:40>(v6904)
  t378 = extract<39:32>(v6904)
  t379 = extract<31:24>(v6904)
  t380 = extract<23:16>(v6904)
  t381 = extract<15:8>(v6904)
  t382 = extract<31:0>(v6923)
  t383 = (v6925 & 0x400)
  t384 = (v6930 + v6930)
  t385 = extract<31:0>((v6923 + v6928))
  t386 = (v6947 - v6938)
  t387 = (extract<31:0>(v6974) & 0x6000000)
  t388 = extract<63:56>(v6997)
  t389 = extract<55:48>(v6997)
  t390 = extract<47:40>(v6997)
  t391 = extract<39:32>(v6997)
  t392 = extract<31:24>(v6997)
  t393 = extract<23:16>(v6997)
  t394 = extract<15:8>(v6997)
  t395 = extract<63:56>(v7018)
  t396 = extract<55:48>(v7018)
  t397 = extract<47:40>(v7018)
  t398 = extract<39:32>(v7018)
  t399 = extract<31:24>(v7018)
  t400 = extract<23:16>(v7018)
  t401 = extract<15:8>(v7018)
  t402 = extract<63:56>(v7058)
  t403 = extract<55:48>(v7058)
  t404 = extract<47:40>(v7058)
  t405 = extract<39:32>(v7058)
  t406 = extract<31:24>(v7058)
  t407 = extract<23:16>(v7058)
  t408 = extract<15:8>(v7058)
  t409 = extract<31:0>(v6950)
  t410 = (v7099 & 0x1fffff)
  t411 = (v6947 & 0x1fffff)
  t412 = (v6954 & 0x1fffff)
  t413 = extract<31:0>(v7137)
  t414 = (v7144 & 0x1fffff)
  t415 = (extract<31:0>(v7137) + 0x3000000)
  t416 = (v7102 - v7110)
  t417 = (v7118 - v7110)
  t418 = (((~(v7190) & ~(v7194)) == 1) ? 0x1 : 0x0)
  t419 = extract<31:0>(v7196)
  t420 = (v7155 + extract<31:0>(v7179))
  t421 = (v7205 - v6981)
  t422 = (v7216 - extract<31:0>(v7196))
  t423 = (extract<31:0>(v7252) & 0x30)
  t424 = (v7205 & 0x1fffff)
  t425 = (v7225 & 0x1fffff)
  t426 = extract<31:0>(v7294)
  t427 = (v7301 & 0x1fffff)
  t428 = extract<31:24>(v7304)
  t429 = extract<23:16>(v7304)
  t430 = extract<15:8>(v7304)
  t431 = extract<7:0>(v7304)
  t432 = (extract<31:0>(v7294) + 0x18)
  t433 = (v7147 - v7276)
  t434 = (((~(v7173) & ~(v7177)) == 1) ? 0x1 : 0x0)
  t435 = extract<31:0>(v7179)
  t436 = (0x3000000 + extract<31:0>(v7179))
  t437 = (v7372 & 0x1fffff)
  t438 = extract<31:0>(v7395)
  t439 = (v7397 & extract<31:0>(v7179))
  t440 = (v7400 | extract<31:0>(v7363))
  t441 = (v7284 - v7276)
  t442 = (v6981 + v7433)
  t443 = -(v7436)
  t444 = (v7445 & 0x1fffff)
  t445 = extract<31:0>(v7468)
  t446 = (v7479 & v7433)
  t447 = (v7482 | extract<31:0>(v7431))
  t448 = (v7339 + v7408)
  t449 = (v7498 & 0x1fffff)
  t450 = (v7498 - v7268)
  t451 = (v7517 - v7490)
  t452 = (0x1fffff & v7526)
  t453 = extract<31:0>(v7570)
  t454 = (v7304 - v7509)
  t455 = (v7408 + 0x18)
  t456 = (v7639 & 0x1fffff)
  t457 = (v7535 - v7509)
  t458 = (v7490 + v7268)
  t459 = -(v7702)
  t460 = (v7711 & 0x1fffff)
  t461 = (((((v7725 == 1) ? 0x1 : 0x0) & ((((~(v7425) & ~(v7429)) == 1) ? 0x1 : 0x0) | (((v7466 == 1) ? 0x1 : 0x0) & v7202))) | (((~(v7680) & ~(v7684)) == 1) ? 0x1 : 0x0)) ^ (((((v7653 == 1) ? 0x1 : 0x0) & ((((~(v7357) & ~(v7361)) == 1) ? 0x1 : 0x0) | (((v7393 == 1) ? 0x1 : 0x0) & v7369))) | (((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7570)))
  t462 = zext<?>(v7750)
  t463 = extract<63:56>(v7806)
  t464 = extract<55:48>(v7806)
  t465 = extract<47:40>(v7806)
  t466 = extract<39:32>(v7806)
  t467 = extract<31:24>(v7806)
  t468 = extract<23:16>(v7806)
  t469 = extract<15:8>(v7806)
  t470 = extract<31:0>(v7841)
  t471 = (v7843 & 0x7fffffff)
  t472 = (v7854 & 0x9a56f71)
  t473 = (v7857 + v7857)
  t474 = extract<31:0>((0x49a56f71 + v7841))
  t475 = (v7874 & 0x7fffffff)
  t476 = -(v7865)
  t477 = extract<31:0>((v7841 + v7886))
  t478 = (v7894 + 0x49a56f71)
  t479 = (v7897 & 0x7fffffff)
  t480 = extract<31:0>(v7916)
  t481 = (v7923 & 0x7fffffff)
  t482 = (extract<31:0>(v7938) & 0x72ce7cbb)
  t483 = (v7906 - v7877)
  t484 = (v7877 - v7846)
  t485 = ((extract<31:0>(v7916) + 0x79673e5d) + zext<?>(v7972))
  t486 = (v7984 - v7945)
  t487 = (v7995 - extract<31:0>(v7968))
  t488 = (v8004 & 0x7fffffff)
  t489 = (v7984 & 0x7fffffff)
  t490 = (v7945 + extract<31:0>(v7968))
  t491 = -(v8052)
  t492 = (v8061 & 0x7fffffff)
  t493 = (v8029 - v8037)
  t494 = (v8037 - v7926)
  t495 = (((extract<7:0>(v7587) + zext<?>(v8130)) - (((((~(v8088) & ~(v8092)) == 1) ? 0x1 : 0x0) | ((((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8045))) + 0x1)
  t496 = zext<?>(v8176)
  t497 = extract<63:56>(v8249)
  t498 = extract<55:48>(v8249)
  t499 = extract<47:40>(v8249)
  t500 = extract<39:32>(v8249)
  t501 = extract<31:24>(v8249)
  t502 = extract<23:16>(v8249)
  t503 = extract<15:8>(v8249)
  t504 = extract<63:56>(v8639)
  t505 = extract<55:48>(v8639)
  t506 = extract<47:40>(v8639)
  t507 = extract<39:32>(v8639)
  t508 = extract<31:24>(v8639)
  t509 = extract<23:16>(v8639)
  t510 = extract<15:8>(v8639)
  t511 = extract<63:56>(v8652)
  t512 = extract<55:48>(v8652)
  t513 = extract<47:40>(v8652)
  t514 = extract<39:32>(v8652)
  t515 = extract<31:24>(v8652)
  t516 = extract<23:16>(v8652)
  t517 = extract<15:8>(v8652)
  t518 = extract<63:56>(v8327)
  t519 = extract<55:48>(v8327)
  t520 = extract<47:40>(v8327)
  t521 = extract<39:32>(v8327)
  t522 = extract<31:24>(v8327)
  t523 = extract<23:16>(v8327)
  t524 = extract<15:8>(v8327)
  t525 = extract<63:56>(v8359)
  t526 = extract<55:48>(v8359)
  t527 = extract<47:40>(v8359)
  t528 = extract<39:32>(v8359)
  t529 = extract<31:24>(v8359)
  t530 = extract<23:16>(v8359)
  t531 = extract<15:8>(v8359)
  t532 = extract<63:56>(v8535)
  t533 = extract<55:48>(v8535)
  t534 = extract<47:40>(v8535)
  t535 = extract<39:32>(v8535)
  t536 = extract<31:24>(v8535)
  t537 = extract<23:16>(v8535)
  t538 = extract<15:8>(v8535)
  t539 = extract<63:56>(v8980)
  t540 = extract<55:48>(v8980)
  t541 = extract<47:40>(v8980)
  t542 = extract<39:32>(v8980)
  t543 = extract<31:24>(v8980)
  t544 = extract<23:16>(v8980)
  t545 = extract<15:8>(v8980)
  t546 = extract<63:56>(v9097)
  t547 = extract<55:48>(v9097)
  t548 = extract<47:40>(v9097)
  t549 = extract<39:32>(v9097)
  t550 = extract<31:24>(v9097)
  t551 = extract<23:16>(v9097)
  t552 = extract<15:8>(v9097)
  t553 = extract<7:0>(v9384)
  t554 = (0x2 * extract<7:0>(v9384))
  t555 = (0x3 * extract<7:0>(v9384))
  t556 = (0x4 * extract<7:0>(v9384))
  t557 = (0x5 * extract<7:0>(v9384))
  t558 = (0x6 * extract<7:0>(v9384))
  t559 = (0x7 * extract<7:0>(v9384))
  t560 = (0x8 * extract<7:0>(v9384))
  t561 = (0x9 * extract<7:0>(v9384))
  t562 = (0xa * extract<7:0>(v9384))
  t563 = (0xb * extract<7:0>(v9384))
  t564 = (0xc * extract<7:0>(v9384))
  t565 = (0xd * extract<7:0>(v9384))
  t566 = (0xe * extract<7:0>(v9384))
  t567 = (0xf * extract<7:0>(v9384))
  t568 = (0x10 * extract<7:0>(v9384))
  t569 = (0x11 * extract<7:0>(v9384))
  t570 = (0x12 * extract<7:0>(v9384))
  t571 = (0x13 * extract<7:0>(v9384))
  t572 = (0x14 * extract<7:0>(v9384))
  t573 = (0x15 * extract<7:0>(v9384))
  t574 = (0x16 * extract<7:0>(v9384))
  t575 = (0x17 * extract<7:0>(v9384))
  t576 = (0x18 * extract<7:0>(v9384))
  t577 = (0x19 * extract<7:0>(v9384))
  t578 = (0x1a * extract<7:0>(v9384))
  t579 = (0x1b * extract<7:0>(v9384))
  t580 = (0x1c * extract<7:0>(v9384))
  t581 = (0x1d * extract<7:0>(v9384))
  t582 = (0x1e * extract<7:0>(v9384))
  t583 = (0x1f * extract<7:0>(v9384))
  t584 = (0x20 * extract<7:0>(v9384))
  t585 = (0x21 * extract<7:0>(v9384))
  t586 = (0x22 * extract<7:0>(v9384))
  t587 = (0x23 * extract<7:0>(v9384))
  t588 = (0x24 * extract<7:0>(v9384))
  t589 = (0x25 * extract<7:0>(v9384))
  t590 = (0x26 * extract<7:0>(v9384))
  t591 = (0x27 * extract<7:0>(v9384))
  t592 = (0x28 * extract<7:0>(v9384))
  t593 = (0x29 * extract<7:0>(v9384))
  t594 = (0x2a * extract<7:0>(v9384))
  t595 = (0x2b * extract<7:0>(v9384))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402057c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414e0c78: mov rbp, rsp
    rbp = v2770;

    // 0x1414e0c82: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414e0c8d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414e0c96: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1414e0cd1: mov r9, rdx
    r9 = v2863;

    // 0x1414e0cd4: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1414e0cee: mov r10, rax
    r10 = v2886;

    // 0x1414e0cfe: mov rax, rdi
    rax = v2818;

    // 0x1414e0d08: mov rdx, rdi
    rdx = v2901;

    // 0x1414e0d0b: mov r11, rdi
    r11 = v2901;

    // 0x1414e0d11: mov rdi, rdx
    rdi = v2907;

    // 0x1414e0d24: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1414e0d37: add rsi, r8
    rsi = v2952;

    // 0x1414e0d46: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1414e0d4b: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1414e0d57: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1414e0d66: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1414e0d75: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1414e0d84: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1414e0db1: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1414e0ddb: mov rdi, rdx
    rdi = v2907;

    // 0x1414e0df2: mov rbx, r10
    rbx = v2888;

    // 0x1414e0df8: add rsi, r8
    rsi = v3135;

    // 0x1414e0e54: imul rdi, rcx
    rdi = v3224;

    // 0x1414e0e7a: mov rcx, r14
    rcx = v2867;

    // 0x1414e0fe6: sub rdi, rsi
    rdi = v3724;

    // 0x1414e1012: add rsi, r11
    rsi = v2905;

    // 0x1414e1092: sub rdx, rsi
    rdx = v3920;

    // 0x1414e10a2: add rsi, r11
    rsi = v2905;

    // 0x1414e10a5: mov rdi, r11
    rdi = v2905;

    // 0x1414e10b8: mov rcx, r14
    rcx = v2867;

    // 0x1414e10ce: mov r11, rcx
    r11 = v3970;

    // 0x1414e10df: mov r10, r13
    r10 = v3964;

    // 0x1414e10e9: mov rcx, r10
    rcx = v4019;

    // 0x1414e10f0: mov rdx, r10
    rdx = v4019;

    // 0x1414e1118: mov r10, r13
    r10 = v3964;

    // 0x1414e1122: mov rcx, r10
    rcx = v4080;

    // 0x1414e1129: mov r8, r10
    r8 = v4080;

    // 0x1414e1147: mov r10, r13
    r10 = v3964;

    // 0x1414e1151: mov rcx, r10
    rcx = v4138;

    // 0x1414e1158: mov r15, r10
    r15 = v4138;

    // 0x1414e118a: mov r9, rsi
    r9 = v3966;

    // 0x1414e1190: mov rsi, rdi
    rsi = v3958;

    // 0x1414e11a7: mov r15, r13
    r15 = v3964;

    // 0x1414e11b1: mov rcx, r15
    rcx = v4253;

    // 0x1414e11bf: mov r12, r15
    r12 = v4253;

    // 0x1414e1212: mov r11, r13
    r11 = v3964;

    // 0x1414e1215: mov r15, r13
    r15 = v3964;

    // 0x1414e121f: mov rcx, r15
    rcx = v4372;

    // 0x1414e1226: mov r8, r15
    r8 = v4372;

    // 0x1414e123a: mov rdi, r13
    rdi = v3964;

    // 0x1414e1244: mov rcx, rdi
    rcx = v4412;

    // 0x1414e124b: mov r13, rdi
    r13 = v4412;

    // 0x1414e1252: shr r13, cl
    r13 = v4427;

    // 0x1414e1273: mov r12, rcx
    r12 = v4472;

    // 0x1414e1287: mov r10, r11
    r10 = v4361;

    // 0x1414e1295: mov rcx, r10
    rcx = v4514;

    // 0x1414e129c: mov r15, r10
    r15 = v4514;

    // 0x1414e12d0: add r14, r9
    r14 = v4216;

    // 0x1414e12d3: mov r13, qword ptr [rbp - 0x38]
    r13 = v3133;

    // 0x1414e12db: add rsi, r14
    rsi = v4224;

    // 0x1414e1300: mov rcx, r11
    rcx = v4665;

    // 0x1414e1307: mov r12, r11
    r12 = v4665;

    // 0x1414e130e: shr r12, cl
    r12 = v4680;

    // 0x1414e133e: mov r8, rcx
    r8 = v4736;

    // 0x1414e1345: add rdx, r9
    rdx = v4216;

    // 0x1414e1348: sub rdx, r14
    rdx = v4760;

    // 0x1414e134b: mov r15, rdx
    r15 = v4768;

    // 0x1414e135b: mov r10, qword ptr [rbp - 0x48]
    r10 = v3970;

    // 0x1414e137c: mov r14, rax
    r14 = v2899;

    // 0x1414e137f: mov rax, qword ptr [rbp - 0x28]
    rax = v2867;

    // 0x1414e13be: add rcx, rdi
    rcx = v4840;

    // 0x1414e13c5: add rdx, rdi
    rdx = v4840;

    // 0x1414e13cf: mov r8, r13
    r8 = v4615;

    // 0x1414e13d2: sub rdx, rcx
    rdx = v4891;

    // 0x1414e13d5: add r9, rcx
    r9 = v4899;

    // 0x1414e13d8: mov r10, qword ptr [rbp - 0x68]
    r10 = v2865;

    // 0x1414e13e0: add r9, rdx
    r9 = v4921;

    // 0x1414e13ea: mov r9, qword ptr [rbp - 0x88]
    r9 = v3022;

    // 0x1414e13f1: mov rcx, r9
    rcx = v4954;

    // 0x1414e1402: mov rax, rcx
    rax = v4958;

    // 0x1414e1408: mov rsi, rax
    rsi = v4969;

    // 0x1414e142b: mov rbx, r9
    rbx = v4954;

    // 0x1414e143b: add rax, rsi
    rax = v4974;

    // 0x1414e144d: add rsi, rsi
    rsi = v5045;

    // 0x1414e145a: lea rcx, [rax + rdi]
    rcx = v5060;

    // 0x1414e145e: mov r9, rcx
    r9 = v5062;

    // 0x1414e1461: sub rcx, rsi
    rcx = v5062;

    // 0x1414e146a: mov rsi, rax
    rsi = v5027;

    // 0x1414e14be: mov rax, qword ptr [rbp - 0xa0]
    rax = v2996;

    // 0x1414e14df: mov r13, r14
    r13 = v4816;

    // 0x1414e14e9: sub rdx, rcx
    rdx = v5247;

    // 0x1414e14fd: add rdi, rsi
    rdi = v5181;

    // 0x1414e1500: add rdi, rcx
    rdi = v5281;

    // 0x1414e1514: mov r12, qword ptr [rbp - 0x60]
    r12 = v2983;

    // 0x1414e1518: mov rsi, r12
    rsi = v5310;

    // 0x1414e151b: xor rsi, rax
    rsi = t1;

    // 0x1414e151e: imul rsi, rax
    rsi = t2;

    // 0x1414e1522: mov rcx, rsi
    rcx = v5321;

    // 0x1414e1525: shr rcx, 0x3c
    rcx = t3;

    // 0x1414e1529: mov rdx, rsi
    rdx = v5321;

    // 0x1414e152c: shr rdx, 0x20
    rdx = t4;

    // 0x1414e1530: shr rdx, cl
    rdx = t5;

    // 0x1414e153d: mov r9, r12
    r9 = v5310;

    // 0x1414e1540: xor r9, rdi
    r9 = t6;

    // 0x1414e1543: imul r9, rdi
    r9 = t7;

    // 0x1414e1547: mov rcx, r9
    rcx = v5361;

    // 0x1414e154a: shr rcx, 0x3c
    rcx = t8;

    // 0x1414e154e: mov r10, r9
    r10 = v5361;

    // 0x1414e1551: shr r10, 0x20
    r10 = t9;

    // 0x1414e1555: shr r10, cl
    r10 = t10;

    // 0x1414e1558: xor rdx, rsi
    rdx = t11;

    // 0x1414e155b: imul rdx, rax
    rdx = t12;

    // 0x1414e155f: xor r10, r9
    r10 = t13;

    // 0x1414e1562: imul r10, rdi
    r10 = t14;

    // 0x1414e1570: mov rdi, r12
    rdi = v5310;

    // 0x1414e1573: xor rdi, rsi
    rdi = t15;

    // 0x1414e1576: imul rdi, rsi
    rdi = t16;

    // 0x1414e157a: mov rcx, rdi
    rcx = v5423;

    // 0x1414e157d: shr rcx, 0x3c
    rcx = t17;

    // 0x1414e1581: mov rax, rdi
    rax = v5423;

    // 0x1414e1584: shr rax, 0x20
    rax = t18;

    // 0x1414e1588: shr rax, cl
    rax = t19;

    // 0x1414e158b: xor rax, rdi
    rax = t20;

    // 0x1414e158e: imul rax, rsi
    rax = t21;

    // 0x1414e1592: xor rax, rdx
    rax = t22;

    // 0x1414e159f: mov rdi, r12
    rdi = v5310;

    // 0x1414e15a2: xor rdi, rsi
    rdi = t23;

    // 0x1414e15a5: imul rdi, rsi
    rdi = t24;

    // 0x1414e15a9: mov rcx, rdi
    rcx = v5481;

    // 0x1414e15ac: shr rcx, 0x3c
    rcx = t25;

    // 0x1414e15b0: mov r9, rdi
    r9 = v5481;

    // 0x1414e15b3: shr r9, 0x20
    r9 = t26;

    // 0x1414e15b7: shr r9, cl
    r9 = t27;

    // 0x1414e15c4: xor rcx, rax
    rcx = t28;

    // 0x1414e15c7: xor r9, rdi
    r9 = t29;

    // 0x1414e15ca: imul r9, rsi
    r9 = t30;

    // 0x1414e15ce: xor r9, rdx
    r9 = t31;

    // 0x1414e15db: xor rdi, r9
    rdi = t32;

    // 0x1414e15de: xor r10, rdx
    r10 = t33;

    // 0x1414e15f2: add r11, r10
    r11 = t34;

    // 0x1414e15f7: or rdi, rcx
    rdi = t35;

    // 0x1414e15fa: sete sil
    rsi = t36;

    // 0x1414e1608: mov r9, r12
    r9 = v5310;

    // 0x1414e160b: xor r9, rdi
    r9 = t37;

    // 0x1414e160e: imul r9, rdi
    r9 = t38;

    // 0x1414e1612: mov rcx, r9
    rcx = v5601;

    // 0x1414e1615: shr rcx, 0x3c
    rcx = t39;

    // 0x1414e1619: mov r10, r9
    r10 = v5601;

    // 0x1414e161c: shr r10, 0x20
    r10 = t40;

    // 0x1414e1620: shr r10, cl
    r10 = t41;

    // 0x1414e1623: xor r10, r9
    r10 = t42;

    // 0x1414e1626: imul r10, rdi
    r10 = t43;

    // 0x1414e162a: xor r10, rdx
    r10 = t44;

    // 0x1414e163f: sete cl
    rcx = t45;

    // 0x1414e1642: and ecx, esi
    rcx = t46;

    // 0x1414e1644: mov rax, rcx
    rax = v5663;

    // 0x1414e1658: mov r15, rbx
    r15 = v5002;

    // 0x1414e165b: mov r10, rbx
    r10 = v5002;

    // 0x1414e165e: xor r10, r9
    r10 = v5683;

    // 0x1414e1665: mov rcx, r10
    rcx = v5696;

    // 0x1414e166c: mov rsi, r10
    rsi = v5696;

    // 0x1414e1680: mov r14, rbx
    r14 = v5002;

    // 0x1414e1683: xor r14, rdi
    r14 = v5725;

    // 0x1414e168a: mov rcx, r14
    rcx = v5736;

    // 0x1414e1691: mov rdx, r14
    rdx = v5736;

    // 0x1414e16c3: mov rdi, rbx
    rdi = v5002;

    // 0x1414e16c6: xor rdi, rsi
    rdi = v5803;

    // 0x1414e16cd: mov rcx, rdi
    rcx = v5814;

    // 0x1414e16d4: mov r10, rdi
    r10 = v5814;

    // 0x1414e16f5: imul r11, rax
    r11 = t47;

    // 0x1414e1703: mov rbx, r8
    rbx = v4911;

    // 0x1414e1716: sub rsi, r11
    rsi = t48;

    // 0x1414e172e: mov r10, r15
    r10 = v5685;

    // 0x1414e1731: xor r10, r9
    r10 = v5930;

    // 0x1414e1738: mov rcx, r10
    rcx = v5941;

    // 0x1414e173f: mov r14, r10
    r14 = v5941;

    // 0x1414e1777: mov r10, r15
    r10 = v5685;

    // 0x1414e177a: xor r10, rax
    r10 = v6016;

    // 0x1414e1781: mov rcx, r10
    rcx = v6027;

    // 0x1414e1788: mov r14, r10
    r14 = v6027;

    // 0x1414e17a7: add rsi, r11
    rsi = v5870;

    // 0x1414e17aa: sub r14, rsi
    r14 = t49;

    // 0x1414e17b7: add rax, r14
    rax = t50;

    // 0x1414e17c4: mov r10, qword ptr [rbp - 0x40]
    r10 = v4361;

    // 0x1414e17c8: mov rdi, r10
    rdi = v6122;

    // 0x1414e17d2: mov rcx, rdi
    rcx = v6133;

    // 0x1414e17d9: mov r9, rdi
    r9 = v6133;

    // 0x1414e17e3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4325;

    // 0x1414e17fc: add rax, rsi
    rax = v6094;

    // 0x1414e17ff: sub r9, rax
    r9 = t51;

    // 0x1414e180c: add rdx, r9
    rdx = t52;

    // 0x1414e181d: sub rsi, rax
    rsi = t53;

    // 0x1414e1820: sub rsi, rdx
    rsi = v6236;

    // 0x1414e182d: mov r8, r10
    r8 = v6122;

    // 0x1414e1837: mov rcx, r8
    rcx = v6263;

    // 0x1414e183e: mov r9, r8
    r9 = v6263;

    // 0x1414e1845: shr r9, cl
    r9 = v6278;

    // 0x1414e1856: mov r13, qword ptr [rbp - 0x68]
    r13 = v2865;

    // 0x1414e1868: sub r9, rax
    r9 = t54;

    // 0x1414e186b: sub r9, rdx
    r9 = v6338;

    // 0x1414e186e: sub r9, rsi
    r9 = v6346;

    // 0x1414e187b: add rdi, r9
    rdi = t55;

    // 0x1414e1888: mov r10, r15
    r10 = v5685;

    // 0x1414e188b: xor r10, r9
    r10 = v6372;

    // 0x1414e1892: mov rcx, r10
    rcx = v6383;

    // 0x1414e1899: mov r8, r10
    r8 = v6383;

    // 0x1414e18ad: mov rbx, r15
    rbx = v5685;

    // 0x1414e18b0: xor rbx, r11
    rbx = v6412;

    // 0x1414e18b7: mov rcx, rbx
    rcx = v6423;

    // 0x1414e18be: mov r14, rbx
    r14 = v6423;

    // 0x1414e18d6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4736;

    // 0x1414e190a: mov r10, r15
    r10 = v5685;

    // 0x1414e190d: xor r10, r9
    r10 = v6533;

    // 0x1414e1914: mov rcx, r10
    rcx = v6544;

    // 0x1414e191b: mov r11, r10
    r11 = v6544;

    // 0x1414e195a: mov r10, r15
    r10 = v5685;

    // 0x1414e195d: mov r12, r15
    r12 = v5685;

    // 0x1414e1960: xor r10, r9
    r10 = v6628;

    // 0x1414e1967: mov rcx, r10
    rcx = v6641;

    // 0x1414e196e: mov r11, r10
    r11 = v6641;

    // 0x1414e19a7: mov r10, r12
    r10 = v6632;

    // 0x1414e19aa: xor r10, r9
    r10 = v6716;

    // 0x1414e19b1: mov rcx, r10
    rcx = v6727;

    // 0x1414e19b8: mov r11, r10
    r11 = v6727;

    // 0x1414e19ca: mov rbx, rcx
    rbx = v6765;

    // 0x1414e19e2: mov rcx, r11
    rcx = v6796;

    // 0x1414e19e5: sub rcx, rax
    rcx = t56;

    // 0x1414e19e8: sub rcx, rdx
    rcx = v6816;

    // 0x1414e19eb: sub rcx, rsi
    rcx = v6824;

    // 0x1414e19ee: sub rcx, rdi
    rcx = v6832;

    // 0x1414e19fb: add r8, rcx
    r8 = t57;

    // 0x1414e19fe: add rax, qword ptr [rbp - 0x98]
    rax = t58;

    // 0x1414e1a05: add rax, rdx
    rax = v6858;

    // 0x1414e1a08: add rax, rsi
    rax = v6866;

    // 0x1414e1a0b: add rax, rdi
    rax = v6874;

    // 0x1414e1a18: add rcx, rax
    rcx = t59;

    // 0x1414e1a1f: add rcx, r8
    rcx = v6892;

    // 0x1414e1a29: mov rax, qword ptr [rbp - 0x60]
    rax = v2983;

    // 0x1414e1a2d: mov ecx, eax
    rcx = t60;

    // 0x1414e1a2f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2968;

    // 0x1414e1a36: and ecx, esi
    rcx = t61;

    // 0x1414e1a38: add ecx, ecx
    rcx = t62;

    // 0x1414e1a3a: lea edi, [rax + rsi]
    rdi = t63;

    // 0x1414e1a3d: mov r15, rax
    r15 = v6923;

    // 0x1414e1a40: mov eax, edi
    rax = t63;

    // 0x1414e1a42: sub edi, ecx
    rdi = t64;

    // 0x1414e1a44: mov rcx, rsi
    rcx = v6928;

    // 0x1414e1a4b: mov rdx, r15
    rdx = v6950;

    // 0x1414e1a4e: shr rdx, 0x14
    rdx = t65;

    // 0x1414e1a52: and edx, ecx
    rdx = t66;

    // 0x1414e1a5e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2805;

    // 0x1414e1a62: imul r9, rcx
    r9 = t67;

    // 0x1414e1a66: sub rcx, rsi
    rcx = t68;

    // 0x1414e1a6d: mov r8, qword ptr [rbp - 0x90]
    r8 = v5663;

    // 0x1414e1a74: imul r8, rcx
    r8 = t69;

    // 0x1414e1a7f: lea rcx, [r8 + rsi]
    rcx = t70;

    // 0x1414e1a83: sub r9, rcx
    r9 = t71;

    // 0x1414e1a92: add rcx, r9
    rcx = v7033;

    // 0x1414e1a99: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6164;

    // 0x1414e1a9d: or rcx, qword ptr [rbp - 0x48]
    rcx = v6058;

    // 0x1414e1aab: mov ebx, r15d
    rbx = t72;

    // 0x1414e1aae: and ebx, r14d
    rbx = t73;

    // 0x1414e1ab1: and eax, r14d
    rax = t74;

    // 0x1414e1ab4: and edi, r14d
    rdi = t75;

    // 0x1414e1ab7: mov rcx, rsi
    rcx = v6928;

    // 0x1414e1abe: mov r9, r15
    r9 = v6950;

    // 0x1414e1ac1: shr r9, 0x15
    r9 = t76;

    // 0x1414e1ac5: mov r8d, r9d
    r8 = t77;

    // 0x1414e1ac8: and r8d, r14d
    r8 = t78;

    // 0x1414e1acb: add r9d, ecx
    r9 = t79;

    // 0x1414e1ad3: seta r12b
    r12 = t80;

    // 0x1414e1adb: seta bl
    rbx = t81;

    // 0x1414e1ae1: add r9d, r12d
    r9 = t82;

    // 0x1414e1ae4: mov r10d, r9d
    r10 = t82;

    // 0x1414e1ae7: sub r9d, edx
    r9 = t83;

    // 0x1414e1aea: sub r9d, ebx
    r9 = t84;

    // 0x1414e1aed: mov r11d, r9d
    r11 = t84;

    // 0x1414e1af0: shl r9, 0x15
    r9 = t85;

    // 0x1414e1af4: or rdi, r9
    rdi = t86;

    // 0x1414e1af7: mov r13, r15
    r13 = v6950;

    // 0x1414e1afa: shr r13, 0x29
    r13 = t87;

    // 0x1414e1afe: mov rax, rsi
    rax = v6928;

    // 0x1414e1b05: and r13d, eax
    r13 = t88;

    // 0x1414e1b08: and r10d, r14d
    r10 = t89;

    // 0x1414e1b0b: and r11d, r14d
    r11 = t90;

    // 0x1414e1b0e: mov rax, r15
    rax = v6950;

    // 0x1414e1b11: shr rax, 0x2a
    rax = t91;

    // 0x1414e1b15: mov ebx, eax
    rbx = t92;

    // 0x1414e1b17: and ebx, r14d
    rbx = t93;

    // 0x1414e1b1d: mov r9, rsi
    r9 = v6928;

    // 0x1414e1b2b: add eax, r9d
    rax = t94;

    // 0x1414e1b34: seta r15b
    r15 = t95;

    // 0x1414e1b3c: add ecx, r12d
    rcx = t96;

    // 0x1414e1b48: sete r8b
    r8 = t97;

    // 0x1414e1b4c: mov ebx, r8d
    rbx = t98;

    // 0x1414e1b4f: and ebx, r12d
    rbx = t99;

    // 0x1414e1b52: or ebx, r15d
    rbx = t100;

    // 0x1414e1b5b: seta r12b
    r12 = t101;

    // 0x1414e1b5f: mov ecx, dword ptr [rbp - 0x2c]
    rcx = t102;

    // 0x1414e1b62: add edx, ecx
    rdx = t103;

    // 0x1414e1b64: neg edx
    rdx = t104;

    // 0x1414e1b6f: sete r9b
    r9 = t105;

    // 0x1414e1b7d: and rdx, rdi
    rdx = t106;

    // 0x1414e1b80: mov edi, r9d
    rdi = t107;

    // 0x1414e1b83: and edi, ecx
    rdi = t108;

    // 0x1414e1b85: or edi, r12d
    rdi = t109;

    // 0x1414e1b88: add eax, ebx
    rax = t110;

    // 0x1414e1b8a: mov r11d, eax
    r11 = t110;

    // 0x1414e1b8d: and r11d, r14d
    r11 = t111;

    // 0x1414e1b90: sub eax, r13d
    rax = t112;

    // 0x1414e1b93: sub eax, edi
    rax = t113;

    // 0x1414e1b95: and r14d, eax
    r14 = t114;

    // 0x1414e1b98: shl rax, 0x2a
    rax = t115;

    // 0x1414e1b9c: or rdx, rax
    rdx = t116;

    // 0x1414e1b9f: mov rax, rsi
    rax = v6928;

    // 0x1414e1ba6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2983;

    // 0x1414e1baa: mov r10, rcx
    r10 = v7566;

    // 0x1414e1bad: shr r10, 0x3f
    r10 = t117;

    // 0x1414e1bb1: xor eax, r10d
    rax = t118;

    // 0x1414e1bb4: mov r10, rcx
    r10 = v7566;

    // 0x1414e1bb7: shr r10, 0x3e
    r10 = t119;

    // 0x1414e1bc2: xor esi, eax
    rsi = t118;

    // 0x1414e1bc8: seta al
    rax = t120;

    // 0x1414e1bcb: and r8b, byte ptr [rbp - 0x6c]
    r8 = t121;

    // 0x1414e1bcf: or r15b, r8b
    r15 = t122;

    // 0x1414e1bd2: add ebx, dword ptr [rbp - 0xa8]
    rbx = t123;

    // 0x1414e1bde: sete cl
    rcx = t124;

    // 0x1414e1be1: and cl, r15b
    rcx = t125;

    // 0x1414e1be4: or cl, al
    rcx = t126;

    // 0x1414e1be6: xor cl, sil
    rcx = t127;

    // 0x1414e1bec: seta al
    rax = t128;

    // 0x1414e1bef: and r9b, byte ptr [rbp - 0x2c]
    r9 = t129;

    // 0x1414e1bf3: or r12b, r9b
    r12 = t130;

    // 0x1414e1bf6: add edi, r13d
    rdi = t131;

    // 0x1414e1bf9: neg edi
    rdi = t132;

    // 0x1414e1c01: sete bl
    rbx = t133;

    // 0x1414e1c04: and bl, r12b
    rbx = t134;

    // 0x1414e1c07: or bl, al
    rbx = t135;

    // 0x1414e1c09: xor bl, cl
    rbx = t136;

    // 0x1414e1c0b: movzx eax, bl
    rax = t137;

    // 0x1414e1c0e: shl rax, 0x3f
    rax = t138;

    // 0x1414e1c12: btr rdx, 0x3f
    rdx = t139;

    // 0x1414e1c17: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7058;

    // 0x1414e1c1b: sub rdx, rsi
    rdx = t140;

    // 0x1414e1c1e: add rdx, rax
    rdx = t141;

    // 0x1414e1c21: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7043;

    // 0x1414e1c28: add rcx, qword ptr [rbp - 0xb8]
    rcx = v7018;

    // 0x1414e1c2f: mov r8, qword ptr [rbp - 0x10]
    r8 = v6997;

    // 0x1414e1c33: sub r8, rcx
    r8 = t142;

    // 0x1414e1c3b: sub r8, rdx
    r8 = v7794;

    // 0x1414e1c47: lea rcx, [rsi + rdx]
    rcx = v7764;

    // 0x1414e1c4b: add rcx, r8
    rcx = v7829;

    // 0x1414e1c53: mov r11, qword ptr [rbp - 0x60]
    r11 = v2983;

    // 0x1414e1c57: mov edi, r11d
    rdi = t143;

    // 0x1414e1c5a: and edi, ebx
    rdi = t144;

    // 0x1414e1c5c: mov eax, r11d
    rax = t145;

    // 0x1414e1c5f: and eax, 0x9a56f71
    rax = t146;

    // 0x1414e1c64: add eax, eax
    rax = t147;

    // 0x1414e1c66: lea r15d, [r11 + 0x49a56f71]
    r15 = t148;

    // 0x1414e1c6d: and r15d, ebx
    r15 = t149;

    // 0x1414e1c70: neg eax
    rax = t150;

    // 0x1414e1c72: lea esi, [r11 + rax]
    rsi = t151;

    // 0x1414e1c76: add esi, 0x49a56f71
    rsi = t152;

    // 0x1414e1c7c: and esi, ebx
    rsi = t153;

    // 0x1414e1c7e: mov r9, r11
    r9 = v7841;

    // 0x1414e1c81: shr r9, 0x1f
    r9 = t154;

    // 0x1414e1c85: mov eax, r9d
    rax = t155;

    // 0x1414e1c88: and eax, ebx
    rax = t156;

    // 0x1414e1c8a: mov r14, r11
    r14 = v7841;

    // 0x1414e1c8d: mov r13, r11
    r13 = v7841;

    // 0x1414e1c90: shr r14, 0x1e
    r14 = t157;

    // 0x1414e1c94: and r14d, 0x72ce7cbb
    r14 = t158;

    // 0x1414e1ca1: seta r11b
    r11 = t159;

    // 0x1414e1ca8: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4621;

    // 0x1414e1caf: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5012;

    // 0x1414e1cb6: mov rdi, qword ptr [r15 + rdi]
    rdi = v3850;

    // 0x1414e1cba: adc r9d, 0x79673e5d
    r9 = t160;

    // 0x1414e1cc1: mov r15d, r9d
    r15 = t160;

    // 0x1414e1cc4: sub r15d, r14d
    r15 = t161;

    // 0x1414e1cc7: sub r15d, r11d
    r15 = t162;

    // 0x1414e1cca: mov r12d, r15d
    r12 = t162;

    // 0x1414e1ccd: shl r15, 0x1f
    r15 = t163;

    // 0x1414e1cd1: or rsi, r15
    rsi = t164;

    // 0x1414e1cd4: and r12d, ebx
    r12 = t165;

    // 0x1414e1cd7: and r9d, ebx
    r9 = t166;

    // 0x1414e1cda: shr r13, 0x3d
    r13 = t167;

    // 0x1414e1cde: add r14d, r11d
    r14 = t168;

    // 0x1414e1ce1: neg r14d
    r14 = t169;

    // 0x1414e1ceb: sete bl
    rbx = t170;

    // 0x1414e1cee: and r11b, bl
    r11 = t171;

    // 0x1414e1cf4: seta bl
    rbx = t172;

    // 0x1414e1d01: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4935;

    // 0x1414e1d08: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5289;

    // 0x1414e1d13: or bl, r11b
    rbx = t173;

    // 0x1414e1d16: add bl, r13b
    rbx = t174;

    // 0x1414e1d1c: adc r10b, 0
    r10 = t175;

    // 0x1414e1d2a: and rax, rsi
    rax = t176;

    // 0x1414e1d2d: sub rax, qword ptr [rbp - 0x38]
    rax = t177;

    // 0x1414e1d31: sub r10b, bl
    r10 = t178;

    // 0x1414e1d34: inc r10b
    r10 = t179;

    // 0x1414e1d37: movzx esi, r10b
    rsi = t180;

    // 0x1414e1d3b: shl rsi, 0x3e
    rsi = t181;

    // 0x1414e1d3f: add rax, rsi
    rax = t182;

    // 0x1414e1d42: sub rax, rdx
    rax = v8187;

    // 0x1414e1d45: sub rax, r8
    rax = v8195;

    // 0x1414e1d48: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7806;

    // 0x1414e1d4c: sub rdx, r8
    rdx = v8211;

    // 0x1414e1d4f: mov r12, qword ptr [rbp - 0x50]
    r12 = v6476;

    // 0x1414e1d57: add rcx, rax
    rcx = v7831;

    // 0x1414e1d5a: sub rdx, rax
    rdx = v8213;

    // 0x1414e1d5d: mov r13, qword ptr [rbp - 0x40]
    r13 = v6765;

    // 0x1414e1d65: add rdx, rcx
    rdx = v8227;

    // 0x1414e1d6c: mov r9, qword ptr [rbp - 0x150]
    r9 = v2935;

    // 0x1414e1d73: mov rax, qword ptr [rbp - 0x140]
    rax = v3035;

    // 0x1414e1d7a: sub r9, rax
    r9 = t183;

    // 0x1414e1d7d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7079;

    // 0x1414e1d81: or rcx, qword ptr [rbp - 0x28]
    rcx = v5889;

    // 0x1414e1d85: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6321;

    // 0x1414e1d89: mov rdx, rbx
    rdx = v8289;

    // 0x1414e1d8c: mov r15, qword ptr [rbp - 0x90]
    r15 = v5663;

    // 0x1414e1d93: or rdx, r15
    rdx = v8293;

    // 0x1414e1d96: or rdx, r13
    rdx = v8295;

    // 0x1414e1d99: or rdx, r12
    rdx = v8302;

    // 0x1414e1d9c: or rdx, rcx
    rdx = v8309;

    // 0x1414e1d9f: imul r9, rdx
    r9 = t184;

    // 0x1414e1da3: add r9, rax
    r9 = t185;

    // 0x1414e1da6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3009;

    // 0x1414e1dad: sub rsi, qword ptr [rbp - 0x130]
    rsi = t186;

    // 0x1414e1dbe: add rax, rsi
    rax = t187;

    // 0x1414e1dc1: imul rax, rdx
    rax = t188;

    // 0x1414e1dc5: add rax, qword ptr [rbp - 0x138]
    rax = v8355;

    // 0x1414e1dcc: mov r10, qword ptr [rbp - 0x88]
    r10 = v3022;

    // 0x1414e1dd3: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5181;

    // 0x1414e1ddd: mov rdx, r10
    rdx = v8371;

    // 0x1414e1de0: imul rdx, r15
    rdx = t189;

    // 0x1414e1de4: add r8, rdx
    r8 = t190;

    // 0x1414e1df1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5245;

    // 0x1414e1dfb: sub rsi, r8
    rsi = t191;

    // 0x1414e1dfe: mov r11, r8
    r11 = v8385;

    // 0x1414e1e0b: add r8, rsi
    r8 = t192;

    // 0x1414e1e12: add rdx, r8
    rdx = v8381;

    // 0x1414e1e15: sub r10, rdx
    r10 = t193;

    // 0x1414e1e25: sub rcx, r11
    rcx = t194;

    // 0x1414e1e28: lea rdx, [r11 + r8]
    rdx = v8412;

    // 0x1414e1e2c: sub rcx, r8
    rcx = v8453;

    // 0x1414e1e2f: mov rsi, r10
    rsi = v8436;

    // 0x1414e1e36: sub rcx, rsi
    rcx = v8463;

    // 0x1414e1e43: add r8, rcx
    r8 = t195;

    // 0x1414e1e46: add rdx, rsi
    rdx = v8461;

    // 0x1414e1e49: sub r10, rsi
    r10 = v8436;

    // 0x1414e1e50: add rdx, r8
    rdx = v8495;

    // 0x1414e1e53: sub r10, r8
    r10 = v8503;

    // 0x1414e1e5a: add r10, rdx
    r10 = v8515;

    // 0x1414e1e5d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3061;

    // 0x1414e1e75: mov r8, qword ptr [rbp - 0x178]
    r8 = v3048;

    // 0x1414e1e9e: mov r11, qword ptr [rbp - 0x110]
    r11 = v4714;

    // 0x1414e1ebf: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1414e1ec6: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6904;

    // 0x1414e1ed1: mov r13, qword ptr [rbp - 0x10]
    r13 = v8249;

    // 0x1414e1eef: setne al
    rax = t196;

    // 0x1414e1ef2: or al, sil
    rax = t196;

    // 0x1414e1ef5: and al, bl
    rax = t196;

    // 0x1414e1efa: or rax, rdx
    rax = v8714;

    // 0x1414e1efd: imul r8, rax
    r8 = v8575;

    // 0x1414e1f01: imul rax, rcx
    rax = v8567;

    // 0x1414e1f3a: mov rax, qword ptr [rbp - 0x180]
    rax = v3074;

    // 0x1414e1f41: imul rsi, rax
    rsi = t197;

    // 0x1414e1f45: sub rax, rcx
    rax = t198;

    // 0x1414e1f52: lea r8, [rax + rdx]
    r8 = t199;

    // 0x1414e1f56: imul r8, r15
    r8 = t200;

    // 0x1414e1f5a: add rcx, r8
    rcx = t201;

    // 0x1414e1f5d: sub rsi, rcx
    rsi = t202;

    // 0x1414e1f60: add rsi, rdx
    rsi = t203;

    // 0x1414e1f63: mov r9, qword ptr [rbp - 0x28]
    r9 = v5889;

    // 0x1414e1f6b: add rcx, rsi
    rcx = v8802;

    // 0x1414e1f6e: add rsi, r8
    rsi = v8798;

    // 0x1414e1f71: sub rax, rsi
    rax = t204;

    // 0x1414e1f74: sub rdi, rcx
    rdi = t205;

    // 0x1414e1f77: add rdi, rdx
    rdi = t206;

    // 0x1414e1f7a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7079;

    // 0x1414e1f82: sub rax, rsi
    rax = v8848;

    // 0x1414e1f85: add rax, rdx
    rax = t207;

    // 0x1414e1f88: sub rdi, rsi
    rdi = v8864;

    // 0x1414e1f8b: add rsi, rcx
    rsi = v8832;

    // 0x1414e1f8e: mov rcx, rax
    rcx = v8886;

    // 0x1414e1f91: mov r10, qword ptr [rbp - 0x20]
    r10 = v6321;

    // 0x1414e1f99: sub rdi, rcx
    rdi = v8894;

    // 0x1414e1f9c: sub rax, rcx
    rax = v8886;

    // 0x1414e1f9f: add rsi, rcx
    rsi = v8902;

    // 0x1414e1fa2: mov r14, qword ptr [rbp - 0x50]
    r14 = v6476;

    // 0x1414e1faa: sub rax, rdi
    rax = v8926;

    // 0x1414e1fad: add rsi, rdi
    rsi = v8934;

    // 0x1414e1fba: add rcx, rsi
    rcx = t208;

    // 0x1414e1fbd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6765;

    // 0x1414e1fc5: add rcx, rax
    rcx = v8966;

    // 0x1414e1fda: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5546;

    // 0x1414e1fe1: sub rax, rcx
    rax = t209;

    // 0x1414e1fe8: add rax, rcx
    rax = v9001;

    // 0x1414e1ff5: sub rcx, rax
    rcx = t210;

    // 0x1414e1ffc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6796;

    // 0x1414e2003: sub rdx, rax
    rdx = t211;

    // 0x1414e2006: sub rdx, rcx
    rdx = v9039;

    // 0x1414e2009: mov rsi, rdx
    rsi = v9047;

    // 0x1414e2016: add rdx, rsi
    rdx = t212;

    // 0x1414e2019: add rax, qword ptr [rbp - 0x98]
    rax = t213;

    // 0x1414e2020: add rax, rcx
    rax = v9067;

    // 0x1414e202d: add rcx, rax
    rcx = t214;

    // 0x1414e2034: add rcx, rdx
    rcx = v9085;

    // 0x1414e2049: imul rax, r15
    rax = t215;

    // 0x1414e2057: imul rdx, r15
    rdx = t216;

    // 0x1414e2065: add rcx, rdx
    rcx = t217;

    // 0x1414e206c: sub rdx, rcx
    rdx = v9124;

    // 0x1414e2079: add rsi, rdx
    rsi = t218;

    // 0x1414e2081: sub rdx, rsi
    rdx = v9142;

    // 0x1414e208e: add rdi, rdx
    rdi = t219;

    // 0x1414e2096: sub rdx, rdi
    rdx = v9164;

    // 0x1414e20a3: add r8, rdx
    r8 = t220;

    // 0x1414e20aa: sub rdx, r8
    rdx = v9186;

    // 0x1414e20b7: add r9, rdx
    r9 = t221;

    // 0x1414e20be: sub rdx, r9
    rdx = v9208;

    // 0x1414e20cb: add r10, rdx
    r10 = t222;

    // 0x1414e20d2: add rax, qword ptr [rbp - 0xa0]
    rax = t223;

    // 0x1414e20d9: add rax, rcx
    rax = v9252;

    // 0x1414e20dc: add rax, rsi
    rax = v9260;

    // 0x1414e20df: add rax, rdi
    rax = v9268;

    // 0x1414e20e2: add rax, r8
    rax = v9276;

    // 0x1414e20e5: add rax, r9
    rax = v9284;

    // 0x1414e20e8: add rax, r10
    rax = v9292;

    // 0x1414e20eb: add rax, r11
    rax = t224;

    // 0x1414e20f8: add rcx, rax
    rcx = t225;

    // 0x1414e2102: pop rbp
    rbp = v2057;

    // 0x140488d79: mov rsp, r12
    rsp = v8637;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8652;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8327;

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
    r9 = v8359;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8535;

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
    rdx = v8980;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140488d89: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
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
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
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
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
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
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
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
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef97 = t289;
    *(uint8_t*)0x7fff001fef96 = t290;
    *(uint8_t*)0x7fff001fef95 = t291;
    *(uint8_t*)0x7fff001fef94 = t292;
    *(uint8_t*)0x7fff001fef93 = t293;
    *(uint8_t*)0x7fff001fef92 = t294;
    *(uint8_t*)0x7fff001fef91 = t295;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t296;
    *(uint8_t*)0x7fff001fef9e = t297;
    *(uint8_t*)0x7fff001fef9d = t298;
    *(uint8_t*)0x7fff001fef9c = t299;
    *(uint8_t*)0x7fff001fef9b = t300;
    *(uint8_t*)0x7fff001fef9a = t301;
    *(uint8_t*)0x7fff001fef99 = t302;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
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

    // 0x14049dd90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402057d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402057e7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414e0c77: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414e0c86: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc;
    *(uint8_t*)0x7fff001fed9e = 0xcb;
    *(uint8_t*)0x7fff001fed9d = 0x64;
    *(uint8_t*)0x7fff001fed9c = 0xb3;
    *(uint8_t*)0x7fff001fed9b = 0xba;
    *(uint8_t*)0x7fff001fed9a = 0x3a;
    *(uint8_t*)0x7fff001fed99 = 0x78;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1414e0c92: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1414e0ca8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x67595a0c3a2848cf;

    // 0x1414e0cab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1414e0cb9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf9e99d1fc895db79;

    // 0x1414e0ccb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x67595a0c3a2848d0;

    // 0x1414e0ce8: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf9e99d1fc895db7a;

    // 0x1414e0d29: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t317;
    *(uint8_t*)0x7fff001fece6 = t318;
    *(uint8_t*)0x7fff001fece5 = t319;
    *(uint8_t*)0x7fff001fece4 = t320;
    *(uint8_t*)0x7fff001fece3 = t321;
    *(uint8_t*)0x7fff001fece2 = t322;
    *(uint8_t*)0x7fff001fece1 = t323;
    *(uint64_t*)0x7fff001fece0 = v2935;

    // 0x1414e0d3f: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2968;

    // 0x1414e0d53: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t324;
    *(uint8_t*)0x7fff001fedd6 = t325;
    *(uint8_t*)0x7fff001fedd5 = t326;
    *(uint8_t*)0x7fff001fedd4 = t327;
    *(uint8_t*)0x7fff001fedd3 = t328;
    *(uint8_t*)0x7fff001fedd2 = t329;
    *(uint8_t*)0x7fff001fedd1 = t330;
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x1414e0d5f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2996;

    // 0x1414e0d6e: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t331;
    *(uint8_t*)0x7fff001fecde = t332;
    *(uint8_t*)0x7fff001fecdd = t333;
    *(uint8_t*)0x7fff001fecdc = t334;
    *(uint8_t*)0x7fff001fecdb = t335;
    *(uint8_t*)0x7fff001fecda = t336;
    *(uint8_t*)0x7fff001fecd9 = t337;
    *(uint64_t*)0x7fff001fecd8 = v3009;

    // 0x1414e0d7d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3022;

    // 0x1414e0d8c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t338;
    *(uint8_t*)0x7fff001fecf6 = t339;
    *(uint8_t*)0x7fff001fecf5 = t340;
    *(uint8_t*)0x7fff001fecf4 = t341;
    *(uint8_t*)0x7fff001fecf3 = t342;
    *(uint8_t*)0x7fff001fecf2 = t343;
    *(uint8_t*)0x7fff001fecf1 = t344;
    *(uint64_t*)0x7fff001fecf0 = v3035;

    // 0x1414e0d9b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3048;

    // 0x1414e0daa: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3061;

    // 0x1414e0db9: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t345;
    *(uint8_t*)0x7fff001fecb6 = t346;
    *(uint8_t*)0x7fff001fecb5 = t347;
    *(uint8_t*)0x7fff001fecb4 = t348;
    *(uint8_t*)0x7fff001fecb3 = t349;
    *(uint8_t*)0x7fff001fecb2 = t350;
    *(uint8_t*)0x7fff001fecb1 = t351;
    *(uint64_t*)0x7fff001fecb0 = v3074;

    // 0x1414e0dca: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001ff027 = t352;
    *(uint8_t*)0x7fff001ff026 = t353;
    *(uint8_t*)0x7fff001ff025 = t354;
    *(uint8_t*)0x7fff001ff024 = t355;
    *(uint8_t*)0x7fff001ff023 = t356;
    *(uint8_t*)0x7fff001ff022 = t357;
    *(uint8_t*)0x7fff001ff021 = t358;
    *(uint64_t*)0x7fff001ff020 = v2981;

    // 0x1414e0e08: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x80;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0x56;
    *(uint8_t*)0x7fff001fed04 = 0xe1;
    *(uint8_t*)0x7fff001fed03 = 0x76;
    *(uint8_t*)0x7fff001fed02 = 0x36;
    *(uint8_t*)0x7fff001fed01 = 0xa2;
    *(uint64_t*)0x7fff001fed00 = v3153;

    // 0x1414e0e1c: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3173;

    // 0x1414e0e2d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3173;

    // 0x1414e0e7d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2867;

    // 0x1414e0eb2: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0xf7;
    *(uint8_t*)0x7fff001fecee = 0x11;
    *(uint8_t*)0x7fff001feced = 0x11;
    *(uint8_t*)0x7fff001fecec = 0x25;
    *(uint8_t*)0x7fff001feceb = 0xf7;
    *(uint8_t*)0x7fff001fecea = 0x6c;
    *(uint8_t*)0x7fff001fece9 = 0xf9;
    *(uint64_t*)0x7fff001fece8 = v3333;

    // 0x1414e0ec8: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xaa;
    *(uint8_t*)0x7fff001fecd6 = 0x6f;
    *(uint8_t*)0x7fff001fecd5 = 0x9d;
    *(uint8_t*)0x7fff001fecd4 = 0x86;
    *(uint8_t*)0x7fff001fecd3 = 0xa5;
    *(uint8_t*)0x7fff001fecd2 = 0xdc;
    *(uint8_t*)0x7fff001fecd1 = 0xe4;
    *(uint64_t*)0x7fff001fecd0 = v3360;

    // 0x1414e0ed3: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3379;

    // 0x1414e0fab: movdqu xmmword ptr [rdi + r11], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0xaa6f9d86a5dce426;

    // 0x1414e0fce: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3133;

    // 0x1414e1019: mov word ptr [r8 + rsi], dx
    *(uint16_t*)0x7fff001fec90 = 0xf078;

    // 0x1414e1055: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2865;

    // 0x1414e105d: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fec97 = 0x64;
    *(uint8_t*)0x7fff001fec96 = 0x90;
    *(uint8_t*)0x7fff001fec95 = 0x5e;
    *(uint8_t*)0x7fff001fec94 = 0xa6;
    *(uint8_t*)0x7fff001fec93 = 0x62;
    *(uint8_t*)0x7fff001fec92 = 0x3b;
    *(uint8_t*)0x7fff001fec91 = 0x94;
    *(uint64_t*)0x7fff001fec90 = v3850;

    // 0x1414e10d1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3970;

    // 0x1414e1179: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4065;

    // 0x1414e11b8: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1414e11dd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x52c692c97f1ff6b7;

    // 0x1414e1276: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x3f;
    *(uint8_t*)0x7fff001fed1e = 0x7e;
    *(uint8_t*)0x7fff001fed1d = 0x4e;
    *(uint8_t*)0x7fff001fed1c = 0xfb;
    *(uint8_t*)0x7fff001fed1b = 0x2e;
    *(uint8_t*)0x7fff001fed1a = 0xfe;
    *(uint8_t*)0x7fff001fed19 = 0x60;
    *(uint64_t*)0x7fff001fed18 = v4472;

    // 0x1414e128a: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4361;

    // 0x1414e12b0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4448;

    // 0x1414e12c1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xbf;
    *(uint8_t*)0x7fff001fed16 = 0x9e;
    *(uint8_t*)0x7fff001fed15 = 0x5a;
    *(uint8_t*)0x7fff001fed14 = 0x4b;
    *(uint8_t*)0x7fff001fed13 = 0xc0;
    *(uint8_t*)0x7fff001fed12 = 0xae;
    *(uint8_t*)0x7fff001fed11 = 0x6e;
    *(uint64_t*)0x7fff001fed10 = v4574;

    // 0x1414e12c8: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4325;

    // 0x1414e12de: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xec;
    *(uint64_t*)0x7fff001fed30 = v4621;

    // 0x1414e1328: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xdd;
    *(uint8_t*)0x7fff001fed26 = 0xfe;
    *(uint8_t*)0x7fff001fed25 = 0xe8;
    *(uint8_t*)0x7fff001fed24 = 0x22;
    *(uint8_t*)0x7fff001fed23 = 0x23;
    *(uint8_t*)0x7fff001fed22 = 0x83;
    *(uint8_t*)0x7fff001fed21 = 0x41;
    *(uint64_t*)0x7fff001fed20 = v4714;

    // 0x1414e1341: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4736;

    // 0x1414e13e3: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x8c;
    *(uint8_t*)0x7fff001fed46 = 0xf3;
    *(uint8_t*)0x7fff001fed45 = 0x25;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0x1b;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x33;
    *(uint64_t*)0x7fff001fed40 = v4935;

    // 0x1414e1434: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5012;

    // 0x1414e1489: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414e1492: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414e14c8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x92;
    *(uint8_t*)0x7fff001fed4e = 0x3a;
    *(uint8_t*)0x7fff001fed4d = 0xce;
    *(uint8_t*)0x7fff001fed4c = 0x79;
    *(uint8_t*)0x7fff001fed4b = 0x2e;
    *(uint8_t*)0x7fff001fed4a = 0xcd;
    *(uint8_t*)0x7fff001fed49 = 0xb7;
    *(uint64_t*)0x7fff001fed48 = v5181;

    // 0x1414e1503: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x92;
    *(uint8_t*)0x7fff001fed5e = 0x3a;
    *(uint8_t*)0x7fff001fed5d = 0xce;
    *(uint8_t*)0x7fff001fed5c = 0x79;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0xcd;
    *(uint8_t*)0x7fff001fed59 = 0xb7;
    *(uint64_t*)0x7fff001fed58 = v5289;

    // 0x1414e15e1: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t359;
    *(uint8_t*)0x7fff001fed3e = t360;
    *(uint8_t*)0x7fff001fed3d = t361;
    *(uint8_t*)0x7fff001fed3c = t362;
    *(uint8_t*)0x7fff001fed3b = t363;
    *(uint8_t*)0x7fff001fed3a = t364;
    *(uint8_t*)0x7fff001fed39 = t365;
    *(uint64_t*)0x7fff001fed38 = v5546;

    // 0x1414e1637: cmp r10, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x1414e1642: and ecx, esi
    *(bytes<0>*)<sym> = t367;

    // 0x1414e1647: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v5663;

    // 0x1414e16f9: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x6;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x3;
    *(uint8_t*)0x7fff001fed6c = 0x4a;
    *(uint8_t*)0x7fff001fed6b = 0x94;
    *(uint8_t*)0x7fff001fed6a = 0x40;
    *(uint8_t*)0x7fff001fed69 = 0x29;
    *(uint64_t*)0x7fff001fed68 = v5245;

    // 0x1414e1708: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5889;

    // 0x1414e1766: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5bd1279afb7aeb5;

    // 0x1414e1799: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6058;

    // 0x1414e17e9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6164;

    // 0x1414e1860: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6321;

    // 0x1414e18dd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6476;

    // 0x1414e18f4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xebd85d86927f6fe4;

    // 0x1414e18fd: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1414e1942: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcdcd884c23a53bf9;

    // 0x1414e194c: mov dword ptr [rbp - 0x78], r9d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1414e198f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c1506f519f7bd26;

    // 0x1414e1999: mov dword ptr [rbp - 0x74], r9d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1414e19cd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6765;

    // 0x1414e19db: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xc1;
    *(uint8_t*)0x7fff001fed66 = 0x68;
    *(uint8_t*)0x7fff001fed65 = 0xa8;
    *(uint8_t*)0x7fff001fed64 = 0x93;
    *(uint8_t*)0x7fff001fed63 = 0x69;
    *(uint8_t*)0x7fff001fed62 = 0x9e;
    *(uint8_t*)0x7fff001fed61 = 0xb0;
    *(uint64_t*)0x7fff001fed60 = v6796;

    // 0x1414e1a22: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t375;
    *(uint8_t*)0x7fff001fed76 = t376;
    *(uint8_t*)0x7fff001fed75 = t377;
    *(uint8_t*)0x7fff001fed74 = t378;
    *(uint8_t*)0x7fff001fed73 = t379;
    *(uint8_t*)0x7fff001fed72 = t380;
    *(uint8_t*)0x7fff001fed71 = t381;
    *(uint64_t*)0x7fff001fed70 = v6904;

    // 0x1414e1a2d: mov ecx, eax
    *(bytes<0>*)<sym> = t382;

    // 0x1414e1a36: and ecx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1414e1a38: add ecx, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1414e1a3a: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t385;

    // 0x1414e1a42: sub edi, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x1414e1a52: and edx, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x1414e1a69: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t388;
    *(uint8_t*)0x7fff001fee26 = t389;
    *(uint8_t*)0x7fff001fee25 = t390;
    *(uint8_t*)0x7fff001fee24 = t391;
    *(uint8_t*)0x7fff001fee23 = t392;
    *(uint8_t*)0x7fff001fee22 = t393;
    *(uint8_t*)0x7fff001fee21 = t394;
    *(uint64_t*)0x7fff001fee20 = v6997;

    // 0x1414e1a78: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t395;
    *(uint8_t*)0x7fff001fed7e = t396;
    *(uint8_t*)0x7fff001fed7d = t397;
    *(uint8_t*)0x7fff001fed7c = t398;
    *(uint8_t*)0x7fff001fed7b = t399;
    *(uint8_t*)0x7fff001fed7a = t400;
    *(uint8_t*)0x7fff001fed79 = t401;
    *(uint64_t*)0x7fff001fed78 = v7018;

    // 0x1414e1a8b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7043;

    // 0x1414e1a95: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t402;
    *(uint8_t*)0x7fff001fedfe = t403;
    *(uint8_t*)0x7fff001fedfd = t404;
    *(uint8_t*)0x7fff001fedfc = t405;
    *(uint8_t*)0x7fff001fedfb = t406;
    *(uint8_t*)0x7fff001fedfa = t407;
    *(uint8_t*)0x7fff001fedf9 = t408;
    *(uint64_t*)0x7fff001fedf8 = v7058;

    // 0x1414e1aa1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7079;

    // 0x1414e1aab: mov ebx, r15d
    *(bytes<0>*)<sym> = t409;

    // 0x1414e1aae: and ebx, r14d
    *(bytes<0>*)<sym> = t410;

    // 0x1414e1ab1: and eax, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x1414e1ab4: and edi, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x1414e1ac5: mov r8d, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x1414e1ac8: and r8d, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x1414e1acb: add r9d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1414e1ad1: cmp ebx, eax
    *(bytes<0>*)<sym> = t416;

    // 0x1414e1ad9: cmp edi, eax
    *(bytes<0>*)<sym> = t417;

    // 0x1414e1ade: mov dword ptr [rbp - 0x2c], ebx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint32_t*)0x7fff001fee04 = t419;

    // 0x1414e1ae1: add r9d, r12d
    *(bytes<0>*)<sym> = t420;

    // 0x1414e1ae7: sub r9d, edx
    *(bytes<0>*)<sym> = t421;

    // 0x1414e1aea: sub r9d, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x1414e1b05: and r13d, eax
    *(bytes<0>*)<sym> = t423;

    // 0x1414e1b08: and r10d, r14d
    *(bytes<0>*)<sym> = t424;

    // 0x1414e1b0b: and r11d, r14d
    *(bytes<0>*)<sym> = t425;

    // 0x1414e1b15: mov ebx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1414e1b17: and ebx, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x1414e1b1a: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = t428;
    *(uint8_t*)0x7fff001fedc2 = t429;
    *(uint8_t*)0x7fff001fedc1 = t430;
    *(uint8_t*)0x7fff001fedc0 = t431;
    *(uint32_t*)0x7fff001fedc0 = v7304;

    // 0x1414e1b24: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7321;

    // 0x1414e1b2b: add eax, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x1414e1b31: cmp r8d, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x1414e1b38: mov dword ptr [rbp - 0x6c], r12d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t434;
    *(uint32_t*)0x7fff001fedc4 = t435;

    // 0x1414e1b3c: add ecx, r12d
    *(bytes<0>*)<sym> = t436;

    // 0x1414e1b42: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t437;

    // 0x1414e1b4c: mov ebx, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x1414e1b4f: and ebx, r12d
    *(bytes<0>*)<sym> = t439;

    // 0x1414e1b52: or ebx, r15d
    *(bytes<0>*)<sym> = t440;

    // 0x1414e1b58: cmp r11d, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x1414e1b5f: mov ecx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t419;

    // 0x1414e1b62: add edx, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x1414e1b64: neg edx
    *(bytes<0>*)<sym> = t443;

    // 0x1414e1b69: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t444;

    // 0x1414e1b80: mov edi, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x1414e1b83: and edi, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1414e1b85: or edi, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x1414e1b88: add eax, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x1414e1b8d: and r11d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x1414e1b90: sub eax, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x1414e1b93: sub eax, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1414e1b95: and r14d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1414e1bb1: xor eax, r10d
    *(bytes<0>*)<sym> = t453;

    // 0x1414e1bc4: cmp dword ptr [rbp - 0x70], r11d
    *(bytes<0>*)<sym> = t454;

    // 0x1414e1bd2: add ebx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t455;

    // 0x1414e1bd8: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t456;

    // 0x1414e1be9: cmp r14d, r11d
    *(bytes<0>*)<sym> = t457;

    // 0x1414e1bf6: add edi, r13d
    *(bytes<0>*)<sym> = t458;

    // 0x1414e1bf9: neg edi
    *(bytes<0>*)<sym> = t459;

    // 0x1414e1bfb: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t460;

    // 0x1414e1c0b: movzx eax, bl
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x1414e1c3e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
    *(uint64_t*)0x7fff001fee20 = v7806;

    // 0x1414e1c57: mov edi, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x1414e1c5a: and edi, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x1414e1c5c: mov eax, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x1414e1c5f: and eax, 0x9a56f71
    *(bytes<0>*)<sym> = t472;

    // 0x1414e1c64: add eax, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1414e1c66: lea r15d, [r11 + 0x49a56f71]
    *(bytes<0>*)<sym> = t474;

    // 0x1414e1c6d: and r15d, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1414e1c70: neg eax
    *(bytes<0>*)<sym> = t476;

    // 0x1414e1c72: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t477;

    // 0x1414e1c76: add esi, 0x49a56f71
    *(bytes<0>*)<sym> = t478;

    // 0x1414e1c7c: and esi, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1414e1c85: mov eax, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x1414e1c88: and eax, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1414e1c94: and r14d, 0x72ce7cbb
    *(bytes<0>*)<sym> = t482;

    // 0x1414e1c9e: cmp esi, r15d
    *(bytes<0>*)<sym> = t483;

    // 0x1414e1ca5: cmp r15d, edi
    *(bytes<0>*)<sym> = t484;

    // 0x1414e1cba: adc r9d, 0x79673e5d
    *(bytes<0>*)<sym> = t485;

    // 0x1414e1cc4: sub r15d, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x1414e1cc7: sub r15d, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x1414e1cd4: and r12d, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x1414e1cd7: and r9d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x1414e1cde: add r14d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x1414e1ce1: neg r14d
    *(bytes<0>*)<sym> = t491;

    // 0x1414e1ce4: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t492;

    // 0x1414e1cf1: cmp r12d, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x1414e1d0f: mov qword ptr [r14 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v8100;

    // 0x1414e1d19: cmp r9d, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1414e1d37: movzx esi, r10b
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x1414e1d68: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t497;
    *(uint8_t*)0x7fff001fee26 = t498;
    *(uint8_t*)0x7fff001fee25 = t499;
    *(uint8_t*)0x7fff001fee24 = t500;
    *(uint8_t*)0x7fff001fee23 = t501;
    *(uint8_t*)0x7fff001fee22 = t502;
    *(uint8_t*)0x7fff001fee21 = t503;
    *(uint64_t*)0x7fff001fee20 = v8249;

    // 0x1414e1ecd: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v8639;

    // 0x1414e1ed5: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v8652;

    // 0x1414e1eda: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v8327;

    // 0x1414e1edf: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v8359;

    // 0x1414e1ee7: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t532;
    *(uint8_t*)0x7fff001fef36 = t533;
    *(uint8_t*)0x7fff001fef35 = t534;
    *(uint8_t*)0x7fff001fef34 = t535;
    *(uint8_t*)0x7fff001fef33 = t536;
    *(uint8_t*)0x7fff001fef32 = t537;
    *(uint8_t*)0x7fff001fef31 = t538;
    *(uint64_t*)0x7fff001fef30 = v8535;

    // 0x1414e1f13: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8739;

    // 0x1414e1f1b: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8731;

    // 0x1414e1fc8: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v8980;

    // 0x1414e2037: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v9097;

    // 0x140488d7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x140488d81;

    // 0x140488d89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x140488d8d;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t553;
    *(uint8_t*)0x923ace792ecdb7f7 = t553;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t554;
    *(uint8_t*)0x923ace792ecdb7f7 = t554;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t555;
    *(uint8_t*)0x923ace792ecdb7f7 = t555;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t556;
    *(uint8_t*)0x923ace792ecdb7f7 = t556;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t557;
    *(uint8_t*)0x923ace792ecdb7f7 = t557;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t558;
    *(uint8_t*)0x923ace792ecdb7f7 = t558;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t559;
    *(uint8_t*)0x923ace792ecdb7f7 = t559;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t560;
    *(uint8_t*)0x923ace792ecdb7f7 = t560;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t561;
    *(uint8_t*)0x923ace792ecdb7f7 = t561;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t562;
    *(uint8_t*)0x923ace792ecdb7f7 = t562;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t563;
    *(uint8_t*)0x923ace792ecdb7f7 = t563;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t564;
    *(uint8_t*)0x923ace792ecdb7f7 = t564;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t565;
    *(uint8_t*)0x923ace792ecdb7f7 = t565;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t566;
    *(uint8_t*)0x923ace792ecdb7f7 = t566;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t567;
    *(uint8_t*)0x923ace792ecdb7f7 = t567;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t568;
    *(uint8_t*)0x923ace792ecdb7f7 = t568;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t569;
    *(uint8_t*)0x923ace792ecdb7f7 = t569;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t570;
    *(uint8_t*)0x923ace792ecdb7f7 = t570;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t571;
    *(uint8_t*)0x923ace792ecdb7f7 = t571;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t572;
    *(uint8_t*)0x923ace792ecdb7f7 = t572;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t573;
    *(uint8_t*)0x923ace792ecdb7f7 = t573;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t574;
    *(uint8_t*)0x923ace792ecdb7f7 = t574;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t575;
    *(uint8_t*)0x923ace792ecdb7f7 = t575;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t576;
    *(uint8_t*)0x923ace792ecdb7f7 = t576;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t577;
    *(uint8_t*)0x923ace792ecdb7f7 = t577;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t578;
    *(uint8_t*)0x923ace792ecdb7f7 = t578;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t579;
    *(uint8_t*)0x923ace792ecdb7f7 = t579;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t580;
    *(uint8_t*)0x923ace792ecdb7f7 = t580;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t581;
    *(uint8_t*)0x923ace792ecdb7f7 = t581;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t582;
    *(uint8_t*)0x923ace792ecdb7f7 = t582;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t583;
    *(uint8_t*)0x923ace792ecdb7f7 = t583;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t584;
    *(uint8_t*)0x923ace792ecdb7f7 = t584;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t585;
    *(uint8_t*)0x923ace792ecdb7f7 = t585;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t586;
    *(uint8_t*)0x923ace792ecdb7f7 = t586;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t587;
    *(uint8_t*)0x923ace792ecdb7f7 = t587;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t588;
    *(uint8_t*)0x923ace792ecdb7f7 = t588;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t589;
    *(uint8_t*)0x923ace792ecdb7f7 = t589;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t590;
    *(uint8_t*)0x923ace792ecdb7f7 = t590;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t591;
    *(uint8_t*)0x923ace792ecdb7f7 = t591;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t592;
    *(uint8_t*)0x923ace792ecdb7f7 = t592;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t593;
    *(uint8_t*)0x923ace792ecdb7f7 = t593;

    // 0x923ace792ecdb849: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t594;
    *(uint8_t*)0x923ace792ecdb7f7 = t594;

    // 0x923ace792ecdb84b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t595;
    *(uint8_t*)0x923ace792ecdb7f7 = t595;
```

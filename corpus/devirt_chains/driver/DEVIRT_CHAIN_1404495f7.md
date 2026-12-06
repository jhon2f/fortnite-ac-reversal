# Devirtualized pseudocode — chain driver_1404495f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404495f7` |
| seed | `0x80da7dc4ac766e1e` |
| insns_emulated | `1402` |
| expected_insns | `1257` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1246 |
| raw mem_writes | 1663 |
| stmts after lifting | 2909 |
| constant-only writes before fold | 1767 |
| constant-only writes after fold  | 1767 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 973 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3295 + v3099)
    t2 = (v4723 ^ v4719)
    t3 = (v4725 * v4719)
    t4 = (v4736 >> 0x3c)
    t5 = (v4745 >> 0x20)
    t6 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
    t7 = (v4754 ^ v4732)
    t8 = (v4769 * v4719)
    t9 = (v4782 ^ v4780)
   t10 = (v4784 * v4780)
   t11 = (v4795 >> 0x3c)
   t12 = (v4804 >> 0x20)
   t13 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t14 = (v4813 ^ v4791)
   t15 = (v4820 * v4780)
   t16 = (v4827 ^ v4776)
   t17 = (v4838 ^ v4831)
   t18 = (v4849 ^ v4847)
   t19 = (v4851 * v4847)
   t20 = (v4862 >> 0x3c)
   t21 = (v4871 >> 0x20)
   t22 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t23 = (v4880 ^ v4858)
   t24 = (v4887 * v4847)
   t25 = (v4894 ^ v4776)
   t26 = (v4907 ^ v4905)
   t27 = (v4909 * v4905)
   t28 = (v4920 >> 0x3c)
   t29 = (v4929 >> 0x20)
   t30 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t31 = (v4945 ^ v4898)
   t32 = (v4947 | v4840)
   t33 = (v4938 ^ v4916)
   t34 = (v4961 * v4905)
   t35 = (v4968 ^ v4776)
   t36 = (v4979 ^ v4972)
   t37 = (v4981 | v4954)
   t38 = concat(0x0, ((v5049 == 1) ? 0x1 : 0x0))
   t39 = (v5055 ^ v5053)
   t40 = (v5057 * v5053)
   t41 = (v5068 >> 0x3c)
   t42 = (v5077 >> 0x20)
   t43 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t44 = (v5086 ^ v5064)
   t45 = (v5093 * v5053)
   t46 = (v5100 ^ v4776)
   t47 = (v5142 ^ v5140)
   t48 = (v5144 * v5140)
   t49 = (v5155 >> 0x3c)
   t50 = (v5164 >> 0x20)
   t51 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t52 = (v5180 + v5132)
   t53 = (v5173 ^ v5151)
   t54 = (v5190 * v5140)
   t55 = (v5203 ^ v5201)
   t56 = (v5205 * v5201)
   t57 = (v5216 >> 0x3c)
   t58 = (v5225 >> 0x20)
   t59 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t60 = (v5234 ^ v5212)
   t61 = (v5241 * v5201)
   t62 = (v5197 ^ v5248)
   t63 = (v5345 ^ v5343)
   t64 = (v5347 * v5343)
   t65 = (v5358 >> 0x3c)
   t66 = (v5367 >> 0x20)
   t67 = (v5369 >> (zext<64>(extract<7:0>(v5360)) & 0x3f))
   t68 = (v5376 ^ v5354)
   t69 = (v5383 * v5343)
   t70 = (v5390 ^ v5248)
   t71 = concat(0xd63ee7ffd15122, ((v5409 == 1) ? 0x1 : 0x0))
   t72 = (v5419 ^ v5417)
   t73 = (v5421 * v5417)
   t74 = (v5432 >> 0x3c)
   t75 = (v5441 >> 0x20)
   t76 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
   t77 = (v5450 ^ v5428)
   t78 = (v5457 * v5417)
   t79 = (v5464 ^ v5248)
   t80 = concat(0x0, ((v5483 == 1) ? 0x1 : 0x0))
   t81 = (v4721 ^ v5491)
   t82 = (v5493 * v5491)
   t83 = (v5504 >> 0x3c)
   t84 = (v5513 >> 0x20)
   t85 = (v5515 >> (zext<64>(extract<7:0>(v5506)) & 0x3f))
   t86 = (v5522 ^ v5500)
   t87 = (v5529 * v5491)
   t88 = (v5536 ^ v5248)
   t89 = (v5592 + v5584)
   t90 = zext<?>(v5628)
   t91 = concat(extract<63:8>(v5629), (((v5409 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)))
   t92 = concat(extract<63:8>(v5629), ((((v5409 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)) & ((v5483 == 1) ? 0x1 : 0x0)))
   t93 = zext<?>(v5646)
   t94 = zext<?>(v5865)
   t95 = zext<?>(v5868)
   t96 = zext<?>(v5878)
   t97 = zext<?>(v5881)
   t98 = zext<?>(v5889)
   t99 = zext<?>(v5898)
  t100 = zext<?>(v5907)
  t101 = zext<?>(v5915)
  t102 = zext<?>(v5924)
  t103 = zext<?>(v5927)
  t104 = zext<?>(v5936)
  t105 = (v5944 >> 0x1f)
  t106 = zext<?>(v5953)
  t107 = zext<?>(v5956)
  t108 = (v5964 >> 0x1e)
  t109 = zext<?>(v5973)
  t110 = concat(0x0, (((~(v5990) & ~(v5994)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6006)
  t112 = zext<?>(v6017)
  t113 = zext<?>(v6026)
  t114 = (v6027 << 0x1f)
  t115 = (v5937 | v6037)
  t116 = zext<?>(v6051)
  t117 = zext<?>(v6059)
  t118 = (v6067 >> 0x3e)
  t119 = zext<?>(v6076)
  t120 = zext<?>(v6084)
  t121 = concat(extract<63:8>(v6085), ((v6098 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, ((((~(v5990) & ~(v5994)) == 1) ? 0x1 : 0x0) & ((v6098 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v6085), (((~(v6111) & ~(v6115)) == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v6085), ((((~(v6111) & ~(v6115)) == 1) ? 0x1 : 0x0) | ((((~(v5990) & ~(v5994)) == 1) ? 0x1 : 0x0) & ((v6098 == 1) ? 0x1 : 0x0))))
  t125 = concat(extract<63:8>(v6069), (extract<7:0>(v6069) + zext<?>(v6128)))
  t126 = concat(extract<63:8>(v6069), ((extract<7:0>(v6069) + zext<?>(v6128)) - (((((~(v6111) & ~(v6115)) == 1) ? 0x1 : 0x0) | ((((~(v5990) & ~(v5994)) == 1) ? 0x1 : 0x0) & ((v6098 == 1) ? 0x1 : 0x0))) + zext<?>(v6159))))
  t127 = (v6169 & v6044)
  t128 = zext<?>(v6187)
  t129 = (v6188 << 0x3e)
  t130 = (v6178 + v6190)
  t131 = -(v6282)
  t132 = zext<?>(v6320)
  t133 = zext<?>(v6323)
  t134 = zext<?>(v6331)
  t135 = zext<?>(v6342)
  t136 = zext<?>(v6347)
  t137 = zext<?>(v6355)
  t138 = zext<?>(v6364)
  t139 = zext<?>(v6367)
  t140 = zext<?>(v6376)
  t141 = (v6384 >> 0x1c)
  t142 = (v6393 >> 0x1b)
  t143 = zext<?>(v6404)
  t144 = concat(0x0, ((v6421 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6446)
  t147 = zext<?>(v6457)
  t148 = zext<?>(v6462)
  t149 = zext<?>(v6471)
  t150 = (v6472 << 0x1c)
  t151 = (v6377 | v6482)
  t152 = zext<?>(v6496)
  t153 = zext<?>(v6504)
  t154 = (v6514 >> 0x38)
  t155 = (v6512 >> 0x37)
  t156 = concat(extract<63:8>(v6523), (extract<7:0>(v6523) & 0xf3))
  t157 = concat(extract<63:8>(v6447), ((v6565 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v6421 == 1) ? 0x1 : 0x0) & ((v6565 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v6447), ((v6580 == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v6447), (((v6580 == 1) ? 0x1 : 0x0) | (((v6421 == 1) ? 0x1 : 0x0) & ((v6565 == 1) ? 0x1 : 0x0))))
  t161 = concat(extract<63:8>(v6497), (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6605)
  t163 = concat(0x92ccc, ((v6612 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, (((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)) | (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, ((((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)) | (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6523) & 0xf3)))
  t167 = concat(extract<63:8>(v6447), ((((v6580 == 1) ? 0x1 : 0x0) | (((v6421 == 1) ? 0x1 : 0x0) & ((v6565 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6516)))
  t168 = concat(0x356b, (0xff * zext<16>(((((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)) | (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6523) & 0xf3)))))
  t169 = concat(extract<63:8>(v6447), (((((v6580 == 1) ? 0x1 : 0x0) | (((v6421 == 1) ? 0x1 : 0x0) & ((v6565 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6516)) + extract<7:0>((0xff * zext<16>(((((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)) | (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6523) & 0xf3)))))))
  t170 = concat(extract<63:8>(v6447), ((((((v6580 == 1) ? 0x1 : 0x0) | (((v6421 == 1) ? 0x1 : 0x0) & ((v6565 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6516)) + extract<7:0>((0xff * zext<16>(((((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)) | (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6523) & 0xf3)))))) + 0x79))
  t171 = zext<?>(v6669)
  t172 = (v6670 << 0x38)
  t173 = (v6489 & v6679)
  t174 = (v6681 | v6672)
  t175 = (v6688 + v6310)
  t176 = (v6310 + v2818)
  t177 = (v6902 - v6688)
  t178 = (v6912 + v6688)
  t179 = (v6935 - v6937)
  t180 = (v6947 + v6937)
  t181 = concat(0x0, (((v5483 == 1) ? 0x1 : 0x0) & ((v5409 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((v5483 == 1) ? 0x1 : 0x0) & ((v5409 == 1) ? 0x1 : 0x0)) & ((v5337 == 1) ? 0x1 : 0x0)))
  t183 = zext<?>(v7091)
  t184 = (v7633 - v7618)
  t185 = (v7649 + v7641)
  t186 = (v7610 - v7618)
  t187 = (v7823 - v7803)
  t188 = (v7903 - v7894)
  t189 = (v7913 + v7905)
  t190 = (v7925 + v7935)
  t191 = (v7958 - v7960)
  t192 = (v7970 + v7960)
  t193 = (v8405 + v8413)
  t194 = (v8461 * v8413)
  t195 = (v8463 + v8405)
  t196 = (v8923 - v8921)
  t197 = (v8933 + v8925)
  t198 = (v8949 - v8921)
  t199 = (v8969 + v8967)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2805)
  t285 = extract<55:48>(v2805)
  t286 = extract<47:40>(v2805)
  t287 = extract<39:32>(v2805)
  t288 = extract<31:24>(v2805)
  t289 = extract<23:16>(v2805)
  t290 = extract<15:8>(v2805)
  t291 = extract<63:56>(v2818)
  t292 = extract<55:48>(v2818)
  t293 = extract<47:40>(v2818)
  t294 = extract<39:32>(v2818)
  t295 = extract<31:24>(v2818)
  t296 = extract<23:16>(v2818)
  t297 = extract<15:8>(v2818)
  t298 = extract<63:56>(v2993)
  t299 = extract<55:48>(v2993)
  t300 = extract<47:40>(v2993)
  t301 = extract<39:32>(v2993)
  t302 = extract<31:24>(v2993)
  t303 = extract<23:16>(v2993)
  t304 = extract<15:8>(v2993)
  t305 = extract<63:56>(v3006)
  t306 = extract<55:48>(v3006)
  t307 = extract<47:40>(v3006)
  t308 = extract<39:32>(v3006)
  t309 = extract<31:24>(v3006)
  t310 = extract<23:16>(v3006)
  t311 = extract<15:8>(v3006)
  t312 = extract<63:56>(v3047)
  t313 = extract<55:48>(v3047)
  t314 = extract<47:40>(v3047)
  t315 = extract<39:32>(v3047)
  t316 = extract<31:24>(v3047)
  t317 = extract<23:16>(v3047)
  t318 = extract<15:8>(v3047)
  t319 = extract<63:56>(v3073)
  t320 = extract<55:48>(v3073)
  t321 = extract<47:40>(v3073)
  t322 = extract<39:32>(v3073)
  t323 = extract<31:24>(v3073)
  t324 = extract<23:16>(v3073)
  t325 = extract<15:8>(v3073)
  t326 = extract<63:56>(v3086)
  t327 = extract<55:48>(v3086)
  t328 = extract<47:40>(v3086)
  t329 = extract<39:32>(v3086)
  t330 = extract<31:24>(v3086)
  t331 = extract<23:16>(v3086)
  t332 = extract<15:8>(v3086)
  t333 = extract<63:56>(v3099)
  t334 = extract<55:48>(v3099)
  t335 = extract<47:40>(v3099)
  t336 = extract<39:32>(v3099)
  t337 = extract<31:24>(v3099)
  t338 = extract<23:16>(v3099)
  t339 = extract<15:8>(v3099)
  t340 = extract<63:56>(v3112)
  t341 = extract<55:48>(v3112)
  t342 = extract<47:40>(v3112)
  t343 = extract<39:32>(v3112)
  t344 = extract<31:24>(v3112)
  t345 = extract<23:16>(v3112)
  t346 = extract<15:8>(v3112)
  t347 = extract<63:56>(v3151)
  t348 = extract<55:48>(v3151)
  t349 = extract<47:40>(v3151)
  t350 = extract<39:32>(v3151)
  t351 = extract<31:24>(v3151)
  t352 = extract<23:16>(v3151)
  t353 = extract<15:8>(v3151)
  t354 = extract<63:56>(v5104)
  t355 = extract<55:48>(v5104)
  t356 = extract<47:40>(v5104)
  t357 = extract<39:32>(v5104)
  t358 = extract<31:24>(v5104)
  t359 = extract<23:16>(v5104)
  t360 = extract<15:8>(v5104)
  t361 = (v5322 - v5329)
  t362 = (v5394 - v5401)
  t363 = ((v5409 == 1) ? 0x1 : 0x0)
  t364 = (v5468 - v5475)
  t365 = ((v5483 == 1) ? 0x1 : 0x0)
  t366 = extract<63:56>(v5540)
  t367 = extract<55:48>(v5540)
  t368 = extract<47:40>(v5540)
  t369 = extract<39:32>(v5540)
  t370 = extract<31:24>(v5540)
  t371 = extract<23:16>(v5540)
  t372 = extract<15:8>(v5540)
  t373 = extract<31:0>(v5411)
  t374 = ((((v5409 == 1) ? 0x1 : 0x0) & ((v5337 == 1) ? 0x1 : 0x0)) & ((v5483 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v5645)
  t376 = extract<31:0>(v5863)
  t377 = (v5865 & 0x7fffffff)
  t378 = (v5878 & 0x23a5dd26)
  t379 = (v5881 + v5881)
  t380 = (0x23a5dd26 + extract<31:0>(v5863))
  t381 = (v5898 & 0x7fffffff)
  t382 = -(v5889)
  t383 = extract<31:0>((v5863 + v5916))
  t384 = (v5924 + 0x23a5dd26)
  t385 = (v5927 & 0x7fffffff)
  t386 = extract<31:0>(v5946)
  t387 = (v5953 & 0x7fffffff)
  t388 = (extract<31:0>(v5966) & 0x3f6e27e6)
  t389 = (v5936 - v5907)
  t390 = (v5907 - v5868)
  t391 = ((extract<31:0>(v5946) + 0x5fb713f3) + zext<?>(v6000))
  t392 = (v6006 - v5973)
  t393 = (v6017 - extract<31:0>(v5996))
  t394 = (v6026 & 0x7fffffff)
  t395 = (v6006 & 0x7fffffff)
  t396 = (v5973 | extract<31:0>(v5996))
  t397 = -(v6076)
  t398 = (v6084 & 0x7fffffff)
  t399 = (v6051 - v6059)
  t400 = (v6059 - v5956)
  t401 = ((extract<7:0>(v6069) + zext<?>(v6128)) - (((((~(v6111) & ~(v6115)) == 1) ? 0x1 : 0x0) | ((((~(v5990) & ~(v5994)) == 1) ? 0x1 : 0x0) & ((v6098 == 1) ? 0x1 : 0x0))) + zext<?>(v6159)))
  t402 = zext<?>(v6186)
  t403 = extract<31:0>(v6318)
  t404 = (v6320 & 0x5acc7eb)
  t405 = (v6323 + v6323)
  t406 = extract<31:0>((v6318 + v6340))
  t407 = (v6342 & 0xfffffff)
  t408 = -(v6331)
  t409 = extract<31:0>((v6318 + v6356))
  t410 = (v6364 + 0xdacc7eb)
  t411 = (v6367 & 0xfffffff)
  t412 = (extract<31:0>(v6397) & 0x2599807)
  t413 = (v6347 - 0xdacc7eb)
  t414 = (v6376 - v6347)
  t415 = (extract<31:0>(v6386) + extract<31:0>(v6427))
  t416 = extract<31:0>((v6447 + v6455))
  t417 = (v6457 - v6404)
  t418 = (v6462 - extract<31:0>(v6444))
  t419 = (v6457 & 0xfffffff)
  t420 = (v6471 & 0xfffffff)
  t421 = (v6446 & 0xfffffff)
  t422 = (v6496 - 0x92ccc03)
  t423 = (v6504 - v6496)
  t424 = (v6404 + extract<31:0>(v6444))
  t425 = ((((((v6580 == 1) ? 0x1 : 0x0) | (((v6421 == 1) ? 0x1 : 0x0) & ((v6565 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6516)) + extract<7:0>((0xff * zext<16>(((((((~(v6438) & ~(v6442)) == 1) ? 0x1 : 0x0) & ((v6612 == 1) ? 0x1 : 0x0)) | (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6523) & 0xf3)))))) + 0x79)
  t426 = zext<?>(v6668)
  t427 = extract<63:56>(v6916)
  t428 = extract<55:48>(v6916)
  t429 = extract<47:40>(v6916)
  t430 = extract<39:32>(v6916)
  t431 = extract<31:24>(v6916)
  t432 = extract<23:16>(v6916)
  t433 = extract<15:8>(v6916)
  t434 = extract<63:56>(v6951)
  t435 = extract<55:48>(v6951)
  t436 = extract<47:40>(v6951)
  t437 = extract<39:32>(v6951)
  t438 = extract<31:24>(v6951)
  t439 = extract<23:16>(v6951)
  t440 = extract<15:8>(v6951)
  t441 = ((((v5483 == 1) ? 0x1 : 0x0) & ((v5409 == 1) ? 0x1 : 0x0)) & ((v5337 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v7090)
  t443 = extract<63:56>(v6802)
  t444 = extract<55:48>(v6802)
  t445 = extract<47:40>(v6802)
  t446 = extract<39:32>(v6802)
  t447 = extract<31:24>(v6802)
  t448 = extract<23:16>(v6802)
  t449 = extract<15:8>(v6802)
  t450 = extract<63:56>(v7505)
  t451 = extract<55:48>(v7505)
  t452 = extract<47:40>(v7505)
  t453 = extract<39:32>(v7505)
  t454 = extract<31:24>(v7505)
  t455 = extract<23:16>(v7505)
  t456 = extract<15:8>(v7505)
  t457 = extract<63:56>(v7518)
  t458 = extract<55:48>(v7518)
  t459 = extract<47:40>(v7518)
  t460 = extract<39:32>(v7518)
  t461 = extract<31:24>(v7518)
  t462 = extract<23:16>(v7518)
  t463 = extract<15:8>(v7518)
  t464 = extract<63:56>(v7693)
  t465 = extract<55:48>(v7693)
  t466 = extract<47:40>(v7693)
  t467 = extract<39:32>(v7693)
  t468 = extract<31:24>(v7693)
  t469 = extract<23:16>(v7693)
  t470 = extract<15:8>(v7693)
  t471 = extract<63:56>(v7871)
  t472 = extract<55:48>(v7871)
  t473 = extract<47:40>(v7871)
  t474 = extract<39:32>(v7871)
  t475 = extract<31:24>(v7871)
  t476 = extract<23:16>(v7871)
  t477 = extract<15:8>(v7871)
  t478 = extract<63:56>(v7939)
  t479 = extract<55:48>(v7939)
  t480 = extract<47:40>(v7939)
  t481 = extract<39:32>(v7939)
  t482 = extract<31:24>(v7939)
  t483 = extract<23:16>(v7939)
  t484 = extract<15:8>(v7939)
  t485 = extract<63:56>(v7974)
  t486 = extract<55:48>(v7974)
  t487 = extract<47:40>(v7974)
  t488 = extract<39:32>(v7974)
  t489 = extract<31:24>(v7974)
  t490 = extract<23:16>(v7974)
  t491 = extract<15:8>(v7974)
  t492 = extract<63:56>(v8349)
  t493 = extract<55:48>(v8349)
  t494 = extract<47:40>(v8349)
  t495 = extract<39:32>(v8349)
  t496 = extract<31:24>(v8349)
  t497 = extract<23:16>(v8349)
  t498 = extract<15:8>(v8349)
  t499 = extract<63:56>(v9304)
  t500 = extract<55:48>(v9304)
  t501 = extract<47:40>(v9304)
  t502 = extract<39:32>(v9304)
  t503 = extract<31:24>(v9304)
  t504 = extract<23:16>(v9304)
  t505 = extract<15:8>(v9304)
  t506 = extract<63:56>(v9280)
  t507 = extract<55:48>(v9280)
  t508 = extract<47:40>(v9280)
  t509 = extract<39:32>(v9280)
  t510 = extract<31:24>(v9280)
  t511 = extract<23:16>(v9280)
  t512 = extract<15:8>(v9280)
  t513 = extract<63:56>(v9302)
  t514 = extract<55:48>(v9302)
  t515 = extract<47:40>(v9302)
  t516 = extract<39:32>(v9302)
  t517 = extract<31:24>(v9302)
  t518 = extract<23:16>(v9302)
  t519 = extract<15:8>(v9302)
  t520 = extract<63:56>(v9288)
  t521 = extract<55:48>(v9288)
  t522 = extract<47:40>(v9288)
  t523 = extract<39:32>(v9288)
  t524 = extract<31:24>(v9288)
  t525 = extract<23:16>(v9288)
  t526 = extract<15:8>(v9288)
  t527 = extract<63:56>(v9320)
  t528 = extract<55:48>(v9320)
  t529 = extract<47:40>(v9320)
  t530 = extract<39:32>(v9320)
  t531 = extract<31:24>(v9320)
  t532 = extract<23:16>(v9320)
  t533 = extract<15:8>(v9320)
  t534 = extract<63:56>(v9318)
  t535 = extract<55:48>(v9318)
  t536 = extract<47:40>(v9318)
  t537 = extract<39:32>(v9318)
  t538 = extract<31:24>(v9318)
  t539 = extract<23:16>(v9318)
  t540 = extract<15:8>(v9318)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412dcb31: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422e1f50: mov rbp, rsp
    rbp = v2770;

    // 0x1422e1f5a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422e1f65: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422e1f6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1422e1f7a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1422e1f82: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1422e1f9c: mov r14, rdx
    r14 = v2852;

    // 0x1422e1fea: mov r15, rdx
    r15 = v2908;

    // 0x1422e200a: imul rsi, rcx
    rsi = v2948;

    // 0x1422e2016: mov rbx, rdi
    rbx = v2831;

    // 0x1422e2023: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1422e202c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1422e2038: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1422e205e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1422e206d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1422e207c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1422e208b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1422e2097: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1422e20a6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1422e20d3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1422e2122: mov rsi, rdx
    rsi = v3019;

    // 0x1422e2125: mov r9, rdx
    r9 = v3019;

    // 0x1422e213f: mov rdx, rsi
    rdx = v3218;

    // 0x1422e2170: lea rdx, [rcx + r11]
    rdx = t1;

    // 0x1422e2174: sub rdx, rsi
    rdx = v3307;

    // 0x1422e2181: sub rcx, rsi
    rcx = v3325;

    // 0x1422e2187: add rax, rsi
    rax = v3341;

    // 0x1422e218a: mov rsi, r15
    rsi = v2926;

    // 0x1422e2191: sub rcx, rdx
    rcx = v3333;

    // 0x1422e2194: add rax, rdx
    rax = v3349;

    // 0x1422e219b: add rax, rcx
    rax = v3371;

    // 0x1422e21bd: mov rax, r9
    rax = v3216;

    // 0x1422e21fc: add r15, rax
    r15 = v3444;

    // 0x1422e2220: mov r11, rsi
    r11 = v3357;

    // 0x1422e2237: sub rax, rcx
    rax = v3534;

    // 0x1422e224a: add r15, rcx
    r15 = v3560;

    // 0x1422e2255: add r15, rdx
    r15 = v3568;

    // 0x1422e228a: mov r15, r8
    r15 = v2873;

    // 0x1422e228d: add rdx, rax
    rdx = v3612;

    // 0x1422e22b1: mov r12, r10
    r12 = v2833;

    // 0x1422e22bb: sub rcx, rsi
    rcx = v3691;

    // 0x1422e22cb: add rsi, rax
    rsi = v3660;

    // 0x1422e22db: mov r9, rax
    r9 = v3731;

    // 0x1422e22e8: mov rsi, r13
    rsi = v2962;

    // 0x1422e22f2: mov rcx, rsi
    rcx = v3752;

    // 0x1422e22f9: mov r8, rsi
    r8 = v3752;

    // 0x1422e2307: add r9, rdx
    r9 = v3739;

    // 0x1422e2315: mov r10, r8
    r10 = v3811;

    // 0x1422e2322: mov rdx, r13
    rdx = v2962;

    // 0x1422e232c: mov rcx, rdx
    rcx = v3828;

    // 0x1422e2333: mov rsi, rdx
    rsi = v3828;

    // 0x1422e2347: mov r8, r13
    r8 = v2962;

    // 0x1422e2351: mov rcx, r8
    rcx = v3868;

    // 0x1422e2358: mov r9, r8
    r9 = v3868;

    // 0x1422e23b4: mov r8, r13
    r8 = v2962;

    // 0x1422e23be: mov rcx, r8
    rcx = v4005;

    // 0x1422e23c5: mov r9, r8
    r9 = v4005;

    // 0x1422e240b: mov rcx, r13
    rcx = v4106;

    // 0x1422e2412: mov r9, r13
    r9 = v4106;

    // 0x1422e244a: mov r11, rcx
    r11 = v4187;

    // 0x1422e245b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3192;

    // 0x1422e2462: mov rdi, rsi
    rdi = v4209;

    // 0x1422e2465: xor rdi, rax
    rdi = v4207;

    // 0x1422e246c: mov rcx, rdi
    rcx = v4220;

    // 0x1422e2473: mov r8, rdi
    r8 = v4220;

    // 0x1422e247d: mov r9, rsi
    r9 = v4209;

    // 0x1422e2480: mov rbx, rsi
    rbx = v4209;

    // 0x1422e248d: xor r9, r10
    r9 = v4253;

    // 0x1422e2494: mov rcx, r9
    rcx = v4262;

    // 0x1422e249b: mov rsi, r9
    rsi = v4262;

    // 0x1422e24ce: sub rdi, rdx
    rdi = v4337;

    // 0x1422e24fb: mov r11, rax
    r11 = v4398;

    // 0x1422e2505: mov rax, rbx
    rax = v4251;

    // 0x1422e2512: xor rax, r8
    rax = v4415;

    // 0x1422e2519: mov rcx, rax
    rcx = v4424;

    // 0x1422e2520: mov r9, rax
    r9 = v4424;

    // 0x1422e2550: mov rax, rbx
    rax = v4251;

    // 0x1422e2553: mov r10, rbx
    r10 = v4251;

    // 0x1422e2560: xor rax, r8
    rax = v4501;

    // 0x1422e2567: mov rcx, rax
    rcx = v4510;

    // 0x1422e256e: mov r9, rax
    r9 = v4510;

    // 0x1422e25ad: mov rax, r10
    rax = v4499;

    // 0x1422e25ba: xor rax, r8
    rax = v4613;

    // 0x1422e25c1: mov rcx, rax
    rcx = v4622;

    // 0x1422e25c8: mov r9, rax
    r9 = v4622;

    // 0x1422e25dc: add rdi, rdx
    rdi = v4313;

    // 0x1422e25df: sub r9, rdi
    r9 = v4662;

    // 0x1422e260a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2993;

    // 0x1422e260e: mov r8, rsi
    r8 = v4721;

    // 0x1422e2611: xor r8, rax
    r8 = t2;

    // 0x1422e2614: imul r8, rax
    r8 = t3;

    // 0x1422e2618: mov rcx, r8
    rcx = v4732;

    // 0x1422e261b: shr rcx, 0x3c
    rcx = t4;

    // 0x1422e261f: mov rdx, r8
    rdx = v4732;

    // 0x1422e2622: shr rdx, 0x20
    rdx = t5;

    // 0x1422e2626: shr rdx, cl
    rdx = t6;

    // 0x1422e2629: add r15, rdi
    r15 = v4669;

    // 0x1422e262c: xor rdx, r8
    rdx = t7;

    // 0x1422e262f: imul rdx, rax
    rdx = t8;

    // 0x1422e263d: mov rdi, rsi
    rdi = v4721;

    // 0x1422e2640: xor rdi, rax
    rdi = t9;

    // 0x1422e2643: imul rdi, rax
    rdi = t10;

    // 0x1422e2647: mov rcx, rdi
    rcx = v4791;

    // 0x1422e264a: shr rcx, 0x3c
    rcx = t11;

    // 0x1422e264e: mov r8, rdi
    r8 = v4791;

    // 0x1422e2651: shr r8, 0x20
    r8 = t12;

    // 0x1422e2655: shr r8, cl
    r8 = t13;

    // 0x1422e2658: xor r8, rdi
    r8 = t14;

    // 0x1422e265b: imul r8, rax
    r8 = t15;

    // 0x1422e265f: xor r8, rdx
    r8 = t16;

    // 0x1422e266c: xor rdi, r8
    rdi = t17;

    // 0x1422e2679: mov r9, rsi
    r9 = v4721;

    // 0x1422e267c: xor r9, r8
    r9 = t18;

    // 0x1422e267f: imul r9, r8
    r9 = t19;

    // 0x1422e2683: mov rcx, r9
    rcx = v4858;

    // 0x1422e2686: shr rcx, 0x3c
    rcx = t20;

    // 0x1422e268a: mov rax, r9
    rax = v4858;

    // 0x1422e268d: shr rax, 0x20
    rax = t21;

    // 0x1422e2691: shr rax, cl
    rax = t22;

    // 0x1422e2694: xor rax, r9
    rax = t23;

    // 0x1422e2697: imul rax, r8
    rax = t24;

    // 0x1422e269b: xor rax, rdx
    rax = t25;

    // 0x1422e26a8: mov r9, rsi
    r9 = v4721;

    // 0x1422e26ab: xor r9, r8
    r9 = t26;

    // 0x1422e26ae: imul r9, r8
    r9 = t27;

    // 0x1422e26b2: mov rcx, r9
    rcx = v4916;

    // 0x1422e26b5: shr rcx, 0x3c
    rcx = t28;

    // 0x1422e26b9: mov r10, r9
    r10 = v4916;

    // 0x1422e26bc: shr r10, 0x20
    r10 = t29;

    // 0x1422e26c0: shr r10, cl
    r10 = t30;

    // 0x1422e26cd: xor rcx, rax
    rcx = t31;

    // 0x1422e26d0: or rcx, rdi
    rcx = t32;

    // 0x1422e26d3: xor r10, r9
    r10 = t33;

    // 0x1422e26d6: imul r10, r8
    r10 = t34;

    // 0x1422e26da: xor r10, rdx
    r10 = t35;

    // 0x1422e26e7: xor rax, r10
    rax = t36;

    // 0x1422e26f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3357;

    // 0x1422e2702: sub r14, r15
    r14 = v5010;

    // 0x1422e2714: or rax, rcx
    rax = t37;

    // 0x1422e2717: sete r11b
    r11 = t38;

    // 0x1422e2725: mov r8, rsi
    r8 = v4721;

    // 0x1422e2728: xor r8, rax
    r8 = t39;

    // 0x1422e272b: imul r8, rax
    r8 = t40;

    // 0x1422e272f: mov rcx, r8
    rcx = v5064;

    // 0x1422e2732: shr rcx, 0x3c
    rcx = t41;

    // 0x1422e2736: mov r9, r8
    r9 = v5064;

    // 0x1422e2739: shr r9, 0x20
    r9 = t42;

    // 0x1422e273d: shr r9, cl
    r9 = t43;

    // 0x1422e2740: xor r9, r8
    r9 = t44;

    // 0x1422e2743: imul r9, rax
    r9 = t45;

    // 0x1422e2747: xor r9, rdx
    r9 = t46;

    // 0x1422e2751: mov rax, r9
    rax = v5104;

    // 0x1422e2754: sub rax, r15
    rax = v5122;

    // 0x1422e2757: sub rax, r14
    rax = v5124;

    // 0x1422e2764: mov r10, rsi
    r10 = v4721;

    // 0x1422e2767: xor r10, r8
    r10 = t47;

    // 0x1422e276a: imul r10, r8
    r10 = t48;

    // 0x1422e276e: mov rcx, r10
    rcx = v5151;

    // 0x1422e2771: shr rcx, 0x3c
    rcx = t49;

    // 0x1422e2775: mov rdx, r10
    rdx = v5151;

    // 0x1422e2778: shr rdx, 0x20
    rdx = t50;

    // 0x1422e277c: shr rdx, cl
    rdx = t51;

    // 0x1422e2789: add r9, rax
    r9 = t52;

    // 0x1422e278c: xor rdx, r10
    rdx = t53;

    // 0x1422e278f: imul rdx, r8
    rdx = t54;

    // 0x1422e279d: mov r8, rsi
    r8 = v4721;

    // 0x1422e27a0: xor r8, rax
    r8 = t55;

    // 0x1422e27a3: imul r8, rax
    r8 = t56;

    // 0x1422e27a7: mov rcx, r8
    rcx = v5212;

    // 0x1422e27aa: shr rcx, 0x3c
    rcx = t57;

    // 0x1422e27ae: mov rbx, r8
    rbx = v5212;

    // 0x1422e27b1: shr rbx, 0x20
    rbx = t58;

    // 0x1422e27b5: shr rbx, cl
    rbx = t59;

    // 0x1422e27b8: xor rbx, r8
    rbx = t60;

    // 0x1422e27bb: imul rbx, rax
    rbx = t61;

    // 0x1422e27cd: mov r12, qword ptr [rbp - 0x30]
    r12 = v2854;

    // 0x1422e27d8: add r10, r15
    r10 = v4761;

    // 0x1422e27e5: sub r11, r10
    r11 = v5295;

    // 0x1422e27f3: xor rdx, rbx
    rdx = t62;

    // 0x1422e2811: mov rdx, rsi
    rdx = v4721;

    // 0x1422e2814: xor rdx, rax
    rdx = t63;

    // 0x1422e2817: imul rdx, rax
    rdx = t64;

    // 0x1422e281b: mov rcx, rdx
    rcx = v5354;

    // 0x1422e281e: shr rcx, 0x3c
    rcx = t65;

    // 0x1422e2822: mov r8, rdx
    r8 = v5354;

    // 0x1422e2825: shr r8, 0x20
    r8 = t66;

    // 0x1422e2829: shr r8, cl
    r8 = t67;

    // 0x1422e282c: xor r8, rdx
    r8 = t68;

    // 0x1422e282f: imul r8, rax
    r8 = t69;

    // 0x1422e2833: xor r8, rbx
    r8 = t70;

    // 0x1422e2843: sete r13b
    r13 = t71;

    // 0x1422e2855: mov rdx, rsi
    rdx = v4721;

    // 0x1422e2858: xor rdx, rax
    rdx = t72;

    // 0x1422e285b: imul rdx, rax
    rdx = t73;

    // 0x1422e285f: mov rcx, rdx
    rcx = v5428;

    // 0x1422e2862: shr rcx, 0x3c
    rcx = t74;

    // 0x1422e2866: mov r8, rdx
    r8 = v5428;

    // 0x1422e2869: shr r8, 0x20
    r8 = t75;

    // 0x1422e286d: shr r8, cl
    r8 = t76;

    // 0x1422e2870: xor r8, rdx
    r8 = t77;

    // 0x1422e2873: imul r8, rax
    r8 = t78;

    // 0x1422e2877: xor r8, rbx
    r8 = t79;

    // 0x1422e2887: sete dil
    rdi = t80;

    // 0x1422e2899: xor rsi, rax
    rsi = t81;

    // 0x1422e289c: imul rsi, rax
    rsi = t82;

    // 0x1422e28a0: mov rcx, rsi
    rcx = v5500;

    // 0x1422e28a3: shr rcx, 0x3c
    rcx = t83;

    // 0x1422e28a7: mov r8, rsi
    r8 = v5500;

    // 0x1422e28aa: shr r8, 0x20
    r8 = t84;

    // 0x1422e28ae: shr r8, cl
    r8 = t85;

    // 0x1422e28b1: xor r8, rsi
    r8 = t86;

    // 0x1422e28b4: imul r8, rax
    r8 = t87;

    // 0x1422e28b8: xor r8, rbx
    r8 = t88;

    // 0x1422e28c2: mov rax, r8
    rax = v5540;

    // 0x1422e28c5: sub rax, r15
    rax = v5558;

    // 0x1422e28c8: sub rax, r14
    rax = v5560;

    // 0x1422e28cb: sub rax, r9
    rax = v5568;

    // 0x1422e28ce: sub rax, r11
    rax = v5576;

    // 0x1422e28db: add rcx, rax
    rcx = t89;

    // 0x1422e28de: add r10, qword ptr [rbp - 0xf0]
    r10 = v2792;

    // 0x1422e28e5: add r10, r11
    r10 = v5602;

    // 0x1422e28f5: mov eax, r13d
    rax = t90;

    // 0x1422e28f8: and al, byte ptr [rbp - 0x38]
    rax = t91;

    // 0x1422e28fb: and al, dil
    rax = t92;

    // 0x1422e28fe: movzx eax, al
    rax = t93;

    // 0x1422e290c: add rdx, rcx
    rdx = v5620;

    // 0x1422e2916: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x1422e291a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3393;

    // 0x1422e2921: sub r11, rdx
    r11 = v5690;

    // 0x1422e2924: mov rax, r11
    rax = v5694;

    // 0x1422e292c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3689;

    // 0x1422e2936: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3192;

    // 0x1422e2940: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4697;

    // 0x1422e2947: or rcx, qword ptr [rbp - 0xe0]
    rcx = v4347;

    // 0x1422e2955: add rdx, rax
    rdx = v5704;

    // 0x1422e2958: sub rsi, rdx
    rsi = v5727;

    // 0x1422e295f: add rax, rsi
    rax = v5770;

    // 0x1422e2962: sub r11, rax
    r11 = v5694;

    // 0x1422e2965: mov r10, qword ptr [rbp - 0x48]
    r10 = v3086;

    // 0x1422e2970: sub r10, rdx
    r10 = v5790;

    // 0x1422e2973: sub r10, rsi
    r10 = v5803;

    // 0x1422e297b: add rdx, rsi
    rdx = v5770;

    // 0x1422e297e: add rdx, r10
    rdx = v5819;

    // 0x1422e2981: sub r11, r10
    r11 = v5782;

    // 0x1422e2984: mov r9, r11
    r9 = v5839;

    // 0x1422e298c: add rdx, r9
    rdx = v5849;

    // 0x1422e2994: mov r15, qword ptr [rbp - 0x68]
    r15 = v3006;

    // 0x1422e2998: mov r8d, r15d
    r8 = t94;

    // 0x1422e299b: and r8d, ebx
    r8 = t95;

    // 0x1422e29a4: mov eax, r15d
    rax = t96;

    // 0x1422e29a7: and eax, r12d
    rax = t97;

    // 0x1422e29aa: add eax, eax
    rax = t98;

    // 0x1422e29ac: add r12d, r15d
    r12 = t99;

    // 0x1422e29af: and r12d, ebx
    r12 = t100;

    // 0x1422e29b2: neg eax
    rax = t101;

    // 0x1422e29b4: lea edi, [r15 + rax]
    rdi = t102;

    // 0x1422e29b8: add edi, 0x23a5dd26
    rdi = t103;

    // 0x1422e29be: and edi, ebx
    rdi = t104;

    // 0x1422e29c0: mov r14, r15
    r14 = v5863;

    // 0x1422e29c3: shr r14, 0x1f
    r14 = t105;

    // 0x1422e29c7: mov r13d, r14d
    r13 = t106;

    // 0x1422e29ca: and r13d, ebx
    r13 = t107;

    // 0x1422e29cd: mov rax, r15
    rax = v5863;

    // 0x1422e29d0: shr rax, 0x1e
    rax = t108;

    // 0x1422e29d4: and eax, 0x3f6e27e6
    rax = t109;

    // 0x1422e29de: seta cl
    rcx = t110;

    // 0x1422e29e4: adc r14d, 0x5fb713f3
    r14 = t111;

    // 0x1422e29eb: mov r8d, r14d
    r8 = t111;

    // 0x1422e29ee: sub r8d, eax
    r8 = t112;

    // 0x1422e29f1: sub r8d, ecx
    r8 = t113;

    // 0x1422e29f4: mov r12d, r8d
    r12 = t113;

    // 0x1422e29f7: shl r8, 0x1f
    r8 = t114;

    // 0x1422e29fb: or rdi, r8
    rdi = t115;

    // 0x1422e29fe: and r12d, ebx
    r12 = t116;

    // 0x1422e2a01: and r14d, ebx
    r14 = t117;

    // 0x1422e2a04: mov r8, r15
    r8 = v5863;

    // 0x1422e2a07: shr r8, 0x3e
    r8 = t118;

    // 0x1422e2a0b: or eax, ecx
    rax = t119;

    // 0x1422e2a0d: neg eax
    rax = t120;

    // 0x1422e2a14: sete al
    rax = t121;

    // 0x1422e2a17: and cl, al
    rcx = t122;

    // 0x1422e2a1c: seta al
    rax = t123;

    // 0x1422e2a1f: or al, cl
    rax = t124;

    // 0x1422e2a24: adc r8b, 0
    r8 = t125;

    // 0x1422e2a32: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3591;

    // 0x1422e2a36: mov r14, qword ptr [rbp - 0x78]
    r14 = v3785;

    // 0x1422e2a43: sbb r8b, al
    r8 = t126;

    // 0x1422e2a50: and rax, rdi
    rax = t127;

    // 0x1422e2a53: sub rax, qword ptr [rbp - 0x108]
    rax = v6171;

    // 0x1422e2a5a: movzx ecx, r8b
    rcx = t128;

    // 0x1422e2a5e: shl rcx, 0x3e
    rcx = t129;

    // 0x1422e2a62: add rax, rcx
    rax = t130;

    // 0x1422e2a65: sub rax, rsi
    rax = v6197;

    // 0x1422e2a68: sub rax, r10
    rax = v6205;

    // 0x1422e2a6b: sub rax, r9
    rax = v6213;

    // 0x1422e2a6e: sub r11, r9
    r11 = v5839;

    // 0x1422e2a76: add rdx, rax
    rdx = v6237;

    // 0x1422e2a79: sub r11, rax
    r11 = v6229;

    // 0x1422e2a81: add r11, rdx
    r11 = v6241;

    // 0x1422e2a88: mov rax, qword ptr [rbp - 0x58]
    rax = v4187;

    // 0x1422e2a8c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3086;

    // 0x1422e2ab0: add r9, rcx
    r9 = v6282;

    // 0x1422e2ab3: mov r13, r10
    r13 = v6296;

    // 0x1422e2ab6: sub r13, rcx
    r13 = t131;

    // 0x1422e2ab9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2805;

    // 0x1422e2abd: mov eax, r8d
    rax = t132;

    // 0x1422e2ac0: and eax, 0x5acc7eb
    rax = t133;

    // 0x1422e2ac5: add eax, eax
    rax = t134;

    // 0x1422e2acc: lea edx, [r8 + rcx]
    rdx = t135;

    // 0x1422e2ad6: and edx, r15d
    rdx = t136;

    // 0x1422e2ad9: neg eax
    rax = t137;

    // 0x1422e2adb: lea r14d, [r8 + rax]
    r14 = t138;

    // 0x1422e2adf: add r14d, 0xdacc7eb
    r14 = t139;

    // 0x1422e2ae6: and r14d, r15d
    r14 = t140;

    // 0x1422e2ae9: mov r11, r8
    r11 = v6318;

    // 0x1422e2aec: shr r11, 0x1c
    r11 = t141;

    // 0x1422e2af0: mov rsi, r8
    rsi = v6318;

    // 0x1422e2af3: mov rax, r8
    rax = v6318;

    // 0x1422e2af6: shr rsi, 0x1b
    rsi = t142;

    // 0x1422e2afa: and esi, 0x2599807
    rsi = t143;

    // 0x1422e2b04: setb dil
    rdi = t144;

    // 0x1422e2b0d: seta cl
    rcx = t145;

    // 0x1422e2b10: add r11d, edi
    r11 = t146;

    // 0x1422e2b18: lea ebx, [r11 + rdx]
    rbx = t147;

    // 0x1422e2b1c: mov edx, ebx
    rdx = t147;

    // 0x1422e2b1e: sub ebx, esi
    rbx = t148;

    // 0x1422e2b20: sub ebx, ecx
    rbx = t149;

    // 0x1422e2b22: mov r8d, ebx
    r8 = t149;

    // 0x1422e2b25: shl rbx, 0x1c
    rbx = t150;

    // 0x1422e2b29: or r14, rbx
    r14 = t151;

    // 0x1422e2b2c: and edx, r15d
    rdx = t152;

    // 0x1422e2b2f: and r8d, r15d
    r8 = t153;

    // 0x1422e2b32: mov rbx, rax
    rbx = v6395;

    // 0x1422e2b35: mov r15, rax
    r15 = v6395;

    // 0x1422e2b38: shr r15, 0x38
    r15 = t154;

    // 0x1422e2b3c: shr rbx, 0x37
    rbx = t155;

    // 0x1422e2b40: and bl, 0xf3
    rbx = t156;

    // 0x1422e2b43: mov rax, qword ptr [rbp - 0x18]
    rax = v3689;

    // 0x1422e2b5d: sete r11b
    r11 = t157;

    // 0x1422e2b61: and dil, r11b
    rdi = t158;

    // 0x1422e2b6b: setb r11b
    r11 = t159;

    // 0x1422e2b6f: or r11b, dil
    r11 = t160;

    // 0x1422e2b75: seta dl
    rdx = t161;

    // 0x1422e2b78: add esi, ecx
    rsi = t162;

    // 0x1422e2b7a: sete al
    rax = t163;

    // 0x1422e2b7d: and cl, al
    rcx = t164;

    // 0x1422e2b7f: or cl, dl
    rcx = t165;

    // 0x1422e2b81: add cl, bl
    rcx = t166;

    // 0x1422e2b83: add r11b, r15b
    r11 = t167;

    // 0x1422e2b89: mul cl
    rax = t168;

    // 0x1422e2b8b: add r11b, al
    r11 = t169;

    // 0x1422e2b8e: add r11b, 0x79
    r11 = t170;

    // 0x1422e2b92: movzx eax, r11b
    rax = t171;

    // 0x1422e2b96: shl rax, 0x38
    rax = t172;

    // 0x1422e2ba4: and r14, rcx
    r14 = t173;

    // 0x1422e2ba7: or r14, rax
    r14 = t174;

    // 0x1422e2baa: lea rax, [r14 + r13]
    rax = t175;

    // 0x1422e2bb6: add r9, rax
    r9 = v6300;

    // 0x1422e2bb9: add r13, qword ptr [rbp - 0xf8]
    r13 = t176;

    // 0x1422e2bc0: sub r13, rax
    r13 = v6709;

    // 0x1422e2bc3: sub r10, rax
    r10 = v6296;

    // 0x1422e2bc6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5252;

    // 0x1422e2bca: mov r11, rbx
    r11 = v6733;

    // 0x1422e2bcd: or r11, qword ptr [rbp - 0x70]
    r11 = v5020;

    // 0x1422e2bd1: mov rax, r13
    rax = v6717;

    // 0x1422e2bd8: add r9, rax
    r9 = v6701;

    // 0x1422e2bdb: sub r10, rax
    r10 = v6725;

    // 0x1422e2bde: sub r13, rax
    r13 = v6717;

    // 0x1422e2be1: mov r15, qword ptr [rbp - 0x28]
    r15 = v5305;

    // 0x1422e2be9: add r9, r10
    r9 = v6750;

    // 0x1422e2bec: sub r13, r10
    r13 = v6766;

    // 0x1422e2bef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5649;

    // 0x1422e2bf7: add r13, r9
    r13 = v6780;

    // 0x1422e2bfa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4582;

    // 0x1422e2c08: mov r9, qword ptr [rbp - 0x18]
    r9 = v3689;

    // 0x1422e2c11: or r15, rdx
    r15 = v6796;

    // 0x1422e2c14: or r15, r11
    r15 = v6737;

    // 0x1422e2c37: or rcx, r15
    rcx = v6871;

    // 0x1422e2c3e: mov rax, qword ptr [rbp - 0x60]
    rax = v2993;

    // 0x1422e2c42: sub rax, r14
    rax = t177;

    // 0x1422e2c45: imul rax, rcx
    rax = v6904;

    // 0x1422e2c49: add rax, r14
    rax = t178;

    // 0x1422e2c50: mov rax, qword ptr [rbp - 0x68]
    rax = v3006;

    // 0x1422e2c54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2805;

    // 0x1422e2c58: sub rax, rdx
    rax = t179;

    // 0x1422e2c5b: imul rax, rcx
    rax = v6939;

    // 0x1422e2c5f: add rax, rdx
    rax = t180;

    // 0x1422e2c70: imul rax, rcx
    rax = v6970;

    // 0x1422e2c85: mov r8, qword ptr [rbp - 0x130]
    r8 = v4170;

    // 0x1422e2c9c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3650;

    // 0x1422e2ca9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4398;

    // 0x1422e2cb9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2854;

    // 0x1422e2cbd: mov rax, qword ptr [rbp - 0x40]
    rax = v3357;

    // 0x1422e2cc7: mov rax, r9
    rax = v6819;

    // 0x1422e2ccd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3970;

    // 0x1422e2cd4: or rcx, r14
    rcx = v7058;

    // 0x1422e2cda: mov r8b, byte ptr [rbp - 1]
    r8 = t80;

    // 0x1422e2cde: and r8b, byte ptr [rbp - 2]
    r8 = t181;

    // 0x1422e2ce2: and r8b, byte ptr [rbp - 0x38]
    r8 = t182;

    // 0x1422e2ce6: movzx r8d, r8b
    r8 = t183;

    // 0x1422e2cf7: or rcx, rsi
    rcx = v7067;

    // 0x1422e2cfa: or rcx, rbx
    rcx = v7130;

    // 0x1422e2cfd: or rcx, rdi
    rcx = v7137;

    // 0x1422e2d07: mov rax, rcx
    rax = v7144;

    // 0x1422e2d0a: or rax, r8
    rax = v7162;

    // 0x1422e2d17: imul rcx, rax
    rcx = v7171;

    // 0x1422e2d25: mul rdx
    rax = v7177;

    // 0x1422e2d28: add rdx, rcx
    rdx = v7173;

    // 0x1422e2d2b: imul r10, qword ptr [rbp - 0x100]
    r10 = v3216;

    // 0x1422e2d51: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3034;

    // 0x1422e2d5c: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3021;

    // 0x1422e2d6e: mov r9, rdx
    r9 = v7240;

    // 0x1422e2d71: add r9, rsi
    r9 = v7235;

    // 0x1422e2d74: add r9, rcx
    r9 = v7229;

    // 0x1422e2d77: mov rax, qword ptr [rbp - 0xa8]
    rax = v3192;

    // 0x1422e2d7e: mov r12, rax
    r12 = v7273;

    // 0x1422e2da3: or rsi, rdx
    rsi = v7313;

    // 0x1422e2def: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5671;

    // 0x1422e2df6: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1422e2e00: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6261;

    // 0x1422e2e0c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6916;

    // 0x1422e2e14: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6951;

    // 0x1422e2e1f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7192;

    // 0x1422e2e2a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7239;

    // 0x1422e2e52: or rsi, rax
    rsi = v7587;

    // 0x1422e2e55: or r11, qword ptr [rbp - 0x88]
    r11 = v6871;

    // 0x1422e2e5c: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3047;

    // 0x1422e2e63: sub rdx, rsi
    rdx = v7608;

    // 0x1422e2e66: imul r11, rdx
    r11 = v7610;

    // 0x1422e2e74: mov r9, qword ptr [rbp - 0x18]
    r9 = v3689;

    // 0x1422e2e7b: sub rax, rsi
    rax = v7626;

    // 0x1422e2e7e: sub rax, r11
    rax = t184;

    // 0x1422e2e8b: add rcx, rax
    rcx = t185;

    // 0x1422e2e8e: lea rax, [r11 + rsi]
    rax = v7618;

    // 0x1422e2e92: sub rdx, r11
    rdx = t186;

    // 0x1422e2e9a: add rax, rcx
    rax = v7659;

    // 0x1422e2e9d: sub rdx, rcx
    rdx = v7661;

    // 0x1422e2ea5: add rdx, rax
    rdx = v7673;

    // 0x1422e2eaf: mov r8, qword ptr [rbp - 0x58]
    r8 = v4187;

    // 0x1422e2eb3: mov rax, r8
    rax = v7712;

    // 0x1422e2eb6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3060;

    // 0x1422e2ecf: add rcx, rsi
    rcx = v7716;

    // 0x1422e2eee: add rdx, rsi
    rdx = v7744;

    // 0x1422e2ef1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5736;

    // 0x1422e2efc: add rcx, rdx
    rcx = v7758;

    // 0x1422e2eff: sub rsi, rdx
    rsi = v7744;

    // 0x1422e2f06: add rsi, rcx
    rsi = v7762;

    // 0x1422e2f10: mov rax, r8
    rax = v7712;

    // 0x1422e2f13: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3073;

    // 0x1422e2f2c: add rcx, rsi
    rcx = v7803;

    // 0x1422e2f2f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3151;

    // 0x1422e2f36: sub rdx, rsi
    rdx = t187;

    // 0x1422e2f47: add rdx, rsi
    rdx = v7825;

    // 0x1422e2f4e: add rcx, rdx
    rcx = v7815;

    // 0x1422e2f51: sub rsi, rdx
    rsi = v7835;

    // 0x1422e2f58: add rsi, rcx
    rsi = v7851;

    // 0x1422e2f5b: mov rdi, r10
    rdi = v7468;

    // 0x1422e2f72: mov r10, r9
    r10 = v7624;

    // 0x1422e2f75: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3099;

    // 0x1422e2f7c: sub rdx, rax
    rdx = t188;

    // 0x1422e2f89: add rcx, rdx
    rcx = t189;

    // 0x1422e2f99: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6884;

    // 0x1422e2f9d: imul rcx, rsi
    rcx = v7915;

    // 0x1422e2fa1: add rdx, rcx
    rdx = t190;

    // 0x1422e2fab: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3112;

    // 0x1422e2fb2: mov rax, qword ptr [rbp - 0xf8]
    rax = v2818;

    // 0x1422e2fb9: sub rcx, rax
    rcx = t191;

    // 0x1422e2fbc: imul rcx, rsi
    rcx = v7962;

    // 0x1422e2fc0: add rcx, rax
    rcx = t192;

    // 0x1422e2fca: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3125;

    // 0x1422e2fd1: mov r9, rbx
    r9 = v7993;

    // 0x1422e2fd4: mov r15, r8
    r15 = v7712;

    // 0x1422e2fe5: mov rax, r9
    rax = v7999;

    // 0x1422e2feb: mov rcx, rax
    rcx = v8007;

    // 0x1422e2ffc: add rdx, rax
    rdx = v8016;

    // 0x1422e2fff: mov r12, qword ptr [rbp - 0x190]
    r12 = v3138;

    // 0x1422e3006: mov rdi, r12
    rdi = v8028;

    // 0x1422e3011: add rsi, rdx
    rsi = v8020;

    // 0x1422e3014: add rcx, rbx
    rcx = v7993;

    // 0x1422e301a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7018;

    // 0x1422e3021: or r13, qword ptr [rbp - 0x40]
    r13 = v7112;

    // 0x1422e303d: mov rax, r9
    rax = v7999;

    // 0x1422e3043: mov r9, rax
    r9 = v8083;

    // 0x1422e3046: add rdx, r8
    rdx = v8075;

    // 0x1422e304d: add rdi, rdx
    rdi = v8090;

    // 0x1422e305d: mov rdx, r9
    rdx = v8088;

    // 0x1422e3060: sub rdx, rbx
    rdx = v8119;

    // 0x1422e3063: mov r8, rdi
    r8 = v8102;

    // 0x1422e3066: sbb r8, r12
    r8 = v8129;

    // 0x1422e3069: add rdx, rax
    rdx = v8112;

    // 0x1422e3076: adc rax, r8
    rax = v8147;

    // 0x1422e309b: add rcx, r8
    rcx = v8181;

    // 0x1422e30a1: mov r13, qword ptr [rbp - 0x50]
    r13 = v5252;

    // 0x1422e30a5: or r14, r13
    r14 = v8201;

    // 0x1422e30a8: sub r9, r8
    r9 = v8088;

    // 0x1422e30ab: sbb rdi, rdx
    rdi = v8102;

    // 0x1422e30ae: mov r8, rdi
    r8 = v8218;

    // 0x1422e30b9: add rcx, r14
    rcx = v8232;

    // 0x1422e30c9: mov rax, rbx
    rax = v7993;

    // 0x1422e30dd: add rdx, r11
    rdx = v8256;

    // 0x1422e30e0: mov r11, r12
    r11 = v8028;

    // 0x1422e30e7: add r11, rdx
    r11 = v8267;

    // 0x1422e30ea: add rax, r9
    rax = v8210;

    // 0x1422e30f0: sub rax, r14
    rax = v8289;

    // 0x1422e30f3: sbb r11, r8
    r11 = v8297;

    // 0x1422e30f6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7094;

    // 0x1422e3102: add rax, rcx
    rax = v8236;

    // 0x1422e3108: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1422e310f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7974;

    // 0x1422e3139: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3218;

    // 0x1422e3150: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3151;

    // 0x1422e3157: lea rcx, [rdx + r8]
    rcx = t193;

    // 0x1422e315b: mov rdi, rcx
    rdi = v8415;

    // 0x1422e3162: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3393;

    // 0x1422e3169: add r9, rdx
    r9 = v8405;

    // 0x1422e316c: sub r9, rdi
    r9 = v8425;

    // 0x1422e3177: sub rcx, rdi
    rcx = v8415;

    // 0x1422e317a: sub rcx, r9
    rcx = v8445;

    // 0x1422e3187: imul rsi, r8
    rsi = t194;

    // 0x1422e318b: add rsi, rdx
    rsi = t195;

    // 0x1422e319c: sub rsi, rdi
    rsi = v8467;

    // 0x1422e319f: sub rdx, rdi
    rdx = v8475;

    // 0x1422e31a2: add rax, rdi
    rax = v8483;

    // 0x1422e31a5: mov rdi, rcx
    rdi = v8453;

    // 0x1422e31ad: sub rsi, rdi
    rsi = v8491;

    // 0x1422e31b0: sub rsi, r9
    rsi = v8521;

    // 0x1422e31b3: sub rdx, rdi
    rdx = v8499;

    // 0x1422e31b6: sub rdx, r9
    rdx = v8537;

    // 0x1422e31b9: add rax, r9
    rax = v8507;

    // 0x1422e31bc: sub rcx, rdi
    rcx = v8453;

    // 0x1422e31bf: add rax, rdi
    rax = v8553;

    // 0x1422e31c6: sub rdx, rsi
    rdx = v8545;

    // 0x1422e31c9: sub rcx, rsi
    rcx = v8561;

    // 0x1422e31cc: add rax, rsi
    rax = v8569;

    // 0x1422e31d4: sub rcx, rdx
    rcx = v8589;

    // 0x1422e31d7: add rax, rdx
    rax = v8597;

    // 0x1422e31ec: add rsi, rcx
    rsi = v8627;

    // 0x1422e31f9: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v3177;

    // 0x1422e3200: mov rcx, r13
    rcx = v8649;

    // 0x1422e3211: mov rax, r13
    rax = v8649;

    // 0x1422e3217: mov r10, rax
    r10 = v8661;

    // 0x1422e321a: add rdx, rcx
    rdx = v8653;

    // 0x1422e321d: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3164;

    // 0x1422e3228: add rbx, rdx
    rbx = v8668;

    // 0x1422e322b: mov rax, qword ptr [rbp - 0xb0]
    rax = v7144;

    // 0x1422e3232: mov rdi, rax
    rdi = v8690;

    // 0x1422e3238: mov r9, rax
    r9 = v8694;

    // 0x1422e323b: mov rcx, rdx
    rcx = v8695;

    // 0x1422e3242: add rcx, rdi
    rcx = v8703;

    // 0x1422e324f: mov r14, rcx
    r14 = v8707;

    // 0x1422e3267: mov r8, rax
    r8 = v8729;

    // 0x1422e326a: mov rdi, rdx
    rdi = v8730;

    // 0x1422e326d: add rdi, r15
    rdi = v8725;

    // 0x1422e3270: add rdi, r14
    rdi = v8719;

    // 0x1422e3273: add r8, r10
    r8 = v8666;

    // 0x1422e3283: mov rax, r13
    rax = v8649;

    // 0x1422e3289: mov r10, rax
    r10 = v8774;

    // 0x1422e329a: add rdx, rax
    rdx = v8783;

    // 0x1422e329d: mov rax, r12
    rax = v8676;

    // 0x1422e32a4: add rax, rdx
    rax = v8787;

    // 0x1422e32a7: mov rbx, rax
    rbx = v8801;

    // 0x1422e32bc: mov rax, r9
    rax = v8699;

    // 0x1422e32c2: add rdx, r11
    rdx = v8817;

    // 0x1422e32c5: add rdx, rcx
    rdx = v8813;

    // 0x1422e32c8: add rax, r10
    rax = v8779;

    // 0x1422e32ce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7094;

    // 0x1422e32da: add rax, r8
    rax = v8754;

    // 0x1422e32e0: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1422e32ff: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3919;

    // 0x1422e3306: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5104;

    // 0x1422e330d: sub rcx, rdx
    rcx = t196;

    // 0x1422e331a: add rax, rcx
    rax = t197;

    // 0x1422e331d: mov r9, qword ptr [rbp - 0x50]
    r9 = v5252;

    // 0x1422e3325: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5540;

    // 0x1422e332c: sub rcx, rdx
    rcx = t198;

    // 0x1422e332f: sub rcx, rax
    rcx = v8951;

    // 0x1422e3332: mov rsi, rcx
    rsi = v8959;

    // 0x1422e333f: add rcx, rsi
    rcx = t199;

    // 0x1422e3349: add rdx, rax
    rdx = v8979;

    // 0x1422e3359: mov r11, qword ptr [rbp - 0x20]
    r11 = v5649;

    // 0x1422e3361: add rax, rcx
    rax = v8997;

    // 0x1422e3376: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4187;

    // 0x1422e3396: add rcx, rdx
    rcx = v9044;

    // 0x1422e33a1: sub rdx, rcx
    rdx = v9040;

    // 0x1422e33ae: add rsi, rdx
    rsi = v9066;

    // 0x1422e33b9: sub rdx, rsi
    rdx = v9058;

    // 0x1422e33c6: add rdi, rdx
    rdi = v9088;

    // 0x1422e33ce: sub rdx, rdi
    rdx = v9080;

    // 0x1422e33db: add r8, rdx
    r8 = v9110;

    // 0x1422e33e2: sub rdx, r8
    rdx = v9102;

    // 0x1422e33ef: add r9, rdx
    r9 = v9132;

    // 0x1422e33f7: sub rdx, r9
    rdx = v9124;

    // 0x1422e3404: add r10, rdx
    r10 = v9154;

    // 0x1422e340b: add rax, qword ptr [rbp - 0x1b8]
    rax = v2831;

    // 0x1422e3412: add rax, rcx
    rax = v9168;

    // 0x1422e3415: add rax, rsi
    rax = v9176;

    // 0x1422e3418: add rax, rdi
    rax = v9184;

    // 0x1422e341b: add rax, r8
    rax = v9192;

    // 0x1422e341e: add rax, r9
    rax = v9200;

    // 0x1422e3421: add rax, r10
    rax = v9208;

    // 0x1422e343f: pop rbp
    rbp = v2057;

    // 0x1403a76fe: mov rsp, r12
    rsp = v8886;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7481;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6802;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7505;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7518;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7693;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7782;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7871;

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
    rbx = v7939;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8349;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8639;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v9274;

    // 0x140043b5b: mov rdi, rdx
    rdi = v9324;

    // 0x140043b5e: mov rbx, rcx
    rbx = v9268;

    // 0x140043b6b: mov rdx, rcx
    rdx = v9268;

    // 0x140043b72: mov r15, rdx
    r15 = v9543;

    // 0x140043b79: mov rcx, rdx
    rcx = v9543;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = v9565;

    // 0x140043b94: xor r15, rbx
    r15 = v9581;

    // 0x140043baf: xor r8, rax
    r8 = v9598;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v9614;

    // 0x14027c200: mov rax, rcx
    rax = v9616;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0x59b5d3d50ed97208;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044960e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412dcb42: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412dcb53: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422e1f4f: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422e1f5e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe9;
    *(uint8_t*)0x7fff001fed46 = 0xc2;
    *(uint8_t*)0x7fff001fed45 = 0x8e;
    *(uint8_t*)0x7fff001fed44 = 0xe9;
    *(uint8_t*)0x7fff001fed43 = 0x75;
    *(uint8_t*)0x7fff001fed42 = 0xd3;
    *(uint8_t*)0x7fff001fed41 = 0x1e;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1422e1f6a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1422e1f73: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t291;
    *(uint8_t*)0x7fff001fed3e = t292;
    *(uint8_t*)0x7fff001fed3d = t293;
    *(uint8_t*)0x7fff001fed3c = t294;
    *(uint8_t*)0x7fff001fed3b = t295;
    *(uint8_t*)0x7fff001fed3a = t296;
    *(uint8_t*)0x7fff001fed39 = t297;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x1422e1f96: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8b744e2a053feabc;

    // 0x1422e1fac: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb237698bd31acc4;

    // 0x1422e1fbd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb237698bd31acc3;

    // 0x1422e1fd5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb5b81d7a2edfb312;

    // 0x1422e201c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1422e2028: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t298;
    *(uint8_t*)0x7fff001fedd6 = t299;
    *(uint8_t*)0x7fff001fedd5 = t300;
    *(uint8_t*)0x7fff001fedd4 = t301;
    *(uint8_t*)0x7fff001fedd3 = t302;
    *(uint8_t*)0x7fff001fedd2 = t303;
    *(uint8_t*)0x7fff001fedd1 = t304;
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x1422e2034: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t305;
    *(uint8_t*)0x7fff001fedce = t306;
    *(uint8_t*)0x7fff001fedcd = t307;
    *(uint8_t*)0x7fff001fedcc = t308;
    *(uint8_t*)0x7fff001fedcb = t309;
    *(uint8_t*)0x7fff001fedca = t310;
    *(uint8_t*)0x7fff001fedc9 = t311;
    *(uint64_t*)0x7fff001fedc8 = v3006;

    // 0x1422e2048: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3021;

    // 0x1422e2057: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3034;

    // 0x1422e2066: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t312;
    *(uint8_t*)0x7fff001fecd6 = t313;
    *(uint8_t*)0x7fff001fecd5 = t314;
    *(uint8_t*)0x7fff001fecd4 = t315;
    *(uint8_t*)0x7fff001fecd3 = t316;
    *(uint8_t*)0x7fff001fecd2 = t317;
    *(uint8_t*)0x7fff001fecd1 = t318;
    *(uint64_t*)0x7fff001fecd0 = v3047;

    // 0x1422e2075: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3060;

    // 0x1422e2084: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t319;
    *(uint8_t*)0x7fff001fecb6 = t320;
    *(uint8_t*)0x7fff001fecb5 = t321;
    *(uint8_t*)0x7fff001fecb4 = t322;
    *(uint8_t*)0x7fff001fecb3 = t323;
    *(uint8_t*)0x7fff001fecb2 = t324;
    *(uint8_t*)0x7fff001fecb1 = t325;
    *(uint64_t*)0x7fff001fecb0 = v3073;

    // 0x1422e2093: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t326;
    *(uint8_t*)0x7fff001fedee = t327;
    *(uint8_t*)0x7fff001feded = t328;
    *(uint8_t*)0x7fff001fedec = t329;
    *(uint8_t*)0x7fff001fedeb = t330;
    *(uint8_t*)0x7fff001fedea = t331;
    *(uint8_t*)0x7fff001fede9 = t332;
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x1422e209f: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t333;
    *(uint8_t*)0x7fff001fecbe = t334;
    *(uint8_t*)0x7fff001fecbd = t335;
    *(uint8_t*)0x7fff001fecbc = t336;
    *(uint8_t*)0x7fff001fecbb = t337;
    *(uint8_t*)0x7fff001fecba = t338;
    *(uint8_t*)0x7fff001fecb9 = t339;
    *(uint64_t*)0x7fff001fecb8 = v3099;

    // 0x1422e20ae: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t340;
    *(uint8_t*)0x7fff001fed7e = t341;
    *(uint8_t*)0x7fff001fed7d = t342;
    *(uint8_t*)0x7fff001fed7c = t343;
    *(uint8_t*)0x7fff001fed7b = t344;
    *(uint8_t*)0x7fff001fed7a = t345;
    *(uint8_t*)0x7fff001fed79 = t346;
    *(uint64_t*)0x7fff001fed78 = v3112;

    // 0x1422e20bd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3125;

    // 0x1422e20cc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3138;

    // 0x1422e20db: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t347;
    *(uint8_t*)0x7fff001fed4e = t348;
    *(uint8_t*)0x7fff001fed4d = t349;
    *(uint8_t*)0x7fff001fed4c = t350;
    *(uint8_t*)0x7fff001fed4b = t351;
    *(uint8_t*)0x7fff001fed4a = t352;
    *(uint8_t*)0x7fff001fed49 = t353;
    *(uint64_t*)0x7fff001fed48 = v3151;

    // 0x1422e20ea: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3164;

    // 0x1422e20f9: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3177;

    // 0x1422e210e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3192;

    // 0x1422e212b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0x80;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xe0;
    *(uint8_t*)0x7fff001fec91 = 0x10;
    *(uint64_t*)0x7fff001fec90 = v3218;

    // 0x1422e2148: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v2831;

    // 0x1422e21ac: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x1422e21c0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3216;

    // 0x1422e2223: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3357;

    // 0x1422e2251: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x1422e2258: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3591;

    // 0x1422e230a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x4;
    *(uint8_t*)0x7fff001fedb9 = 0x3b;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x1422e2373: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0xdd;
    *(uint8_t*)0x7fff001fec9e = 0x7a;
    *(uint8_t*)0x7fff001fec9d = 0x6;
    *(uint8_t*)0x7fff001fec9c = 0x16;
    *(uint8_t*)0x7fff001fec9b = 0x45;
    *(uint8_t*)0x7fff001fec9a = 0xac;
    *(uint8_t*)0x7fff001fec99 = 0x32;
    *(uint64_t*)0x7fff001fec98 = v3919;

    // 0x1422e239c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x1422e23ad: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2962;

    // 0x1422e23eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4068;

    // 0x1422e2432: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3df3d88f10acefbe;

    // 0x1422e2439: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4170;

    // 0x1422e244d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4187;

    // 0x1422e24b7: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3650;

    // 0x1422e24d4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4347;

    // 0x1422e24f1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xca;
    *(uint8_t*)0x7fff001fed16 = 0x58;
    *(uint8_t*)0x7fff001fed15 = 0x3f;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0x75;
    *(uint8_t*)0x7fff001fed12 = 0xe3;
    *(uint8_t*)0x7fff001fed11 = 0xd3;
    *(uint64_t*)0x7fff001fed10 = v4380;

    // 0x1422e24fe: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4398;

    // 0x1422e2541: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x76;
    *(uint8_t*)0x7fff001fed1e = 0xb9;
    *(uint8_t*)0x7fff001fed1d = 0x6b;
    *(uint8_t*)0x7fff001fed1c = 0xb1;
    *(uint8_t*)0x7fff001fed1b = 0x8d;
    *(uint8_t*)0x7fff001fed1a = 0xc6;
    *(uint8_t*)0x7fff001fed19 = 0xd3;
    *(uint64_t*)0x7fff001fed18 = v4473;

    // 0x1422e254c: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1422e259a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0x84;
    *(uint8_t*)0x7fff001fed25 = 0x80;
    *(uint8_t*)0x7fff001fed24 = 0x56;
    *(uint8_t*)0x7fff001fed23 = 0xb3;
    *(uint8_t*)0x7fff001fed22 = 0x87;
    *(uint8_t*)0x7fff001fed21 = 0x22;
    *(uint64_t*)0x7fff001fed20 = v4582;

    // 0x1422e25a7: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1422e25f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4697;

    // 0x1422e26ea: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3689;

    // 0x1422e2709: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5020;

    // 0x1422e274a: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t354;
    *(uint8_t*)0x7fff001fecee = t355;
    *(uint8_t*)0x7fff001feced = t356;
    *(uint8_t*)0x7fff001fecec = t357;
    *(uint8_t*)0x7fff001feceb = t358;
    *(uint8_t*)0x7fff001fecea = t359;
    *(uint8_t*)0x7fff001fece9 = t360;
    *(uint64_t*)0x7fff001fece8 = v5104;

    // 0x1422e27c2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5252;

    // 0x1422e27eb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5305;

    // 0x1422e2800: cmp rdx, rax
    *(bytes<0>*)<sym> = t361;

    // 0x1422e2840: cmp r8, rax
    *(bytes<0>*)<sym> = t362;

    // 0x1422e2847: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t363;
    *(uint8_t*)0x7fff001fee2e = t363;

    // 0x1422e2884: cmp r8, rax
    *(bytes<0>*)<sym> = t364;

    // 0x1422e288b: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t365;
    *(uint8_t*)0x7fff001fee2f = t365;

    // 0x1422e28bb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t366;
    *(uint8_t*)0x7fff001fecf6 = t367;
    *(uint8_t*)0x7fff001fecf5 = t368;
    *(uint8_t*)0x7fff001fecf4 = t369;
    *(uint8_t*)0x7fff001fecf3 = t370;
    *(uint8_t*)0x7fff001fecf2 = t371;
    *(uint8_t*)0x7fff001fecf1 = t372;
    *(uint64_t*)0x7fff001fecf0 = v5540;

    // 0x1422e28f5: mov eax, r13d
    *(bytes<0>*)<sym> = t373;

    // 0x1422e28fe: movzx eax, al
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x1422e2904: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5649;

    // 0x1422e290f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xe9;
    *(uint8_t*)0x7fff001fed66 = 0xdb;
    *(uint8_t*)0x7fff001fed65 = 0x6f;
    *(uint8_t*)0x7fff001fed64 = 0x4f;
    *(uint8_t*)0x7fff001fed63 = 0x5a;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0x39;
    *(uint64_t*)0x7fff001fed60 = v5671;

    // 0x1422e294e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5736;

    // 0x1422e2969: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5754;

    // 0x1422e2998: mov r8d, r15d
    *(bytes<0>*)<sym> = t376;

    // 0x1422e299b: and r8d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x1422e29a4: mov eax, r15d
    *(bytes<0>*)<sym> = t376;

    // 0x1422e29a7: and eax, r12d
    *(bytes<0>*)<sym> = t378;

    // 0x1422e29aa: add eax, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1422e29ac: add r12d, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x1422e29af: and r12d, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1422e29b2: neg eax
    *(bytes<0>*)<sym> = t382;

    // 0x1422e29b4: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t383;

    // 0x1422e29b8: add edi, 0x23a5dd26
    *(bytes<0>*)<sym> = t384;

    // 0x1422e29be: and edi, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x1422e29c7: mov r13d, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x1422e29ca: and r13d, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x1422e29d4: and eax, 0x3f6e27e6
    *(bytes<0>*)<sym> = t388;

    // 0x1422e29db: cmp edi, r12d
    *(bytes<0>*)<sym> = t389;

    // 0x1422e29e1: cmp r12d, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x1422e29e4: adc r14d, 0x5fb713f3
    *(bytes<0>*)<sym> = t391;

    // 0x1422e29ee: sub r8d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x1422e29f1: sub r8d, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x1422e29fe: and r12d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x1422e2a01: and r14d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1422e2a0b: or eax, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x1422e2a0d: neg eax
    *(bytes<0>*)<sym> = t397;

    // 0x1422e2a0f: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t398;

    // 0x1422e2a19: cmp r12d, r14d
    *(bytes<0>*)<sym> = t399;

    // 0x1422e2a21: cmp r14d, r13d
    *(bytes<0>*)<sym> = t400;

    // 0x1422e2a3a: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v6146;

    // 0x1422e2a5a: movzx ecx, r8b
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x1422e2a84: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6261;

    // 0x1422e2abd: mov eax, r8d
    *(bytes<0>*)<sym> = t403;

    // 0x1422e2ac0: and eax, 0x5acc7eb
    *(bytes<0>*)<sym> = t404;

    // 0x1422e2ac5: add eax, eax
    *(bytes<0>*)<sym> = t405;

    // 0x1422e2acc: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t406;

    // 0x1422e2ad6: and edx, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x1422e2ad9: neg eax
    *(bytes<0>*)<sym> = t408;

    // 0x1422e2adb: lea r14d, [r8 + rax]
    *(bytes<0>*)<sym> = t409;

    // 0x1422e2adf: add r14d, 0xdacc7eb
    *(bytes<0>*)<sym> = t410;

    // 0x1422e2ae6: and r14d, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x1422e2afa: and esi, 0x2599807
    *(bytes<0>*)<sym> = t412;

    // 0x1422e2b02: cmp edx, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x1422e2b0a: cmp r14d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x1422e2b10: add r11d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x1422e2b18: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t416;

    // 0x1422e2b1e: sub ebx, esi
    *(bytes<0>*)<sym> = t417;

    // 0x1422e2b20: sub ebx, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1422e2b2c: and edx, r15d
    *(bytes<0>*)<sym> = t419;

    // 0x1422e2b2f: and r8d, r15d
    *(bytes<0>*)<sym> = t420;

    // 0x1422e2b56: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t421;

    // 0x1422e2b69: cmp edx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x1422e2b72: cmp r8d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1422e2b78: add esi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x1422e2b92: movzx eax, r11b
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x1422e2c30: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6871;

    // 0x1422e2c3a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6884;

    // 0x1422e2c4c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t427;
    *(uint8_t*)0x7fff001fedd6 = t428;
    *(uint8_t*)0x7fff001fedd5 = t429;
    *(uint8_t*)0x7fff001fedd4 = t430;
    *(uint8_t*)0x7fff001fedd3 = t431;
    *(uint8_t*)0x7fff001fedd2 = t432;
    *(uint8_t*)0x7fff001fedd1 = t433;
    *(uint64_t*)0x7fff001fedd0 = v6916;

    // 0x1422e2c62: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v6951;

    // 0x1422e2cb2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7018;

    // 0x1422e2ce6: movzx r8d, r8b
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x1422e2ced: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7094;

    // 0x1422e2cf3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7112;

    // 0x1422e2d00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7144;

    // 0x1422e2d33: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7192;

    // 0x1422e2d6a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7239;

    // 0x1422e2dc3: cmp edx, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1422e2dd7: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1422e2de2: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1422e2ded: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1422e2dfd: mov qword ptr [r10], rcx
    *(uint64_t*)0x7fff001fee40 = v7466;

    // 0x1422e2e04: mov qword ptr [r10 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v7481;

    // 0x1422e2e08: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v6802;

    // 0x1422e2e10: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t450;
    *(uint8_t*)0x7fff001fee96 = t451;
    *(uint8_t*)0x7fff001fee95 = t452;
    *(uint8_t*)0x7fff001fee94 = t453;
    *(uint8_t*)0x7fff001fee93 = t454;
    *(uint8_t*)0x7fff001fee92 = t455;
    *(uint8_t*)0x7fff001fee91 = t456;
    *(uint64_t*)0x7fff001fee90 = v7505;

    // 0x1422e2e18: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t457;
    *(uint8_t*)0x7fff001feece = t458;
    *(uint8_t*)0x7fff001feecd = t459;
    *(uint8_t*)0x7fff001feecc = t460;
    *(uint8_t*)0x7fff001feecb = t461;
    *(uint8_t*)0x7fff001feeca = t462;
    *(uint8_t*)0x7fff001feec9 = t463;
    *(uint64_t*)0x7fff001feec8 = v7518;

    // 0x1422e2e23: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7531;

    // 0x1422e2e2e: mov qword ptr [r10 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7544;

    // 0x1422e2e35: mov qword ptr [r10 + 0xe0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7265;

    // 0x1422e2ea8: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v7693;

    // 0x1422e2f09: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7782;

    // 0x1422e2f5e: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t471;
    *(uint8_t*)0x7fff001fef46 = t472;
    *(uint8_t*)0x7fff001fef45 = t473;
    *(uint8_t*)0x7fff001fef44 = t474;
    *(uint8_t*)0x7fff001fef43 = t475;
    *(uint8_t*)0x7fff001fef42 = t476;
    *(uint8_t*)0x7fff001fef41 = t477;
    *(uint64_t*)0x7fff001fef40 = v7871;

    // 0x1422e2fa4: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t478;
    *(uint8_t*)0x7fff001fef96 = t479;
    *(uint8_t*)0x7fff001fef95 = t480;
    *(uint8_t*)0x7fff001fef94 = t481;
    *(uint8_t*)0x7fff001fef93 = t482;
    *(uint8_t*)0x7fff001fef92 = t483;
    *(uint8_t*)0x7fff001fef91 = t484;
    *(uint64_t*)0x7fff001fef90 = v7939;

    // 0x1422e2fc3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t485;
    *(uint8_t*)0x7fff001fed7e = t486;
    *(uint8_t*)0x7fff001fed7d = t487;
    *(uint8_t*)0x7fff001fed7c = t488;
    *(uint8_t*)0x7fff001fed7b = t489;
    *(uint8_t*)0x7fff001fed7a = t490;
    *(uint8_t*)0x7fff001fed79 = t491;
    *(uint64_t*)0x7fff001fed78 = v7974;

    // 0x1422e3116: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t492;
    *(uint8_t*)0x7fff001fef9e = t493;
    *(uint8_t*)0x7fff001fef9d = t494;
    *(uint8_t*)0x7fff001fef9c = t495;
    *(uint8_t*)0x7fff001fef9b = t496;
    *(uint8_t*)0x7fff001fef9a = t497;
    *(uint8_t*)0x7fff001fef99 = t498;
    *(uint64_t*)0x7fff001fef98 = v8349;

    // 0x1422e311d: mov qword ptr [r10 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8331;

    // 0x1422e3124: mov qword ptr [r10 + 0x168], r11
    *(uint64_t*)0x7fff001fefa8 = v8339;

    // 0x1422e32e7: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8639;

    // 0x1422e32ef: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8870;

    // 0x1422e32f7: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8878;

    // 0x1422e3364: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9011;

    // 0x1403a7701: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x1403a7706;

    // 0x1403a770e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7712;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t499;
    *(uint8_t*)0x7fff001feff6 = t500;
    *(uint8_t*)0x7fff001feff5 = t501;
    *(uint8_t*)0x7fff001feff4 = t502;
    *(uint8_t*)0x7fff001feff3 = t503;
    *(uint8_t*)0x7fff001feff2 = t504;
    *(uint8_t*)0x7fff001feff1 = t505;
    *(uint64_t*)0x7fff001feff0 = v9304;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t506;
    *(uint8_t*)0x7fff001fefee = t507;
    *(uint8_t*)0x7fff001fefed = t508;
    *(uint8_t*)0x7fff001fefec = t509;
    *(uint8_t*)0x7fff001fefeb = t510;
    *(uint8_t*)0x7fff001fefea = t511;
    *(uint8_t*)0x7fff001fefe9 = t512;
    *(uint64_t*)0x7fff001fefe8 = v9280;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t513;
    *(uint8_t*)0x7fff001fefe6 = t514;
    *(uint8_t*)0x7fff001fefe5 = t515;
    *(uint8_t*)0x7fff001fefe4 = t516;
    *(uint8_t*)0x7fff001fefe3 = t517;
    *(uint8_t*)0x7fff001fefe2 = t518;
    *(uint8_t*)0x7fff001fefe1 = t519;
    *(uint64_t*)0x7fff001fefe0 = v9302;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9278;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t520;
    *(uint8_t*)0x7fff001fefd6 = t521;
    *(uint8_t*)0x7fff001fefd5 = t522;
    *(uint8_t*)0x7fff001fefd4 = t523;
    *(uint8_t*)0x7fff001fefd3 = t524;
    *(uint8_t*)0x7fff001fefd2 = t525;
    *(uint8_t*)0x7fff001fefd1 = t526;
    *(uint64_t*)0x7fff001fefd0 = v9288;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t527;
    *(uint8_t*)0x7fff001fefce = t528;
    *(uint8_t*)0x7fff001fefcd = t529;
    *(uint8_t*)0x7fff001fefcc = t530;
    *(uint8_t*)0x7fff001fefcb = t531;
    *(uint8_t*)0x7fff001fefca = t532;
    *(uint8_t*)0x7fff001fefc9 = t533;
    *(uint64_t*)0x7fff001fefc8 = v9320;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t534;
    *(uint8_t*)0x7fff001fefc6 = t535;
    *(uint8_t*)0x7fff001fefc5 = t536;
    *(uint8_t*)0x7fff001fefc4 = t537;
    *(uint8_t*)0x7fff001fefc3 = t538;
    *(uint8_t*)0x7fff001fefc2 = t539;
    *(uint8_t*)0x7fff001fefc1 = t540;
    *(uint64_t*)0x7fff001fefc0 = v9318;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x59b5d3d50ed971c8;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0x59b5d3d50ed96ee8;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xf0;
    *(uint64_t*)0x7fff001fee80 = v9535;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9641;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = 0x59;
    *(uint8_t*)0x7fff001fee6e = 0xb5;
    *(uint8_t*)0x7fff001fee6d = 0xd3;
    *(uint8_t*)0x7fff001fee6c = 0xd5;
    *(uint8_t*)0x7fff001fee6b = 0xe;
    *(uint8_t*)0x7fff001fee6a = 0xd9;
    *(uint8_t*)0x7fff001fee69 = 0x72;
    *(uint64_t*)0x7fff001fee68 = v9600;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9643;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9616;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9637;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9537;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```

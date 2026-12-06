# Devirtualized pseudocode — chain bdll_1803b635d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b635d` |
| seed | `0xa9274757d344f44c` |
| insns_emulated | `3528` |
| expected_insns | `1032` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc04e65471dae3ea7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 5994 |
| stmts after lifting | 2345 |
| constant-only writes before fold | 1324 |
| constant-only writes after fold  | 1324 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 722 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x7a71cd1507b2563
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc04e65471dae3ea9
```

## CSE common sub-expressions

```
    t1 = (v4423 ^ v4421)
    t2 = (v4425 * v4421)
    t3 = (v4436 >> 0x3c)
    t4 = (v4445 >> 0x20)
    t5 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
    t6 = (v4454 ^ v4432)
    t7 = (v4461 * v4421)
    t8 = (v4474 ^ v4472)
    t9 = (v4476 * v4472)
   t10 = (v4487 >> 0x3c)
   t11 = (v4496 >> 0x20)
   t12 = (v4498 >> (zext<64>(extract<7:0>(v4489)) & 0x3f))
   t13 = (v4505 ^ v4483)
   t14 = (v4512 * v4472)
   t15 = (v4519 ^ v4468)
   t16 = (v4532 ^ v4530)
   t17 = (v4545 * v4530)
   t18 = (v4556 >> 0x3c)
   t19 = (v4565 >> 0x20)
   t20 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t21 = (v4581 ^ v4523)
   t22 = (v4574 ^ v4552)
   t23 = (v4590 * v4530)
   t24 = (v4597 ^ v4468)
   t25 = (v4608 ^ v4601)
   t26 = (v4610 | v4583)
   t27 = (v4419 ^ v4624)
   t28 = (v4626 * v4624)
   t29 = (v4637 >> 0x3c)
   t30 = (v4646 >> 0x20)
   t31 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t32 = (v4655 ^ v4633)
   t33 = (v4662 * v4624)
   t34 = (v4669 ^ v4468)
   t35 = (v4680 ^ v4673)
   t36 = (v4682 | v4617)
   t37 = concat(extract<63:8>(v4689), ((v4694 == 0) ? 0x1 : 0x0))
   t38 = concat(0x653e50dc40478f, (0x1 & ((v4694 == 0) ? 0x1 : 0x0)))
   t39 = concat(0x653e50dc40478f, ((0x1 & ((v4694 == 0) ? 0x1 : 0x0)) & 0x1))
   t40 = zext<?>(v4720)
   t41 = zext<?>(v4725)
   t42 = (v4836 ^ v4834)
   t43 = (v4838 * v4834)
   t44 = (v4849 >> 0x3c)
   t45 = (v4858 >> 0x20)
   t46 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
   t47 = (v4867 ^ v4845)
   t48 = (v4883 ^ v4881)
   t49 = (v4885 * v4881)
   t50 = (v4896 >> 0x3c)
   t51 = (v4905 >> 0x20)
   t52 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t53 = (v4874 * v4834)
   t54 = (v4914 ^ v4892)
   t55 = (v4925 * v4881)
   t56 = (v4822 * v4726)
   t57 = (v4951 + v4800)
   t58 = (v4961 - v4953)
   t59 = (v4921 ^ v4932)
   t60 = concat(0x0, ((v5003 == 1) ? 0x1 : 0x0))
   t61 = (v5013 ^ v5011)
   t62 = (v5015 * v5011)
   t63 = (v5026 >> 0x3c)
   t64 = (v5035 >> 0x20)
   t65 = (v5037 >> (zext<64>(extract<7:0>(v5028)) & 0x3f))
   t66 = (v5044 ^ v5022)
   t67 = (v5051 * v5011)
   t68 = (v5058 ^ v4932)
   t69 = concat(0x0, ((v5084 == 1) ? 0x1 : 0x0))
   t70 = (v5101 ^ v5099)
   t71 = (v5103 * v5099)
   t72 = (v5114 >> 0x3c)
   t73 = (v5123 >> 0x20)
   t74 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t75 = (v5132 ^ v5110)
   t76 = (v5139 * v5099)
   t77 = concat(0x0, (((v5003 == 1) ? 0x1 : 0x0) & ((v5084 == 1) ? 0x1 : 0x0)))
   t78 = zext<?>(v5161)
   t79 = concat(extract<63:8>(v5162), 0x0)
   t80 = (v5146 ^ v4932)
   t81 = concat(0x0, ((v5193 == 1) ? 0x1 : 0x0))
   t82 = (v4830 ^ v5204)
   t83 = (v5206 * v5204)
   t84 = (v5217 >> 0x3c)
   t85 = (v5226 >> 0x20)
   t86 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
   t87 = (v5235 ^ v5213)
   t88 = (v5326 * v5204)
   t89 = (v5333 ^ v4932)
   t90 = (v5355 - v4059)
   t91 = (v5365 - v4936)
   t92 = (v5389 + v5381)
   t93 = (v4953 + v5244)
   t94 = (v5407 + v5428)
   t95 = (v5466 - v5468)
   t96 = (v5546 ^ v5694)
   t97 = (v5527 & v5696)
   t98 = (v5710 - v5703)
   t99 = (v5739 - v5703)
  t100 = (v5746 - v5731)
  t101 = (v5762 + v5754)
  t102 = (v5703 + v5731)
  t103 = (v5780 - v5731)
  t104 = (v5764 * v4726)
  t105 = (v5772 + v5790)
  t106 = (v5782 - v5790)
  t107 = (v5696 >> 0x1e)
  t108 = zext<?>(v5880)
  t109 = zext<?>(v5888)
  t110 = zext<?>(v5897)
  t111 = zext<?>(v5904)
  t112 = (v5694 >> 0x14)
  t113 = zext<?>(v5929)
  t114 = (v5937 - v5869)
  t115 = (v5869 + v5958)
  t116 = zext<?>(v5996)
  t117 = zext<?>(v5999)
  t118 = zext<?>(v6007)
  t119 = zext<?>(v6015)
  t120 = (v5900 >> 0x15)
  t121 = zext<?>(v6041)
  t122 = zext<?>(v6044)
  t123 = concat(0x0, (((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((~(v6073) & ~(v6077)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6088)
  t126 = zext<?>(v6099)
  t127 = zext<?>(v6108)
  t128 = (v6109 << 0x15)
  t129 = (v6016 | v6119)
  t130 = (v6135 >> 0x29)
  t131 = zext<?>(v6153)
  t132 = zext<?>(v6172)
  t133 = zext<?>(v6180)
  t134 = (v6133 >> 0x2a)
  t135 = zext<?>(v6215)
  t136 = zext<?>(v6224)
  t137 = concat(0x0, (((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6256)
  t139 = concat(0x0, ((v6277 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6281)
  t141 = zext<?>(v6284)
  t142 = zext<?>(v6292)
  t143 = concat(0x0, (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6317)
  t145 = zext<?>(v6320)
  t146 = zext<?>(v6329)
  t147 = concat(0x0, ((v6350 == 1) ? 0x1 : 0x0))
  t148 = (v6354 & v6126)
  t149 = zext<?>(v6363)
  t150 = zext<?>(v6366)
  t151 = zext<?>(v6374)
  t152 = zext<?>(v6382)
  t153 = zext<?>(v6393)
  t154 = zext<?>(v6401)
  t155 = zext<?>(v6410)
  t156 = zext<?>(v6419)
  t157 = (v6411 << 0x2a)
  t158 = (v6356 | v6427)
  t159 = (v6443 >> 0x3f)
  t160 = zext<?>(v6461)
  t161 = (v6441 >> 0x3e)
  t162 = concat(extract<63:8>(v6225), (((~(v6499) & ~(v6503)) == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((v6277 == 1) ? 0x1 : 0x0) & v6253))
  t164 = concat(0x0, ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) | (((v6277 == 1) ? 0x1 : 0x0) & v6253)))
  t165 = zext<?>(v6521)
  t166 = concat(extract<63:8>(v6462), ((v6535 == 1) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v6462), (((v6535 == 1) ? 0x1 : 0x0) & ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) | (((v6277 == 1) ? 0x1 : 0x0) & v6253))))
  t168 = concat(extract<63:8>(v6462), ((((v6535 == 1) ? 0x1 : 0x0) & ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) | (((v6277 == 1) ? 0x1 : 0x0) & v6253))) | (((~(v6499) & ~(v6503)) == 1) ? 0x1 : 0x0)))
  t169 = concat(extract<63:8>(v6462), (((((v6535 == 1) ? 0x1 : 0x0) & ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) | (((v6277 == 1) ? 0x1 : 0x0) & v6253))) | (((~(v6499) & ~(v6503)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6445)))
  t170 = concat(extract<63:8>(v6602), (((~(v6562) & ~(v6566)) == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v6350 == 1) ? 0x1 : 0x0) & v6085))
  t172 = concat(0x0, ((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & v6085)))
  t173 = zext<?>(v6631)
  t174 = zext<?>(v6640)
  t175 = concat(0x0, ((v6654 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v6654 == 1) ? 0x1 : 0x0) & ((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & v6085))))
  t177 = concat(0x0, ((((v6654 == 1) ? 0x1 : 0x0) & ((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & v6085))) | (((~(v6562) & ~(v6566)) == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((v6654 == 1) ? 0x1 : 0x0) & ((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & v6085))) | (((~(v6562) & ~(v6566)) == 1) ? 0x1 : 0x0)) ^ (((((v6535 == 1) ? 0x1 : 0x0) & ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) | (((v6277 == 1) ? 0x1 : 0x0) & v6253))) | (((~(v6499) & ~(v6503)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6445))))
  t179 = zext<?>(v6680)
  t180 = (v6681 << 0x3f)
  t181 = ((extract<0:0>((v6434 >> 0x3f)) == 0) ? v6434 : (v6434 & (v6434 - 0x8000000000000000)))
  t182 = (v6691 - v6693)
  t183 = (v6695 + v6683)
  t184 = (v6703 * v4726)
  t185 = (v6693 + v6721)
  t186 = -(v6721)
  t187 = zext<?>(v7069)
  t188 = concat(extract<63:8>(v7070), 0x0)
  t189 = (v7167 + v5337)
  t190 = zext<?>(v7214)
  t191 = (v7175 >> 0x8)
  t192 = (v7217 - v7207)
  t193 = concat(extract<63:8>(v7215), extract<7:0>(v7175))
  t194 = zext<?>(v7754)
  t195 = concat(extract<63:16>(v7755), 0x0)
  t196 = concat(extract<63:8>(v7757), 0x0)
  t197 = (v7867 * v4726)
  t198 = (v7857 - v7875)
  t199 = (v7887 + v7879)
  t200 = (v7911 + v7875)
  t201 = (v7937 + v7935)
  t202 = (v7939 + v5438)
  t203 = zext<?>(v8129)
  t204 = (v8134 * v8132)
  t205 = (v8140 >> 0x20)
  t206 = (v8149 >> 0x3c)
  t207 = (v8142 >> (zext<64>(extract<7:0>(v8151)) & 0x3f))
  t208 = (v8158 ^ v8136)
  t209 = (v8165 * v8132)
  t210 = (v8172 ^ v8127)
  t211 = zext<?>(v8183)
  t212 = zext<?>(v8188)
  t213 = (v8198 * v8176)
  t214 = (v8204 ^ v8200)
  t215 = (v8206 * v8196)
  t216 = (v8217 * v8176)
  t217 = (v8223 ^ v8219)
  t218 = ((v8238 == 0) ? v8213 : v8225)
  t219 = (v8255 * v8176)
  t220 = -(v8257)
  t221 = (v8273 * v8176)
  t222 = -(v8275)
  t223 = (v8291 * v8176)
  t224 = -(v8293)
  t225 = (v8309 * v8176)
  t226 = (v8315 ^ v8127)
  t227 = (v8317 ^ v8311)
  t228 = (v8331 * v8176)
  t229 = (v8337 - v8333)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2247)
  t287 = extract<55:48>(v2247)
  t288 = extract<47:40>(v2247)
  t289 = extract<39:32>(v2247)
  t290 = extract<31:24>(v2247)
  t291 = extract<23:16>(v2247)
  t292 = extract<15:8>(v2247)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v4419)
  t315 = extract<55:48>(v4419)
  t316 = extract<47:40>(v4419)
  t317 = extract<39:32>(v4419)
  t318 = extract<31:24>(v4419)
  t319 = extract<23:16>(v4419)
  t320 = extract<15:8>(v4419)
  t321 = ((0x1 & ((v4694 == 0) ? 0x1 : 0x0)) & 0x1)
  t322 = zext<?>(v4719)
  t323 = (0x1 & v4720)
  t324 = extract<63:56>(v4726)
  t325 = extract<55:48>(v4726)
  t326 = extract<47:40>(v4726)
  t327 = extract<39:32>(v4726)
  t328 = extract<31:24>(v4725)
  t329 = extract<23:16>(v4725)
  t330 = extract<15:8>(v4725)
  t331 = (v4988 - v4995)
  t332 = ((v5003 == 1) ? 0x1 : 0x0)
  t333 = (v5062 - v5069)
  t334 = (((v5003 == 1) ? 0x1 : 0x0) & ((v5084 == 1) ? 0x1 : 0x0))
  t335 = extract<31:0>(v5150)
  t336 = (v5171 - v5178)
  t337 = ((v5193 == 1) ? 0x1 : 0x0)
  t338 = extract<31:0>(v5195)
  t339 = extract<63:56>(v5270)
  t340 = extract<55:48>(v5270)
  t341 = extract<47:40>(v5270)
  t342 = extract<39:32>(v5270)
  t343 = extract<31:24>(v5270)
  t344 = extract<23:16>(v5270)
  t345 = extract<15:8>(v5270)
  t346 = extract<63:56>(v5283)
  t347 = extract<55:48>(v5283)
  t348 = extract<47:40>(v5283)
  t349 = extract<39:32>(v5283)
  t350 = extract<31:24>(v5283)
  t351 = extract<23:16>(v5283)
  t352 = extract<15:8>(v5283)
  t353 = extract<63:56>(v5296)
  t354 = extract<55:48>(v5296)
  t355 = extract<47:40>(v5296)
  t356 = extract<39:32>(v5296)
  t357 = extract<31:24>(v5296)
  t358 = extract<23:16>(v5296)
  t359 = extract<15:8>(v5296)
  t360 = extract<63:56>(v5337)
  t361 = extract<55:48>(v5337)
  t362 = extract<47:40>(v5337)
  t363 = extract<39:32>(v5337)
  t364 = extract<31:24>(v5337)
  t365 = extract<23:16>(v5337)
  t366 = extract<15:8>(v5337)
  t367 = extract<63:56>(v5438)
  t368 = extract<55:48>(v5438)
  t369 = extract<47:40>(v5438)
  t370 = extract<39:32>(v5438)
  t371 = extract<31:24>(v5438)
  t372 = extract<23:16>(v5438)
  t373 = extract<15:8>(v5438)
  t374 = extract<63:56>(v5495)
  t375 = extract<55:48>(v5495)
  t376 = extract<47:40>(v5495)
  t377 = extract<39:32>(v5495)
  t378 = extract<31:24>(v5495)
  t379 = extract<23:16>(v5495)
  t380 = extract<15:8>(v5495)
  t381 = extract<63:56>(v5814)
  t382 = extract<55:48>(v5814)
  t383 = extract<47:40>(v5814)
  t384 = extract<39:32>(v5814)
  t385 = extract<31:24>(v5814)
  t386 = extract<23:16>(v5814)
  t387 = extract<15:8>(v5814)
  t388 = (0x2b5f6053 & extract<31:0>(v5878))
  t389 = (v5880 + v5880)
  t390 = extract<31:0>((v5844 + v5694))
  t391 = (v5897 - v5888)
  t392 = (extract<31:0>(v5913) & 0xd025d2b5)
  t393 = extract<63:56>(v5939)
  t394 = extract<55:48>(v5939)
  t395 = extract<47:40>(v5939)
  t396 = extract<39:32>(v5939)
  t397 = extract<31:24>(v5939)
  t398 = extract<23:16>(v5939)
  t399 = extract<15:8>(v5939)
  t400 = extract<63:56>(v5958)
  t401 = extract<55:48>(v5958)
  t402 = extract<47:40>(v5958)
  t403 = extract<39:32>(v5958)
  t404 = extract<31:24>(v5958)
  t405 = extract<23:16>(v5958)
  t406 = extract<15:8>(v5958)
  t407 = extract<63:56>(v5973)
  t408 = extract<55:48>(v5973)
  t409 = extract<47:40>(v5973)
  t410 = extract<39:32>(v5973)
  t411 = extract<31:24>(v5973)
  t412 = extract<23:16>(v5973)
  t413 = extract<15:8>(v5973)
  t414 = extract<31:0>(v5994)
  t415 = (v5996 & 0x1fffff)
  t416 = (v5897 & 0x1fffff)
  t417 = (v5904 & 0x1fffff)
  t418 = extract<31:0>((v6034 + v6025))
  t419 = (extract<31:0>(v6025) & 0x1fffff)
  t420 = (v5999 - v6007)
  t421 = (v6015 - v6007)
  t422 = extract<31:0>(v6079)
  t423 = (v6041 + extract<31:0>(v6062))
  t424 = (v6088 - v5929)
  t425 = (v6099 - extract<31:0>(v6079))
  t426 = (extract<31:0>(v6137) & 0xc0681)
  t427 = extract<63:56>(v6154)
  t428 = extract<55:48>(v6154)
  t429 = extract<47:40>(v6154)
  t430 = extract<39:32>(v6154)
  t431 = extract<31:24>(v6153)
  t432 = extract<23:16>(v6153)
  t433 = extract<15:8>(v6153)
  t434 = (v6088 & 0x1fffff)
  t435 = (v6108 & 0x1fffff)
  t436 = (0x60340 + extract<31:0>(v6188))
  t437 = (extract<31:0>(v6188) & 0x1fffff)
  t438 = (v6044 - v6172)
  t439 = (((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0)
  t440 = extract<31:0>(v6062)
  t441 = (0x6812e95a + extract<31:0>(v6062))
  t442 = (v6256 & 0x1fffff)
  t443 = extract<31:0>(v6279)
  t444 = (v6281 & extract<31:0>(v6062))
  t445 = (v6284 | extract<31:0>(v6247))
  t446 = (v6180 - v6172)
  t447 = (v5929 + v6317)
  t448 = -(v6320)
  t449 = (v6329 & 0x1fffff)
  t450 = extract<31:0>(v6352)
  t451 = (v6363 & v6317)
  t452 = (v6366 | extract<31:0>(v6315))
  t453 = (v6215 + v6292)
  t454 = (v6382 & 0x1fffff)
  t455 = (v6382 - v6153)
  t456 = (v6401 - v6374)
  t457 = (0x1fffff & v6410)
  t458 = extract<31:0>(v6445)
  t459 = (v6224 - v6393)
  t460 = (v6292 + 0x60340)
  t461 = (v6521 & 0x1fffff)
  t462 = (v6419 - v6393)
  t463 = extract<63:56>(v6574)
  t464 = extract<55:48>(v6574)
  t465 = extract<47:40>(v6574)
  t466 = extract<39:32>(v6574)
  t467 = extract<31:24>(v6574)
  t468 = extract<23:16>(v6574)
  t469 = extract<15:8>(v6574)
  t470 = extract<63:56>(v6589)
  t471 = extract<55:48>(v6589)
  t472 = extract<47:40>(v6589)
  t473 = extract<39:32>(v6589)
  t474 = extract<31:24>(v6589)
  t475 = extract<23:16>(v6589)
  t476 = extract<15:8>(v6589)
  t477 = extract<63:56>(v6602)
  t478 = extract<55:48>(v6602)
  t479 = extract<47:40>(v6602)
  t480 = extract<39:32>(v6602)
  t481 = extract<31:24>(v6602)
  t482 = extract<23:16>(v6602)
  t483 = extract<15:8>(v6602)
  t484 = (v6374 + v6153)
  t485 = -(v6631)
  t486 = (v6640 & 0x1fffff)
  t487 = (((((v6654 == 1) ? 0x1 : 0x0) & ((((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0) | (((v6350 == 1) ? 0x1 : 0x0) & v6085))) | (((~(v6562) & ~(v6566)) == 1) ? 0x1 : 0x0)) ^ (((((v6535 == 1) ? 0x1 : 0x0) & ((((~(v6241) & ~(v6245)) == 1) ? 0x1 : 0x0) | (((v6277 == 1) ? 0x1 : 0x0) & v6253))) | (((~(v6499) & ~(v6503)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6445)))
  t488 = zext<?>(v6679)
  t489 = extract<63:56>(v6747)
  t490 = extract<55:48>(v6747)
  t491 = extract<47:40>(v6747)
  t492 = extract<39:32>(v6747)
  t493 = extract<31:24>(v6747)
  t494 = extract<23:16>(v6747)
  t495 = extract<15:8>(v6747)
  t496 = extract<31:0>(v7175)
  t497 = extract<31:0>(v7746)
  t498 = extract<63:56>(v8007)
  t499 = extract<55:48>(v8007)
  t500 = extract<47:40>(v8007)
  t501 = extract<39:32>(v8007)
  t502 = extract<31:24>(v8007)
  t503 = extract<23:16>(v8007)
  t504 = extract<15:8>(v8007)
  t505 = extract<63:56>(v8023)
  t506 = extract<55:48>(v8023)
  t507 = extract<47:40>(v8023)
  t508 = extract<39:32>(v8023)
  t509 = extract<31:24>(v8023)
  t510 = extract<23:16>(v8023)
  t511 = extract<15:8>(v8023)
  t512 = extract<63:56>(v7981)
  t513 = extract<55:48>(v7981)
  t514 = extract<47:40>(v7981)
  t515 = extract<39:32>(v7981)
  t516 = extract<31:24>(v7981)
  t517 = extract<23:16>(v7981)
  t518 = extract<15:8>(v7981)
  t519 = extract<63:56>(v8037)
  t520 = extract<55:48>(v8037)
  t521 = extract<47:40>(v8037)
  t522 = extract<39:32>(v8037)
  t523 = extract<31:24>(v8037)
  t524 = extract<23:16>(v8037)
  t525 = extract<15:8>(v8037)
  t526 = extract<63:56>(v8015)
  t527 = extract<55:48>(v8015)
  t528 = extract<47:40>(v8015)
  t529 = extract<39:32>(v8015)
  t530 = extract<31:24>(v8015)
  t531 = extract<23:16>(v8015)
  t532 = extract<15:8>(v8015)
  t533 = extract<31:0>(v7995)
  t534 = (extract<31:0>(v8176) * 0x678a5e12)
  t535 = (v8183 ^ v8129)
  t536 = (v8188 - 0x1967ac6f)
  t537 = extract<63:56>(v8240)
  t538 = extract<55:48>(v8240)
  t539 = extract<47:40>(v8240)
  t540 = extract<39:32>(v8240)
  t541 = extract<31:24>(v8240)
  t542 = extract<23:16>(v8240)
  t543 = extract<15:8>(v8240)
  t544 = extract<7:0>(v8333)
  t545 = (0x2 * extract<7:0>(v8333))
  t546 = (0x3 * extract<7:0>(v8333))
  t547 = (0x4 * extract<7:0>(v8333))
  t548 = (0x5 * extract<7:0>(v8333))
  t549 = (0x6 * extract<7:0>(v8333))
  t550 = (0x7 * extract<7:0>(v8333))
  t551 = (0x8 * extract<7:0>(v8333))
  t552 = (0x9 * extract<7:0>(v8333))
  t553 = (0xa * extract<7:0>(v8333))
  t554 = (0xb * extract<7:0>(v8333))
  t555 = (0xc * extract<7:0>(v8333))
  t556 = (0xd * extract<7:0>(v8333))
  t557 = (0xe * extract<7:0>(v8333))
  t558 = (0xf * extract<7:0>(v8333))
  t559 = (0x10 * extract<7:0>(v8333))
  t560 = (0x11 * extract<7:0>(v8333))
  t561 = (0x12 * extract<7:0>(v8333))
  t562 = (0x13 * extract<7:0>(v8333))
  t563 = (0x14 * extract<7:0>(v8333))
  t564 = (0x15 * extract<7:0>(v8333))
  t565 = (0x16 * extract<7:0>(v8333))
  t566 = (0x17 * extract<7:0>(v8333))
  t567 = (0x18 * extract<7:0>(v8333))
  t568 = (0x19 * extract<7:0>(v8333))
  t569 = (0x1a * extract<7:0>(v8333))
  t570 = (0x1b * extract<7:0>(v8333))
  t571 = (0x1c * extract<7:0>(v8333))
  t572 = (0x1d * extract<7:0>(v8333))
  t573 = (0x1e * extract<7:0>(v8333))
  t574 = (0x1f * extract<7:0>(v8333))
  t575 = (0x20 * extract<7:0>(v8333))
  t576 = (0x21 * extract<7:0>(v8333))
  t577 = (0x22 * extract<7:0>(v8333))
  t578 = (0x23 * extract<7:0>(v8333))
  t579 = (0x24 * extract<7:0>(v8333))
  t580 = (0x25 * extract<7:0>(v8333))
  t581 = (0x26 * extract<7:0>(v8333))
  t582 = (0x27 * extract<7:0>(v8333))
  t583 = (0x28 * extract<7:0>(v8333))
  t584 = (0x29 * extract<7:0>(v8333))
  t585 = (0x2a * extract<7:0>(v8333))
  t586 = (0x2b * extract<7:0>(v8333))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18170db4b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815cd585: mov rbp, rsp
    rbp = v2770;

    // 0x1815cd593: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1815cd5a2: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1815cd5be: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1815cd5fe: mov r12, rdx
    r12 = v2881;

    // 0x1815cd63c: mov r15, rdx
    r15 = v2940;

    // 0x1815cd659: mov r8, rdx
    r8 = v2961;

    // 0x1815cd666: mov rdi, r11
    rdi = v2837;

    // 0x1815cd669: xor rdi, rsi
    rdi = v2971;

    // 0x1815cd670: mov rcx, rdi
    rcx = v2982;

    // 0x1815cd677: mov rdx, rdi
    rdx = v2982;

    // 0x1815cd684: mov r14, r8
    r14 = v3011;

    // 0x1815cd698: mov rsi, r11
    rsi = v2837;

    // 0x1815cd69b: xor rsi, rax
    rsi = v3032;

    // 0x1815cd6a2: mov rcx, rsi
    rcx = v3043;

    // 0x1815cd6a9: mov rdi, rsi
    rdi = v3043;

    // 0x1815cd6b6: mov rbx, rdi
    rbx = v3072;

    // 0x1815cd6c3: mov r8, r11
    r8 = v2837;

    // 0x1815cd6c6: xor r8, rdi
    r8 = v3081;

    // 0x1815cd6cd: mov rcx, r8
    rcx = v3092;

    // 0x1815cd6d4: mov rsi, r8
    rsi = v3092;

    // 0x1815cd6f6: mov rdi, r11
    rdi = v2837;

    // 0x1815cd6f9: xor rdi, rax
    rdi = v3143;

    // 0x1815cd700: mov rcx, rdi
    rcx = v3154;

    // 0x1815cd707: mov r8, rdi
    r8 = v3154;

    // 0x1815cd70e: shr r8, cl
    r8 = v3169;

    // 0x1815cd781: mov r8, r11
    r8 = v2837;

    // 0x1815cd784: xor r8, rdi
    r8 = v3319;

    // 0x1815cd78b: mov rcx, r8
    rcx = v3330;

    // 0x1815cd792: mov r9, r8
    r9 = v3330;

    // 0x1815cd7f0: mov r15, r10
    r15 = v2816;

    // 0x1815cd802: mov r8, r11
    r8 = v2837;

    // 0x1815cd805: xor r8, rdx
    r8 = v3466;

    // 0x1815cd80c: mov rcx, r8
    rcx = v3477;

    // 0x1815cd813: mov rdi, r8
    rdi = v3477;

    // 0x1815cd827: mov r10, r11
    r10 = v2837;

    // 0x1815cd82a: xor r10, r9
    r10 = v3506;

    // 0x1815cd831: mov rcx, r10
    rcx = v3517;

    // 0x1815cd838: mov rsi, r10
    rsi = v3517;

    // 0x1815cd85a: mov rdx, r12
    rdx = v3568;

    // 0x1815cd85d: sub rdx, rax
    rdx = v3570;

    // 0x1815cd875: imul rdx, rcx
    rdx = v3572;

    // 0x1815cd8a7: mov r8, r11
    r8 = v2837;

    // 0x1815cd8aa: xor r8, rdi
    r8 = v3656;

    // 0x1815cd8b1: mov rcx, r8
    rcx = v3667;

    // 0x1815cd8b8: mov r9, r8
    r9 = v3667;

    // 0x1815cd8ed: mov r14, r8
    r14 = v3751;

    // 0x1815cd901: mov r8, r11
    r8 = v2837;

    // 0x1815cd904: xor r8, rdi
    r8 = v3766;

    // 0x1815cd90b: mov rcx, r8
    rcx = v3777;

    // 0x1815cd912: mov r9, r8
    r9 = v3777;

    // 0x1815cd961: mov r10, r11
    r10 = v2837;

    // 0x1815cd96b: mov r8, r11
    r8 = v2837;

    // 0x1815cd96e: xor r8, rdi
    r8 = v3886;

    // 0x1815cd975: mov rcx, r8
    rcx = v3910;

    // 0x1815cd97c: mov r9, r8
    r9 = v3910;

    // 0x1815cd997: add rdx, rax
    rdx = v3609;

    // 0x1815cd99a: mov rax, r9
    rax = v3950;

    // 0x1815cd9c1: mov rsi, rcx
    rsi = v4023;

    // 0x1815cd9dc: add rsi, rdx
    rsi = v3968;

    // 0x1815cd9df: mov rbx, rsi
    rbx = v4059;

    // 0x1815cd9f4: mov rax, rdi
    rax = v4080;

    // 0x1815cd9f7: xor rax, rsi
    rax = v4082;

    // 0x1815cd9fe: mov rcx, rax
    rcx = v4093;

    // 0x1815cda05: mov rdx, rax
    rdx = v4093;

    // 0x1815cda1c: mov r10, rdi
    r10 = v4080;

    // 0x1815cda1f: xor r10, r9
    r10 = v4129;

    // 0x1815cda26: mov rcx, r10
    rcx = v4140;

    // 0x1815cda2d: mov rax, r10
    rax = v4140;

    // 0x1815cda7e: mov r9, rdi
    r9 = v4080;

    // 0x1815cda81: xor r9, rsi
    r9 = v4259;

    // 0x1815cda88: mov rcx, r9
    rcx = v4270;

    // 0x1815cda8f: mov r10, r9
    r10 = v4270;

    // 0x1815cdabe: mov r10, rdi
    r10 = v4080;

    // 0x1815cdac5: xor r10, r9
    r10 = v4329;

    // 0x1815cdacc: mov rcx, r10
    rcx = v4351;

    // 0x1815cdad3: mov r11, r10
    r11 = v4351;

    // 0x1815cdafa: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x1815cdafe: mov rdx, qword ptr [r8 + 8]
    rdx = v2059;

    // 0x1815cdb0c: mov r11, rdx
    r11 = v4419;

    // 0x1815cdb0f: xor r11, r10
    r11 = t1;

    // 0x1815cdb12: imul r11, r10
    r11 = t2;

    // 0x1815cdb16: mov rcx, r11
    rcx = v4432;

    // 0x1815cdb19: shr rcx, 0x3c
    rcx = t3;

    // 0x1815cdb1d: mov r9, r11
    r9 = v4432;

    // 0x1815cdb20: shr r9, 0x20
    r9 = t4;

    // 0x1815cdb24: shr r9, cl
    r9 = t5;

    // 0x1815cdb27: xor r9, r11
    r9 = t6;

    // 0x1815cdb2a: imul r9, r10
    r9 = t7;

    // 0x1815cdb38: mov r14, rdx
    r14 = v4419;

    // 0x1815cdb3b: xor r14, r11
    r14 = t8;

    // 0x1815cdb3e: imul r14, r11
    r14 = t9;

    // 0x1815cdb42: mov rcx, r14
    rcx = v4483;

    // 0x1815cdb45: shr rcx, 0x3c
    rcx = t10;

    // 0x1815cdb49: mov r10, r14
    r10 = v4483;

    // 0x1815cdb4c: shr r10, 0x20
    r10 = t11;

    // 0x1815cdb50: shr r10, cl
    r10 = t12;

    // 0x1815cdb53: xor r10, r14
    r10 = t13;

    // 0x1815cdb56: imul r10, r11
    r10 = t14;

    // 0x1815cdb5a: xor r10, r9
    r10 = t15;

    // 0x1815cdb67: mov r14, rdx
    r14 = v4419;

    // 0x1815cdb6e: xor r14, r11
    r14 = t16;

    // 0x1815cdb71: imul r14, r11
    r14 = t17;

    // 0x1815cdb75: mov rcx, r14
    rcx = v4552;

    // 0x1815cdb78: shr rcx, 0x3c
    rcx = t18;

    // 0x1815cdb7c: mov r15, r14
    r15 = v4552;

    // 0x1815cdb7f: shr r15, 0x20
    r15 = t19;

    // 0x1815cdb83: shr r15, cl
    r15 = t20;

    // 0x1815cdb90: xor rcx, r10
    rcx = t21;

    // 0x1815cdb93: xor r15, r14
    r15 = t22;

    // 0x1815cdb96: imul r15, r11
    r15 = t23;

    // 0x1815cdb9a: xor r15, r9
    r15 = t24;

    // 0x1815cdba7: xor r10, r15
    r10 = t25;

    // 0x1815cdbaa: or r10, rcx
    r10 = t26;

    // 0x1815cdbb7: xor rdx, r11
    rdx = t27;

    // 0x1815cdbba: imul rdx, r11
    rdx = t28;

    // 0x1815cdbbe: mov rcx, rdx
    rcx = v4633;

    // 0x1815cdbc1: shr rcx, 0x3c
    rcx = t29;

    // 0x1815cdbc5: mov r15, rdx
    r15 = v4633;

    // 0x1815cdbc8: shr r15, 0x20
    r15 = t30;

    // 0x1815cdbcc: shr r15, cl
    r15 = t31;

    // 0x1815cdbcf: xor r15, rdx
    r15 = t32;

    // 0x1815cdbd2: imul r15, r11
    r15 = t33;

    // 0x1815cdbd6: xor r15, r9
    r15 = t34;

    // 0x1815cdbe3: xor rcx, r15
    rcx = t35;

    // 0x1815cdbe6: or rcx, r10
    rcx = t36;

    // 0x1815cdbe9: setne cl
    rcx = t37;

    // 0x1815cdbef: and bl, cl
    rbx = t38;

    // 0x1815cdbf1: and bl, r12b
    rbx = t39;

    // 0x1815cdbf4: movzx ecx, bl
    rcx = t40;

    // 0x1815cdbf7: mov r15, rsi
    r15 = v4415;

    // 0x1815cdbfa: and r15d, ecx
    r15 = t41;

    // 0x1815cdc0e: xor rdi, rdx
    rdi = v4744;

    // 0x1815cdc15: mov rcx, rdi
    rcx = v4753;

    // 0x1815cdc1c: mov r9, rdi
    r9 = v4753;

    // 0x1815cdc30: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4059;

    // 0x1815cdc37: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4225;

    // 0x1815cdc3b: sub r9, rbx
    r9 = v4802;

    // 0x1815cdc4b: mov r11, qword ptr [r8 + 0x38]
    r11 = v2050;

    // 0x1815cdc4f: mov rdi, r8
    rdi = v4417;

    // 0x1815cdc5c: mov rax, r11
    rax = v4830;

    // 0x1815cdc5f: xor rax, r8
    rax = t42;

    // 0x1815cdc62: imul rax, r8
    rax = t43;

    // 0x1815cdc66: mov rcx, rax
    rcx = v4845;

    // 0x1815cdc69: shr rcx, 0x3c
    rcx = t44;

    // 0x1815cdc6d: mov r9, rax
    r9 = v4845;

    // 0x1815cdc70: shr r9, 0x20
    r9 = t45;

    // 0x1815cdc74: shr r9, cl
    r9 = t46;

    // 0x1815cdc77: xor r9, rax
    r9 = t47;

    // 0x1815cdc84: mov r14, r11
    r14 = v4830;

    // 0x1815cdc87: xor r14, r10
    r14 = t48;

    // 0x1815cdc8a: imul r14, r10
    r14 = t49;

    // 0x1815cdc8e: mov rcx, r14
    rcx = v4892;

    // 0x1815cdc91: shr rcx, 0x3c
    rcx = t50;

    // 0x1815cdc95: mov rax, r14
    rax = v4892;

    // 0x1815cdc98: shr rax, 0x20
    rax = t51;

    // 0x1815cdc9c: shr rax, cl
    rax = t52;

    // 0x1815cdc9f: imul r9, r8
    r9 = t53;

    // 0x1815cdca3: xor rax, r14
    rax = t54;

    // 0x1815cdca6: imul rax, r10
    rax = t55;

    // 0x1815cdcaa: imul rsi, r15
    rsi = t56;

    // 0x1815cdcae: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3460;

    // 0x1815cdcb2: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2835;

    // 0x1815cdcbc: lea r13, [rbx + rsi]
    r13 = v4936;

    // 0x1815cdcc0: add r13, rdx
    r13 = t57;

    // 0x1815cdccd: sub r15, r13
    r15 = t58;

    // 0x1815cdcdb: xor r9, rax
    r9 = t59;

    // 0x1815cdceb: sete bl
    rbx = t60;

    // 0x1815cdcfb: mov r10, r11
    r10 = v4830;

    // 0x1815cdcfe: xor r10, r9
    r10 = t61;

    // 0x1815cdd01: imul r10, r9
    r10 = t62;

    // 0x1815cdd05: mov rcx, r10
    rcx = v5022;

    // 0x1815cdd08: shr rcx, 0x3c
    rcx = t63;

    // 0x1815cdd0c: mov r14, r10
    r14 = v5022;

    // 0x1815cdd0f: shr r14, 0x20
    r14 = t64;

    // 0x1815cdd13: shr r14, cl
    r14 = t65;

    // 0x1815cdd16: xor r14, r10
    r14 = t66;

    // 0x1815cdd19: imul r14, r9
    r14 = t67;

    // 0x1815cdd1d: xor r14, rax
    r14 = t68;

    // 0x1815cdd2f: sete dl
    rdx = t69;

    // 0x1815cdd43: mov r10, r11
    r10 = v4830;

    // 0x1815cdd46: xor r10, r9
    r10 = t70;

    // 0x1815cdd49: imul r10, r9
    r10 = t71;

    // 0x1815cdd4d: mov rcx, r10
    rcx = v5110;

    // 0x1815cdd50: shr rcx, 0x3c
    rcx = t72;

    // 0x1815cdd54: mov r14, r10
    r14 = v5110;

    // 0x1815cdd57: shr r14, 0x20
    r14 = t73;

    // 0x1815cdd5b: shr r14, cl
    r14 = t74;

    // 0x1815cdd5e: xor r14, r10
    r14 = t75;

    // 0x1815cdd61: imul r14, r9
    r14 = t76;

    // 0x1815cdd65: and bl, dl
    rbx = t77;

    // 0x1815cdd6a: mov r9d, ebx
    r9 = t78;

    // 0x1815cdd6d: and r9b, r12b
    r9 = t79;

    // 0x1815cdd70: xor r14, rax
    r14 = t80;

    // 0x1815cdd83: sete r8b
    r8 = t81;

    // 0x1815cdd98: xor r11, r10
    r11 = t82;

    // 0x1815cdd9b: imul r11, r10
    r11 = t83;

    // 0x1815cdd9f: mov rcx, r11
    rcx = v5213;

    // 0x1815cdda2: shr rcx, 0x3c
    rcx = t84;

    // 0x1815cdda6: mov rdx, r11
    rdx = v5213;

    // 0x1815cdda9: shr rdx, 0x20
    rdx = t85;

    // 0x1815cddad: shr rdx, cl
    rdx = t86;

    // 0x1815cddb0: mov rbx, rdi
    rbx = v4832;

    // 0x1815cddb3: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x1815cddba: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2234;

    // 0x1815cddc5: mov rcx, qword ptr [rbx + 0x78]
    rcx = v2048;

    // 0x1815cddcd: mov rcx, qword ptr [rbx + 0x80]
    rcx = v2049;

    // 0x1815cddd8: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2058;

    // 0x1815cdded: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2902;

    // 0x1815cddf1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3230;

    // 0x1815cddf9: xor rdx, r11
    rdx = t87;

    // 0x1815cddfc: imul rdx, r10
    rdx = t88;

    // 0x1815cde00: xor rdx, rax
    rdx = t89;

    // 0x1815cde0a: mov rax, rdx
    rax = v5337;

    // 0x1815cde0d: sub rax, qword ptr [rbp - 0x18]
    rax = t90;

    // 0x1815cde11: sub rax, qword ptr [rbp - 0x20]
    rax = v5357;

    // 0x1815cde15: sub rax, rsi
    rax = t91;

    // 0x1815cde18: sub rax, r15
    rax = v5373;

    // 0x1815cde25: add rcx, rax
    rcx = t92;

    // 0x1815cde28: add r13, rdi
    r13 = t93;

    // 0x1815cde2b: add r13, r15
    r13 = v5399;

    // 0x1815cde43: add r13, rdx
    r13 = t94;

    // 0x1815cde46: add r13, rcx
    r13 = v5430;

    // 0x1815cde4d: or rax, qword ptr [rbp - 0x50]
    rax = v4971;

    // 0x1815cde51: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3245;

    // 0x1815cde55: mov rcx, qword ptr [rcx + r14]
    rcx = v5311;

    // 0x1815cde59: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4419;

    // 0x1815cde5d: sub rcx, rdx
    rcx = t95;

    // 0x1815cde64: mov r11, rax
    r11 = v5457;

    // 0x1815cde6b: add rcx, rdx
    rcx = v5468;

    // 0x1815cde7c: mov r13, qword ptr [rbp - 0x40]
    r13 = v3460;

    // 0x1815cdeaa: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3591;

    // 0x1815cdeb8: or rcx, qword ptr [rbp - 0x68]
    rcx = v5556;

    // 0x1815cdebc: mov r10, rcx
    r10 = v5563;

    // 0x1815cdecd: mov r8, qword ptr [rbp - 0x58]
    r8 = v4080;

    // 0x1815cded1: mov rdx, r8
    rdx = v5585;

    // 0x1815cded4: xor rdx, rsi
    rdx = v5583;

    // 0x1815cdedb: mov rcx, rdx
    rcx = v5596;

    // 0x1815cdee2: mov rdi, rdx
    rdi = v5596;

    // 0x1815cdee9: shr rdi, cl
    rdi = v5611;

    // 0x1815cdef9: mov rdx, r8
    rdx = v5585;

    // 0x1815cdefc: xor rdx, r9
    rdx = v5632;

    // 0x1815cdf03: mov rcx, rdx
    rcx = v5643;

    // 0x1815cdf06: mov r8, rdx
    r8 = v5643;

    // 0x1815cdf22: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5296;

    // 0x1815cdf29: xor rbx, r8
    rbx = t96;

    // 0x1815cdf2c: and rax, rbx
    rax = t97;

    // 0x1815cdf2f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5270;

    // 0x1815cdf33: sub rsi, rax
    rsi = t98;

    // 0x1815cdf36: or r10, qword ptr [rbp - 0xd0]
    r10 = v5570;

    // 0x1815cdf3d: mov rcx, r10
    rcx = v5720;

    // 0x1815cdf40: mov r9, r10
    r9 = v5720;

    // 0x1815cdf43: imul rcx, rsi
    rcx = v5712;

    // 0x1815cdf47: mov r10, rsi
    r10 = v5712;

    // 0x1815cdf57: sub rsi, rax
    rsi = t99;

    // 0x1815cdf5a: sub rsi, rcx
    rsi = t100;

    // 0x1815cdf67: add rdi, rsi
    rdi = t101;

    // 0x1815cdf6a: add rax, rcx
    rax = t102;

    // 0x1815cdf6d: mov rsi, r10
    rsi = v5735;

    // 0x1815cdf70: sub rsi, rcx
    rsi = t103;

    // 0x1815cdf73: imul rdi, qword ptr [rbp - 0x88]
    rdi = t104;

    // 0x1815cdf7b: add rax, rdi
    rax = t105;

    // 0x1815cdf7e: sub rsi, rdi
    rsi = t106;

    // 0x1815cdf85: add rsi, rax
    rsi = v5794;

    // 0x1815cdfaf: shr rbx, cl
    rbx = t107;

    // 0x1815cdfb5: mov rax, r8
    rax = v5694;

    // 0x1815cdfb8: and ecx, eax
    rcx = t108;

    // 0x1815cdfba: add ecx, ecx
    rcx = t109;

    // 0x1815cdfbc: lea edi, [r12 + r8]
    rdi = t110;

    // 0x1815cdfc0: mov rdx, r8
    rdx = v5694;

    // 0x1815cdfc3: mov eax, edi
    rax = t110;

    // 0x1815cdfc5: sub edi, ecx
    rdi = t111;

    // 0x1815cdfc7: shr r8, 0x14
    r8 = t112;

    // 0x1815cdfcb: mov rcx, r12
    rcx = v5844;

    // 0x1815cdfd2: and r8d, ecx
    r8 = t113;

    // 0x1815cdfd5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5283;

    // 0x1815cdfd9: sub rcx, rbx
    rcx = t114;

    // 0x1815cdfe0: imul r9, rcx
    r9 = v5939;

    // 0x1815cdfe8: add rbx, r9
    rbx = t115;

    // 0x1815cdff5: mov rcx, rdx
    rcx = v5900;

    // 0x1815cdff8: mov ebx, ecx
    rbx = t116;

    // 0x1815cdffa: and ebx, r10d
    rbx = t117;

    // 0x1815cdffd: and eax, r10d
    rax = t118;

    // 0x1815ce000: and edi, r10d
    rdi = t119;

    // 0x1815ce003: mov r13, rdx
    r13 = v5900;

    // 0x1815ce006: shr rdx, 0x15
    rdx = t120;

    // 0x1815ce00a: mov rcx, r12
    rcx = v5844;

    // 0x1815ce011: lea r9d, [rcx + rdx]
    r9 = t121;

    // 0x1815ce015: and edx, r10d
    rdx = t122;

    // 0x1815ce020: seta r14b
    r14 = t123;

    // 0x1815ce028: seta sil
    rsi = t124;

    // 0x1815ce02f: add r9d, r14d
    r9 = t125;

    // 0x1815ce032: mov ebx, r9d
    rbx = t125;

    // 0x1815ce035: sub r9d, r8d
    r9 = t126;

    // 0x1815ce038: sub r9d, esi
    r9 = t127;

    // 0x1815ce03b: mov r15d, r9d
    r15 = t127;

    // 0x1815ce03e: shl r9, 0x15
    r9 = t128;

    // 0x1815ce042: or rdi, r9
    rdi = t129;

    // 0x1815ce045: mov r9, r13
    r9 = v6023;

    // 0x1815ce048: mov rsi, r13
    rsi = v6023;

    // 0x1815ce04b: shr rsi, 0x29
    rsi = t130;

    // 0x1815ce04f: mov rax, r12
    rax = v5844;

    // 0x1815ce056: and esi, eax
    rsi = t131;

    // 0x1815ce05c: and ebx, r10d
    rbx = t132;

    // 0x1815ce05f: and r15d, r10d
    r15 = t133;

    // 0x1815ce062: shr r9, 0x2a
    r9 = t134;

    // 0x1815ce066: mov rax, r12
    rax = v5844;

    // 0x1815ce071: add eax, r9d
    rax = t135;

    // 0x1815ce074: and r9d, r10d
    r9 = t136;

    // 0x1815ce07c: seta r11b
    r11 = t137;

    // 0x1815ce087: add ecx, r14d
    rcx = t138;

    // 0x1815ce092: sete sil
    rsi = t139;

    // 0x1815ce096: mov edx, esi
    rdx = t140;

    // 0x1815ce098: and edx, r14d
    rdx = t141;

    // 0x1815ce09b: or edx, r11d
    rdx = t142;

    // 0x1815ce0a4: seta r13b
    r13 = t143;

    // 0x1815ce0a8: mov ecx, dword ptr [rbp - 0x30]
    rcx = t144;

    // 0x1815ce0ab: add r8d, ecx
    r8 = t145;

    // 0x1815ce0ae: neg r8d
    r8 = t146;

    // 0x1815ce0ba: sete bl
    rbx = t147;

    // 0x1815ce0c7: and r8, rdi
    r8 = t148;

    // 0x1815ce0ca: mov edi, ebx
    rdi = t149;

    // 0x1815ce0cc: and edi, ecx
    rdi = t150;

    // 0x1815ce0ce: or edi, r13d
    rdi = t151;

    // 0x1815ce0d1: add eax, edx
    rax = t152;

    // 0x1815ce0d3: mov r15d, eax
    r15 = t152;

    // 0x1815ce0d6: and r15d, r10d
    r15 = t153;

    // 0x1815ce0d9: sub eax, dword ptr [rbp - 0x38]
    rax = t154;

    // 0x1815ce0dc: sub eax, edi
    rax = t155;

    // 0x1815ce0de: and r10d, eax
    r10 = t156;

    // 0x1815ce0e1: shl rax, 0x2a
    rax = t157;

    // 0x1815ce0e5: or r8, rax
    r8 = t158;

    // 0x1815ce0e8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5296;

    // 0x1815ce0ef: mov rax, rcx
    rax = v6441;

    // 0x1815ce0f2: shr rax, 0x3f
    rax = t159;

    // 0x1815ce0f6: mov r14, r12
    r14 = v5844;

    // 0x1815ce0fd: xor eax, r14d
    rax = t160;

    // 0x1815ce100: shr rcx, 0x3e
    rcx = t161;

    // 0x1815ce10b: xor ecx, eax
    rcx = t160;

    // 0x1815ce110: seta r9b
    r9 = t162;

    // 0x1815ce114: and sil, byte ptr [rbp - 0x94]
    rsi = t163;

    // 0x1815ce11b: or r11b, sil
    r11 = t164;

    // 0x1815ce11e: add edx, dword ptr [rbp - 0x50]
    rdx = t165;

    // 0x1815ce127: sete al
    rax = t166;

    // 0x1815ce12a: and al, r11b
    rax = t167;

    // 0x1815ce12d: or al, r9b
    rax = t168;

    // 0x1815ce130: xor al, cl
    rax = t169;

    // 0x1815ce135: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3260;

    // 0x1815ce143: mov rcx, qword ptr [rcx + rdx]
    rcx = v5311;

    // 0x1815ce147: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5438;

    // 0x1815ce14b: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x1815ce152: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5495;

    // 0x1815ce15a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5814;

    // 0x1815ce162: seta dl
    rdx = t170;

    // 0x1815ce165: and bl, byte ptr [rbp - 0x30]
    rbx = t171;

    // 0x1815ce168: or r13b, bl
    r13 = t172;

    // 0x1815ce16b: add edi, dword ptr [rbp - 0x38]
    rdi = t173;

    // 0x1815ce16e: neg edi
    rdi = t174;

    // 0x1815ce176: sete bl
    rbx = t175;

    // 0x1815ce179: and bl, r13b
    rbx = t176;

    // 0x1815ce17c: or bl, dl
    rbx = t177;

    // 0x1815ce17e: xor bl, al
    rbx = t178;

    // 0x1815ce180: movzx eax, bl
    rax = t179;

    // 0x1815ce183: shl rax, 0x3f
    rax = t180;

    // 0x1815ce187: btr r8, 0x3f
    r8 = t181;

    // 0x1815ce18c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5973;

    // 0x1815ce190: sub r8, rdx
    r8 = t182;

    // 0x1815ce193: add r8, rax
    r8 = t183;

    // 0x1815ce196: mov rax, qword ptr [rbp - 0x28]
    rax = v5939;

    // 0x1815ce19e: imul r8, qword ptr [rbp - 0x88]
    r8 = t184;

    // 0x1815ce1a6: add rdx, r8
    rdx = t185;

    // 0x1815ce1a9: sub rax, r8
    rax = t186;

    // 0x1815ce1ac: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5457;

    // 0x1815ce1b4: add rax, rdx
    rax = v6725;

    // 0x1815ce1be: mov rax, qword ptr [rbp - 0x110]
    rax = v2803;

    // 0x1815ce1d7: add rdx, rax
    rdx = v6766;

    // 0x1815ce1eb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2837;

    // 0x1815ce1fa: add rax, rdx
    rax = v6799;

    // 0x1815ce20e: mov r10, qword ptr [rbp - 0x78]
    r10 = v5244;

    // 0x1815ce21c: mov r8, qword ptr [rbp - 0x40]
    r8 = v3460;

    // 0x1815ce249: mov r14, r8
    r14 = v6848;

    // 0x1815ce270: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5257;

    // 0x1815ce288: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3751;

    // 0x1815ce29e: mov rax, r9
    rax = v6946;

    // 0x1815ce2a4: imul rbx, rax
    rbx = v7005;

    // 0x1815ce2b5: mov r15, r14
    r15 = v6894;

    // 0x1815ce2c8: mov r14, r8
    r14 = v6936;

    // 0x1815ce2ce: mov rax, qword ptr [rbp - 0xc0]
    rax = v2835;

    // 0x1815ce2dc: mov r11d, dword ptr [rbp - 0x98]
    r11 = t187;

    // 0x1815ce2e3: and r11b, al
    r11 = t188;

    // 0x1815ce2e6: mov rdi, rax
    rdi = v7056;

    // 0x1815ce2ef: mov r8, qword ptr [rbp - 0x80]
    r8 = v4057;

    // 0x1815ce300: and r11b, byte ptr [rbp - 2]
    r11 = t188;

    // 0x1815ce308: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5086;

    // 0x1815ce312: mov rdi, r10
    rdi = v6830;

    // 0x1815ce329: add r10, qword ptr [rbp - 0xe8]
    r10 = t189;

    // 0x1815ce350: mov r15d, r10d
    r15 = t190;

    // 0x1815ce353: shr r10, 8
    r10 = t191;

    // 0x1815ce357: sub r10, r11
    r10 = t192;

    // 0x1815ce361: mov rax, rsi
    rax = v7048;

    // 0x1815ce367: imul rax, r8
    rax = v7245;

    // 0x1815ce37f: add rcx, rbx
    rcx = v7274;

    // 0x1815ce38c: mov rax, qword ptr [rbp - 0x40]
    rax = v3460;

    // 0x1815ce39c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4212;

    // 0x1815ce3b8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x1815ce3c2: mov rax, rcx
    rax = v7294;

    // 0x1815ce424: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3430;

    // 0x1815ce42b: mov rcx, rbx
    rcx = v7517;

    // 0x1815ce42e: or rcx, qword ptr [rbp - 0x80]
    rcx = v7092;

    // 0x1815ce432: mov r13, qword ptr [rbp - 0x130]
    r13 = v3637;

    // 0x1815ce439: mov r8, r13
    r8 = v7528;

    // 0x1815ce43c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3862;

    // 0x1815ce446: mov r9, rdi
    r9 = v7532;

    // 0x1815ce44c: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3738;

    // 0x1815ce456: or r8, r9
    r8 = v7552;

    // 0x1815ce459: mov rcx, r14
    rcx = v7187;

    // 0x1815ce45f: imul r8, rcx
    r8 = v7568;

    // 0x1815ce474: add rdx, r8
    rdx = v7607;

    // 0x1815ce477: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x1815ce483: mov rax, rdx
    rax = v7615;

    // 0x1815ce4a7: mov rax, rbx
    rax = v7517;

    // 0x1815ce4d6: sub r15b, cl
    r15 = t193;

    // 0x1815ce4d9: sub r15b, al
    r15 = t193;

    // 0x1815ce4dc: mov eax, r15d
    rax = t194;

    // 0x1815ce4df: mul byte ptr [rbp - 1]
    rax = t195;

    // 0x1815ce4e4: add al, cl
    rax = t196;

    // 0x1815ce4ee: add r10, r11
    r10 = v7207;

    // 0x1815ce4f1: mov rax, r10
    rax = v7781;

    // 0x1815ce526: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3391;

    // 0x1815ce549: add rcx, rax
    rcx = v7843;

    // 0x1815ce54c: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7845;

    // 0x1815ce561: imul rdx, qword ptr [rbp - 0x88]
    rdx = t197;

    // 0x1815ce569: sub rax, rdx
    rax = t198;

    // 0x1815ce576: add rsi, rax
    rsi = t199;

    // 0x1815ce57e: mov rax, rdi
    rax = v7833;

    // 0x1815ce581: add rax, qword ptr [rbp - 0xb8]
    rax = v5257;

    // 0x1815ce58b: add rax, rdx
    rax = t200;

    // 0x1815ce58e: add rax, rsi
    rax = v7919;

    // 0x1815ce591: mov rcx, rax
    rcx = v7927;

    // 0x1815ce59e: add rax, rcx
    rax = t201;

    // 0x1815ce5a1: add rax, qword ptr [rbp - 0x20]
    rax = t202;

    // 0x1815ce5ac: pop rbp
    rbp = v2057;

    // 0x18039f166: mov rsp, r12
    rsp = v7623;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6589;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6602;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6747;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6809;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801a1e36: mov rsi, rdx
    rsi = v7997;

    // 0x1801a1e39: mov eax, ecx
    rax = t203;

    // 0x1801a1e45: mov r8, rsi
    r8 = v8127;

    // 0x1801a1e48: imul r8, rdx
    r8 = t204;

    // 0x1801a1e4c: mov r14, r8
    r14 = v8136;

    // 0x1801a1e4f: shr r14, 0x20
    r14 = t205;

    // 0x1801a1e53: mov rcx, r8
    rcx = v8136;

    // 0x1801a1e56: shr rcx, 0x3c
    rcx = t206;

    // 0x1801a1e5a: shr r14, cl
    r14 = t207;

    // 0x1801a1e5d: xor r14, r8
    r14 = t208;

    // 0x1801a1e60: imul r14, rdx
    r14 = t209;

    // 0x1801a1e64: xor r14, rsi
    r14 = t210;

    // 0x1801a1e67: imul ecx, r14d, 0x678a5e12
    rcx = t211;

    // 0x1801a1e6e: xor ecx, eax
    rcx = t212;

    // 0x1801a1e70: mov eax, eax
    rax = t203;

    // 0x1801a1e7c: imul rdx, r14
    rdx = t213;

    // 0x1801a1e8a: xor r8, rdx
    r8 = t214;

    // 0x1801a1e8d: imul r8, rax
    r8 = t215;

    // 0x1801a1e9b: imul rax, r14
    rax = t216;

    // 0x1801a1ea9: xor rdx, rax
    rdx = t217;

    // 0x1801a1eb2: cmovne rdx, r8
    rdx = t218;

    // 0x1801a1eb6: lea rdi, [rsp + 0x28]
    rdi = 0x7fff001fefc8;

    // 0x1801a1ec8: imul rax, r14
    rax = t219;

    // 0x1801a1ed3: neg rax
    rax = t220;

    // 0x1801a1ed6: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a1ee4: imul rax, r14
    rax = t221;

    // 0x1801a1eef: neg rax
    rax = t222;

    // 0x1801a1ef2: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801a1f00: imul rax, r14
    rax = t223;

    // 0x1801a1f0b: neg rax
    rax = t224;

    // 0x1801a1f0e: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801a1f1c: imul rax, r14
    rax = t225;

    // 0x1801a1f2a: xor r8, rsi
    r8 = t226;

    // 0x1801a1f2d: xor r8, rax
    r8 = t227;

    // 0x1801a1f3a: imul rax, r14
    rax = t228;

    // 0x1801a1f45: sub r9, rax
    r9 = t229;

    // 0x1801a1f48: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t237;
    *(uint8_t*)0x7fff001fee7e = t238;
    *(uint8_t*)0x7fff001fee7d = t239;
    *(uint8_t*)0x7fff001fee7c = t240;
    *(uint8_t*)0x7fff001fee7b = t241;
    *(uint8_t*)0x7fff001fee7a = t242;
    *(uint8_t*)0x7fff001fee79 = t243;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t251;
    *(uint8_t*)0x7fff001feebe = t252;
    *(uint8_t*)0x7fff001feebd = t253;
    *(uint8_t*)0x7fff001feebc = t254;
    *(uint8_t*)0x7fff001feebb = t255;
    *(uint8_t*)0x7fff001feeba = t256;
    *(uint8_t*)0x7fff001feeb9 = t257;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t258;
    *(uint8_t*)0x7fff001feec6 = t259;
    *(uint8_t*)0x7fff001feec5 = t260;
    *(uint8_t*)0x7fff001feec4 = t261;
    *(uint8_t*)0x7fff001feec3 = t262;
    *(uint8_t*)0x7fff001feec2 = t263;
    *(uint8_t*)0x7fff001feec1 = t264;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t265;
    *(uint8_t*)0x7fff001feee6 = t266;
    *(uint8_t*)0x7fff001feee5 = t267;
    *(uint8_t*)0x7fff001feee4 = t268;
    *(uint8_t*)0x7fff001feee3 = t269;
    *(uint8_t*)0x7fff001feee2 = t270;
    *(uint8_t*)0x7fff001feee1 = t271;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t272;
    *(uint8_t*)0x7fff001feefe = t273;
    *(uint8_t*)0x7fff001feefd = t274;
    *(uint8_t*)0x7fff001feefc = t275;
    *(uint8_t*)0x7fff001feefb = t276;
    *(uint8_t*)0x7fff001feefa = t277;
    *(uint8_t*)0x7fff001feef9 = t278;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t279;
    *(uint8_t*)0x7fff001fef0e = t280;
    *(uint8_t*)0x7fff001fef0d = t281;
    *(uint8_t*)0x7fff001fef0c = t282;
    *(uint8_t*)0x7fff001fef0b = t283;
    *(uint8_t*)0x7fff001fef0a = t284;
    *(uint8_t*)0x7fff001fef09 = t285;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t286;
    *(uint8_t*)0x7fff001fef36 = t287;
    *(uint8_t*)0x7fff001fef35 = t288;
    *(uint8_t*)0x7fff001fef34 = t289;
    *(uint8_t*)0x7fff001fef33 = t290;
    *(uint8_t*)0x7fff001fef32 = t291;
    *(uint8_t*)0x7fff001fef31 = t292;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t300;
    *(uint8_t*)0x7fff001fef7e = t301;
    *(uint8_t*)0x7fff001fef7d = t302;
    *(uint8_t*)0x7fff001fef7c = t303;
    *(uint8_t*)0x7fff001fef7b = t304;
    *(uint8_t*)0x7fff001fef7a = t305;
    *(uint8_t*)0x7fff001fef79 = t306;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t307;
    *(uint8_t*)0x7fff001fefbe = t308;
    *(uint8_t*)0x7fff001fefbd = t309;
    *(uint8_t*)0x7fff001fefbc = t310;
    *(uint8_t*)0x7fff001fefbb = t311;
    *(uint8_t*)0x7fff001fefba = t312;
    *(uint8_t*)0x7fff001fefb9 = t313;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b6374: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18170db5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18170db6d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815cd584: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815cd58f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1815cd59b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2803;

    // 0x1815cd5b7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfe949c592c2c7c46;

    // 0x1815cd61b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2902;

    // 0x1815cd735: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2835;

    // 0x1815cd740: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3230;

    // 0x1815cd748: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3245;

    // 0x1815cd750: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3260;

    // 0x1815cd75a: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x7b;
    *(uint8_t*)0x7fff001fed2e = 0xc5;
    *(uint8_t*)0x7fff001fed2d = 0xd5;
    *(uint8_t*)0x7fff001fed2c = 0x32;
    *(uint8_t*)0x7fff001fed2b = 0x41;
    *(uint8_t*)0x7fff001fed2a = 0x2f;
    *(uint8_t*)0x7fff001fed29 = 0x64;
    *(uint64_t*)0x7fff001fed28 = v3275;

    // 0x1815cd7b0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc57fcec2e149b3f7;

    // 0x1815cd7bd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3391;

    // 0x1815cd7d4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43fc984db040b263;

    // 0x1815cd7da: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3430;

    // 0x1815cd7ed: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43fc984db040b264;

    // 0x1815cd866: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1815cd86e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3591;

    // 0x1815cd889: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa4df9db46f43aa66;

    // 0x1815cd890: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3637;

    // 0x1815cd89a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1815cd8db: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x926a6c3656270f76;

    // 0x1815cd8e2: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3738;

    // 0x1815cd8f0: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3751;

    // 0x1815cd93b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x464fe75bfb470c1d;

    // 0x1815cd942: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3862;

    // 0x1815cd950: mov dword ptr [rbp - 0x9c], r8d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1815cd964: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2837;

    // 0x1815cd990: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x68;
    *(uint8_t*)0x7fff001fed1e = 0x5;
    *(uint8_t*)0x7fff001fed1d = 0x8c;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0xd5;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0x5b;
    *(uint64_t*)0x7fff001fed18 = v3950;

    // 0x1815cd9b0: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1815cd9b9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4005;

    // 0x1815cd9d1: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xf5;
    *(uint8_t*)0x7fff001fedf6 = 0xdf;
    *(uint8_t*)0x7fff001fedf5 = 0xae;
    *(uint8_t*)0x7fff001fedf4 = 0xc5;
    *(uint8_t*)0x7fff001fedf3 = 0x9d;
    *(uint8_t*)0x7fff001fedf2 = 0xf9;
    *(uint8_t*)0x7fff001fedf1 = 0xd6;
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x1815cd9d5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2102051ad581eb0e;

    // 0x1815cd9e2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4059;

    // 0x1815cda48: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4057;

    // 0x1815cda52: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4212;

    // 0x1815cda5d: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4225;

    // 0x1815cda6e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815cdaad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815cdac1: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4080;

    // 0x1815cdaf3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815cdb6a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t314;
    *(uint8_t*)0x7fff001fedd6 = t315;
    *(uint8_t*)0x7fff001fedd5 = t316;
    *(uint8_t*)0x7fff001fedd4 = t317;
    *(uint8_t*)0x7fff001fedd3 = t318;
    *(uint8_t*)0x7fff001fedd2 = t319;
    *(uint8_t*)0x7fff001fedd1 = t320;
    *(uint64_t*)0x7fff001fedd0 = v4419;

    // 0x1815cdbf4: movzx ecx, bl
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x1815cdbfa: and r15d, ecx
    *(bytes<0>*)<sym> = t323;

    // 0x1815cdbfd: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v4726;

    // 0x1815cdcd3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4971;

    // 0x1815cdce8: cmp r9, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x1815cdcee: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t332;
    *(uint8_t*)0x7fff001fee2e = t332;

    // 0x1815cdd2c: cmp r14, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x1815cdd32: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5086;

    // 0x1815cdd67: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t334;
    *(uint8_t*)0x7fff001fee2f = t334;

    // 0x1815cdd6a: mov r9d, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x1815cdd80: cmp r14, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x1815cdd87: mov dword ptr [rbp - 0x98], r8d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t337;
    *(uint32_t*)0x7fff001fed98 = t338;

    // 0x1815cddb6: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5244;

    // 0x1815cddbe: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v5257;

    // 0x1815cddc9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v5270;

    // 0x1815cddd4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t346;
    *(uint8_t*)0x7fff001fee0e = t347;
    *(uint8_t*)0x7fff001fee0d = t348;
    *(uint8_t*)0x7fff001fee0c = t349;
    *(uint8_t*)0x7fff001fee0b = t350;
    *(uint8_t*)0x7fff001fee0a = t351;
    *(uint8_t*)0x7fff001fee09 = t352;
    *(uint64_t*)0x7fff001fee08 = v5283;

    // 0x1815cdddf: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x1815cddf5: mov qword ptr [rbx + r14], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfb;
    *(uint8_t*)0x7fff001fed5e = 0x14;
    *(uint8_t*)0x7fff001fed5d = 0xf9;
    *(uint8_t*)0x7fff001fed5c = 0xd4;
    *(uint8_t*)0x7fff001fed5b = 0x74;
    *(uint8_t*)0x7fff001fed5a = 0x40;
    *(uint8_t*)0x7fff001fed59 = 0xcf;
    *(uint64_t*)0x7fff001fed58 = v5311;

    // 0x1815cde03: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t360;
    *(uint8_t*)0x7fff001fed4e = t361;
    *(uint8_t*)0x7fff001fed4d = t362;
    *(uint8_t*)0x7fff001fed4c = t363;
    *(uint8_t*)0x7fff001fed4b = t364;
    *(uint8_t*)0x7fff001fed4a = t365;
    *(uint8_t*)0x7fff001fed49 = t366;
    *(uint64_t*)0x7fff001fed48 = v5337;

    // 0x1815cde49: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t367;
    *(uint8_t*)0x7fff001fee16 = t368;
    *(uint8_t*)0x7fff001fee15 = t369;
    *(uint8_t*)0x7fff001fee14 = t370;
    *(uint8_t*)0x7fff001fee13 = t371;
    *(uint8_t*)0x7fff001fee12 = t372;
    *(uint8_t*)0x7fff001fee11 = t373;
    *(uint64_t*)0x7fff001fee10 = v5438;

    // 0x1815cde67: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5457;

    // 0x1815cde6e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t374;
    *(uint8_t*)0x7fff001fedd6 = t375;
    *(uint8_t*)0x7fff001fedd5 = t376;
    *(uint8_t*)0x7fff001fedd4 = t377;
    *(uint8_t*)0x7fff001fedd3 = t378;
    *(uint8_t*)0x7fff001fedd2 = t379;
    *(uint8_t*)0x7fff001fedd1 = t380;
    *(uint64_t*)0x7fff001fedd0 = v5495;

    // 0x1815cdebf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5563;

    // 0x1815cdf88: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
    *(uint64_t*)0x7fff001fee20 = v5814;

    // 0x1815cdfb8: and ecx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x1815cdfba: add ecx, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1815cdfbc: lea edi, [r12 + r8]
    *(bytes<0>*)<sym> = t390;

    // 0x1815cdfc5: sub edi, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x1815cdfd2: and r8d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x1815cdfdc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t393;
    *(uint8_t*)0x7fff001fee0e = t394;
    *(uint8_t*)0x7fff001fee0d = t395;
    *(uint8_t*)0x7fff001fee0c = t396;
    *(uint8_t*)0x7fff001fee0b = t397;
    *(uint8_t*)0x7fff001fee0a = t398;
    *(uint8_t*)0x7fff001fee09 = t399;
    *(uint64_t*)0x7fff001fee08 = v5939;

    // 0x1815cdfe4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t400;
    *(uint8_t*)0x7fff001fedce = t401;
    *(uint8_t*)0x7fff001fedcd = t402;
    *(uint8_t*)0x7fff001fedcc = t403;
    *(uint8_t*)0x7fff001fedcb = t404;
    *(uint8_t*)0x7fff001fedca = t405;
    *(uint8_t*)0x7fff001fedc9 = t406;
    *(uint64_t*)0x7fff001fedc8 = v5958;

    // 0x1815cdfeb: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t407;
    *(uint8_t*)0x7fff001fedde = t408;
    *(uint8_t*)0x7fff001feddd = t409;
    *(uint8_t*)0x7fff001feddc = t410;
    *(uint8_t*)0x7fff001feddb = t411;
    *(uint8_t*)0x7fff001fedda = t412;
    *(uint8_t*)0x7fff001fedd9 = t413;
    *(uint64_t*)0x7fff001fedd8 = v5973;

    // 0x1815cdff8: mov ebx, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x1815cdffa: and ebx, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x1815cdffd: and eax, r10d
    *(bytes<0>*)<sym> = t416;

    // 0x1815ce000: and edi, r10d
    *(bytes<0>*)<sym> = t417;

    // 0x1815ce011: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t418;

    // 0x1815ce015: and edx, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x1815ce018: cmp ebx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x1815ce026: cmp edi, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1815ce02c: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t422;

    // 0x1815ce02f: add r9d, r14d
    *(bytes<0>*)<sym> = t423;

    // 0x1815ce035: sub r9d, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x1815ce038: sub r9d, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1815ce056: and esi, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1815ce058: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t427;
    *(uint8_t*)0x7fff001fedfe = t428;
    *(uint8_t*)0x7fff001fedfd = t429;
    *(uint8_t*)0x7fff001fedfc = t430;
    *(uint8_t*)0x7fff001fedfb = t431;
    *(uint8_t*)0x7fff001fedfa = t432;
    *(uint8_t*)0x7fff001fedf9 = t433;
    *(uint64_t*)0x7fff001fedf8 = v6154;

    // 0x1815ce05c: and ebx, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x1815ce05f: and r15d, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x1815ce06d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x6;
    *(uint8_t*)0x7fff001fede1 = 0x3;
    *(uint64_t*)0x7fff001fede0 = v6197;

    // 0x1815ce071: add eax, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x1815ce074: and r9d, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x1815ce07a: cmp edx, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x1815ce080: mov dword ptr [rbp - 0x94], r14d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t439;
    *(uint32_t*)0x7fff001fed9c = t440;

    // 0x1815ce087: add ecx, r14d
    *(bytes<0>*)<sym> = t441;

    // 0x1815ce08c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t442;

    // 0x1815ce096: mov edx, esi
    *(bytes<0>*)<sym> = t443;

    // 0x1815ce098: and edx, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x1815ce09b: or edx, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x1815ce0a1: cmp r15d, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x1815ce0a8: mov ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t422;

    // 0x1815ce0ab: add r8d, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1815ce0ae: neg r8d
    *(bytes<0>*)<sym> = t448;

    // 0x1815ce0b3: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t449;

    // 0x1815ce0ca: mov edi, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x1815ce0cc: and edi, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1815ce0ce: or edi, r13d
    *(bytes<0>*)<sym> = t452;

    // 0x1815ce0d1: add eax, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1815ce0d6: and r15d, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x1815ce0d9: sub eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t455;

    // 0x1815ce0dc: sub eax, edi
    *(bytes<0>*)<sym> = t456;

    // 0x1815ce0de: and r10d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1815ce0fd: xor eax, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x1815ce10d: cmp r9d, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x1815ce11e: add edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t460;

    // 0x1815ce121: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t461;

    // 0x1815ce132: cmp r10d, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x1815ce14f: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t463;
    *(uint8_t*)0x7fff001fee46 = t464;
    *(uint8_t*)0x7fff001fee45 = t465;
    *(uint8_t*)0x7fff001fee44 = t466;
    *(uint8_t*)0x7fff001fee43 = t467;
    *(uint8_t*)0x7fff001fee42 = t468;
    *(uint8_t*)0x7fff001fee41 = t469;
    *(uint64_t*)0x7fff001fee40 = v6574;

    // 0x1815ce156: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v6589;

    // 0x1815ce15e: mov qword ptr [r9 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t477;
    *(uint8_t*)0x7fff001feebe = t478;
    *(uint8_t*)0x7fff001feebd = t479;
    *(uint8_t*)0x7fff001feebc = t480;
    *(uint8_t*)0x7fff001feebb = t481;
    *(uint8_t*)0x7fff001feeba = t482;
    *(uint8_t*)0x7fff001feeb9 = t483;
    *(uint64_t*)0x7fff001feeb8 = v6602;

    // 0x1815ce16b: add edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t484;

    // 0x1815ce16e: neg edi
    *(bytes<0>*)<sym> = t485;

    // 0x1815ce170: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t486;

    // 0x1815ce180: movzx eax, bl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x1815ce1b7: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t489;
    *(uint8_t*)0x7fff001feec6 = t490;
    *(uint8_t*)0x7fff001feec5 = t491;
    *(uint8_t*)0x7fff001feec4 = t492;
    *(uint8_t*)0x7fff001feec3 = t493;
    *(uint8_t*)0x7fff001feec2 = t494;
    *(uint8_t*)0x7fff001feec1 = t495;
    *(uint64_t*)0x7fff001feec0 = v6747;

    // 0x1815ce1da: mov qword ptr [r9 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6778;

    // 0x1815ce1fd: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6809;

    // 0x1815ce2dc: mov r11d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t338;

    // 0x1815ce2f6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7092;

    // 0x1815ce2fc: and byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815ce322: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xad;
    *(uint8_t*)0x7fff001fedbe = 0x8c;
    *(uint8_t*)0x7fff001fedbd = 0xf;
    *(uint8_t*)0x7fff001fedbc = 0x83;
    *(uint8_t*)0x7fff001fedbb = 0x56;
    *(uint8_t*)0x7fff001fedba = 0xfb;
    *(uint8_t*)0x7fff001fedb9 = 0x57;
    *(uint64_t*)0x7fff001fedb8 = v7146;

    // 0x1815ce350: mov r15d, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x1815ce3cf: mov dword ptr [rdx + 0x199], ecx
    *(uint32_t*)0x7fff001fefd9 = 0x8031d948;

    // 0x1815ce3d9: mov word ptr [rdx + 0x19d], cx
    *(uint16_t*)0x7fff001fefdd = 0x1;

    // 0x1815ce492: mov dword ptr [r12 + 0x1a1], edx
    *(uint32_t*)0x7fff001fefe1 = 0x803a4ba5;

    // 0x1815ce49e: mov word ptr [r12 + 0x1a5], dx
    *(uint16_t*)0x7fff001fefe5 = 0x1;

    // 0x1815ce4dc: mov eax, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1815ce500: mov dword ptr [r12 + 0x1a9], r10d
    *(uint32_t*)0x7fff001fefe9 = 0x180396c;

    // 0x1815ce50c: mov word ptr [r12 + 0x1ad], r10w
    *(uint16_t*)0x7fff001fefed = 0x0;

    // 0x18039f169: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x18039f16e;

    // 0x18039f176: call 0x1801a1e2c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x18039f17b;

    // 0x1801a1e2c: push r14
    *(uint8_t*)0x7fff001feff7 = t498;
    *(uint8_t*)0x7fff001feff6 = t499;
    *(uint8_t*)0x7fff001feff5 = t500;
    *(uint8_t*)0x7fff001feff4 = t501;
    *(uint8_t*)0x7fff001feff3 = t502;
    *(uint8_t*)0x7fff001feff2 = t503;
    *(uint8_t*)0x7fff001feff1 = t504;
    *(uint64_t*)0x7fff001feff0 = v8007;

    // 0x1801a1e2e: push rsi
    *(uint8_t*)0x7fff001fefef = t505;
    *(uint8_t*)0x7fff001fefee = t506;
    *(uint8_t*)0x7fff001fefed = t507;
    *(uint8_t*)0x7fff001fefec = t508;
    *(uint8_t*)0x7fff001fefeb = t509;
    *(uint8_t*)0x7fff001fefea = t510;
    *(uint8_t*)0x7fff001fefe9 = t511;
    *(uint64_t*)0x7fff001fefe8 = v8023;

    // 0x1801a1e2f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t512;
    *(uint8_t*)0x7fff001fefe6 = t513;
    *(uint8_t*)0x7fff001fefe5 = t514;
    *(uint8_t*)0x7fff001fefe4 = t515;
    *(uint8_t*)0x7fff001fefe3 = t516;
    *(uint8_t*)0x7fff001fefe2 = t517;
    *(uint8_t*)0x7fff001fefe1 = t518;
    *(uint64_t*)0x7fff001fefe0 = v7981;

    // 0x1801a1e30: push rbp
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v8037;

    // 0x1801a1e31: push rbx
    *(uint8_t*)0x7fff001fefd7 = t526;
    *(uint8_t*)0x7fff001fefd6 = t527;
    *(uint8_t*)0x7fff001fefd5 = t528;
    *(uint8_t*)0x7fff001fefd4 = t529;
    *(uint8_t*)0x7fff001fefd3 = t530;
    *(uint8_t*)0x7fff001fefd2 = t531;
    *(uint8_t*)0x7fff001fefd1 = t532;
    *(uint64_t*)0x7fff001fefd0 = v8015;

    // 0x1801a1e39: mov eax, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1801a1e67: imul ecx, r14d, 0x678a5e12
    *(bytes<0>*)<sym> = t534;

    // 0x1801a1e6e: xor ecx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1801a1eac: cmp ecx, 0x1967ac6f
    *(bytes<0>*)<sym> = t536;

    // 0x1801a1ebb: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fefcf = t537;
    *(uint8_t*)0x7fff001fefce = t538;
    *(uint8_t*)0x7fff001fefcd = t539;
    *(uint8_t*)0x7fff001fefcc = t540;
    *(uint8_t*)0x7fff001fefcb = t541;
    *(uint8_t*)0x7fff001fefca = t542;
    *(uint8_t*)0x7fff001fefc9 = t543;
    *(uint64_t*)0x7fff001fefc8 = v8240;

    // 0x1801a1f48: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x1a;
    *(uint8_t*)0x7fff001fef99 = 0x1f;
    *(uint64_t*)0x7fff001fef98 = 0x1801a1f4b;

    // 0xc04e65471dae2c1b: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t544;
    *(uint8_t*)0x7a71cd1507b2563 = t544;

    // 0xc04e65471dae2c1d: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t545;
    *(uint8_t*)0x7a71cd1507b2563 = t545;

    // 0xc04e65471dae2c1f: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t546;
    *(uint8_t*)0x7a71cd1507b2563 = t546;

    // 0xc04e65471dae2c21: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t547;
    *(uint8_t*)0x7a71cd1507b2563 = t547;

    // 0xc04e65471dae2c23: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t548;
    *(uint8_t*)0x7a71cd1507b2563 = t548;

    // 0xc04e65471dae2c25: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t549;
    *(uint8_t*)0x7a71cd1507b2563 = t549;

    // 0xc04e65471dae2c27: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t550;
    *(uint8_t*)0x7a71cd1507b2563 = t550;

    // 0xc04e65471dae2c29: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t551;
    *(uint8_t*)0x7a71cd1507b2563 = t551;

    // 0xc04e65471dae2c2b: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t552;
    *(uint8_t*)0x7a71cd1507b2563 = t552;

    // 0xc04e65471dae2c2d: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t553;
    *(uint8_t*)0x7a71cd1507b2563 = t553;

    // 0xc04e65471dae2c2f: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t554;
    *(uint8_t*)0x7a71cd1507b2563 = t554;

    // 0xc04e65471dae2c31: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t555;
    *(uint8_t*)0x7a71cd1507b2563 = t555;

    // 0xc04e65471dae2c33: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t556;
    *(uint8_t*)0x7a71cd1507b2563 = t556;

    // 0xc04e65471dae2c35: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t557;
    *(uint8_t*)0x7a71cd1507b2563 = t557;

    // 0xc04e65471dae2c37: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t558;
    *(uint8_t*)0x7a71cd1507b2563 = t558;

    // 0xc04e65471dae2c39: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t559;
    *(uint8_t*)0x7a71cd1507b2563 = t559;

    // 0xc04e65471dae2c3b: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t560;
    *(uint8_t*)0x7a71cd1507b2563 = t560;

    // 0xc04e65471dae2c3d: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t561;
    *(uint8_t*)0x7a71cd1507b2563 = t561;

    // 0xc04e65471dae2c3f: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t562;
    *(uint8_t*)0x7a71cd1507b2563 = t562;

    // 0xc04e65471dae2c41: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t563;
    *(uint8_t*)0x7a71cd1507b2563 = t563;

    // 0xc04e65471dae2c43: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t564;
    *(uint8_t*)0x7a71cd1507b2563 = t564;

    // 0xc04e65471dae2c45: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t565;
    *(uint8_t*)0x7a71cd1507b2563 = t565;

    // 0xc04e65471dae2c47: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t566;
    *(uint8_t*)0x7a71cd1507b2563 = t566;

    // 0xc04e65471dae2c49: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t567;
    *(uint8_t*)0x7a71cd1507b2563 = t567;

    // 0xc04e65471dae2c4b: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t568;
    *(uint8_t*)0x7a71cd1507b2563 = t568;

    // 0xc04e65471dae2c4d: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t569;
    *(uint8_t*)0x7a71cd1507b2563 = t569;

    // 0xc04e65471dae2c4f: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t570;
    *(uint8_t*)0x7a71cd1507b2563 = t570;

    // 0xc04e65471dae2c51: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t571;
    *(uint8_t*)0x7a71cd1507b2563 = t571;

    // 0xc04e65471dae2c53: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t572;
    *(uint8_t*)0x7a71cd1507b2563 = t572;

    // 0xc04e65471dae2c55: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t573;
    *(uint8_t*)0x7a71cd1507b2563 = t573;

    // 0xc04e65471dae2c57: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t574;
    *(uint8_t*)0x7a71cd1507b2563 = t574;

    // 0xc04e65471dae2c59: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t575;
    *(uint8_t*)0x7a71cd1507b2563 = t575;

    // 0xc04e65471dae2c5b: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t576;
    *(uint8_t*)0x7a71cd1507b2563 = t576;

    // 0xc04e65471dae2c5d: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t577;
    *(uint8_t*)0x7a71cd1507b2563 = t577;

    // 0xc04e65471dae2c5f: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t578;
    *(uint8_t*)0x7a71cd1507b2563 = t578;

    // 0xc04e65471dae2c61: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t579;
    *(uint8_t*)0x7a71cd1507b2563 = t579;

    // 0xc04e65471dae2c63: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t580;
    *(uint8_t*)0x7a71cd1507b2563 = t580;

    // 0xc04e65471dae2c65: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t581;
    *(uint8_t*)0x7a71cd1507b2563 = t581;

    // 0xc04e65471dae2c67: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t582;
    *(uint8_t*)0x7a71cd1507b2563 = t582;

    // 0xc04e65471dae2c69: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t583;
    *(uint8_t*)0x7a71cd1507b2563 = t583;

    // 0xc04e65471dae2c6b: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t584;
    *(uint8_t*)0x7a71cd1507b2563 = t584;

    // 0xc04e65471dae2c6d: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t585;
    *(uint8_t*)0x7a71cd1507b2563 = t585;

    // 0xc04e65471dae2c6f: add byte ptr [rax], al
    *(uint8_t*)0x7a71cd1507b2563 = t586;
    *(uint8_t*)0x7a71cd1507b2563 = t586;
```

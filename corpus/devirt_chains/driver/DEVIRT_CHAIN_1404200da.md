# Devirtualized pseudocode — chain driver_1404200da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404200da` |
| seed | `0x7b449a7dabf4852d` |
| insns_emulated | `3687` |
| expected_insns | `1028` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x144a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 954 |
| raw mem_writes | 6548 |
| stmts after lifting | 2392 |
| constant-only writes before fold | 1178 |
| constant-only writes after fold  | 1178 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 532 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa5
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x144c
```

## CSE common sub-expressions

```
    t1 = (v3431 - v3013)
    t2 = (v3484 + v3067)
    t3 = (v3492 - v2959)
    t4 = (v3525 - v3502)
    t5 = (v3541 + v3502)
    t6 = (v3549 + v3557)
    t7 = concat(extract<63:8>(v3067), v3426)
    t8 = (v4182 + v3000)
    t9 = (v4190 - v4176)
   t10 = (v4206 + v4198)
   t11 = (v4235 + v4243)
   t12 = (v4445 ^ v4441)
   t13 = (v4447 * v4441)
   t14 = (v4458 >> 0x3c)
   t15 = (v4467 >> 0x20)
   t16 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t17 = (v4476 ^ v4454)
   t18 = (v4508 * v4441)
   t19 = (v4521 ^ v4519)
   t20 = (v4525 * v4519)
   t21 = (v4536 >> 0x3c)
   t22 = (v4545 >> 0x20)
   t23 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t24 = (v4554 ^ v4532)
   t25 = (v4561 * v4519)
   t26 = (v4515 ^ v4568)
   t27 = (v4581 ^ v4579)
   t28 = (v4583 * v4579)
   t29 = (v4594 >> 0x3c)
   t30 = (v4603 >> 0x20)
   t31 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t32 = (v4619 + v4572)
   t33 = (v4612 ^ v4590)
   t34 = (v4629 * v4579)
   t35 = (v4636 ^ v4568)
   t36 = (v4649 ^ v4647)
   t37 = (v4651 * v4647)
   t38 = (v4662 >> 0x3c)
   t39 = (v4671 >> 0x20)
   t40 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t41 = (v4687 ^ v4640)
   t42 = (v4680 ^ v4658)
   t43 = (v4696 * v4647)
   t44 = (v4703 ^ v4568)
   t45 = (v4714 ^ v4707)
   t46 = (v4716 | v4689)
   t47 = concat(0x0, ((v4775 == 1) ? 0x1 : 0x0))
   t48 = (v4781 ^ v4779)
   t49 = (v4783 * v4779)
   t50 = (v4794 >> 0x3c)
   t51 = (v4803 >> 0x20)
   t52 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
   t53 = (v4812 ^ v4790)
   t54 = (v4819 * v4779)
   t55 = (v4826 ^ v4568)
   t56 = concat(0x0, ((v4852 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4900)
   t58 = (v4621 * v4901)
   t59 = (v5027 - v4981)
   t60 = (v5037 + v4981)
   t61 = (v5365 - v5357)
   t62 = (v5379 ^ v5375)
   t63 = (v5381 * v5375)
   t64 = (v5392 >> 0x3c)
   t65 = (v5401 >> 0x20)
   t66 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
   t67 = (v5417 + v5367)
   t68 = (v5410 ^ v5388)
   t69 = (v5427 * v5375)
   t70 = (v5440 ^ v5438)
   t71 = (v5442 * v5438)
   t72 = (v5453 >> 0x3c)
   t73 = (v5462 >> 0x20)
   t74 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
   t75 = (v5471 ^ v5449)
   t76 = (v5478 * v5438)
   t77 = -(v5535)
   t78 = (v5545 + v5537)
   t79 = (v5547 + 0x75f28)
   t80 = (v5434 ^ v5485)
   t81 = concat(0xecc65f2e7c379d, ((v5589 == 1) ? 0x1 : 0x0))
   t82 = (v5599 ^ v5597)
   t83 = (v5601 * v5597)
   t84 = (v5612 >> 0x3c)
   t85 = (v5621 >> 0x20)
   t86 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
   t87 = (v5630 ^ v5608)
   t88 = (v5637 * v5597)
   t89 = (v5644 ^ v5485)
   t90 = concat(0x7fff001ff0, ((v5663 == 1) ? 0x1 : 0x0))
   t91 = (v5673 ^ v5671)
   t92 = (v5675 * v5671)
   t93 = (v5686 >> 0x3c)
   t94 = (v5695 >> 0x20)
   t95 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
   t96 = (v5704 ^ v5682)
   t97 = (v5711 * v5671)
   t98 = (v5718 ^ v5485)
   t99 = concat(extract<63:8>(v5722), ((v5737 == 1) ? 0x1 : 0x0))
  t100 = (v5377 ^ v5745)
  t101 = (v5747 * v5745)
  t102 = (v5758 >> 0x3c)
  t103 = (v5767 >> 0x20)
  t104 = (v5769 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
  t105 = (v5776 ^ v5754)
  t106 = (v5783 * v5745)
  t107 = (v5790 ^ v5485)
  t108 = (v5812 - v5357)
  t109 = (v5822 - v5570)
  t110 = (v5838 + v5830)
  t111 = (v5357 + v2792)
  t112 = (v5856 + v5570)
  t113 = (v5872 + v5864)
  t114 = zext<?>(v5884)
  t115 = concat(extract<63:8>(v5885), (((v5663 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)))
  t116 = concat(extract<63:8>(v5885), ((((v5663 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) & ((v5737 == 1) ? 0x1 : 0x0)))
  t117 = zext<?>(v5902)
  t118 = zext<?>(v5905)
  t119 = (v5840 * v5906)
  t120 = (v5882 + v5913)
  t121 = (v5966 - v5938)
  t122 = (v6007 - v5994)
  t123 = (v6023 + v6015)
  t124 = (v5994 + v5938)
  t125 = (v5968 - v5994)
  t126 = (v6033 + v6045)
  t127 = (v6035 - v6045)
  t128 = (v6057 * v5906)
  t129 = (v6065 + v6049)
  t130 = zext<?>(v6081)
  t131 = zext<?>(v6084)
  t132 = zext<?>(v6094)
  t133 = zext<?>(v6097)
  t134 = zext<?>(v6105)
  t135 = zext<?>(v6114)
  t136 = zext<?>(v6123)
  t137 = zext<?>(v6131)
  t138 = zext<?>(v6140)
  t139 = zext<?>(v6143)
  t140 = zext<?>(v6152)
  t141 = (v6160 >> 0x16)
  t142 = zext<?>(v6169)
  t143 = zext<?>(v6172)
  t144 = zext<?>(v6188)
  t145 = zext<?>(v6191)
  t146 = zext<?>(v6200)
  t147 = zext<?>(v6209)
  t148 = concat(0x0, (((~(v6226) & ~(v6230)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6236)
  t150 = zext<?>(v6244)
  t151 = zext<?>(v6253)
  t152 = zext<?>(v6262)
  t153 = (v6254 << 0x16)
  t154 = (v6153 | v6270)
  t155 = zext<?>(v6284)
  t156 = zext<?>(v6287)
  t157 = zext<?>(v6295)
  t158 = zext<?>(v6303)
  t159 = zext<?>(v6311)
  t160 = zext<?>(v6319)
  t161 = (v6327 >> 0x2c)
  t162 = zext<?>(v6336)
  t163 = zext<?>(v6339)
  t164 = zext<?>(v6347)
  t165 = zext<?>(v6358)
  t166 = zext<?>(v6366)
  t167 = zext<?>(v6369)
  t168 = zext<?>(v6377)
  t169 = zext<?>(v6385)
  t170 = concat(0x0, ((v6406 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6410)
  t172 = concat(0x0, (((~(v6427) & ~(v6431)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6435)
  t174 = zext<?>(v6443)
  t175 = zext<?>(v6462)
  t176 = zext<?>(v6471)
  t177 = zext<?>(v6480)
  t178 = (v6481 << 0x2c)
  t179 = (v6277 & v6496)
  t180 = (v6498 | v6489)
  t181 = (v6512 - v6505)
  t182 = (v6534 - v6505)
  t183 = (v6541 - v6526)
  t184 = (v6557 + v6549)
  t185 = (v6505 + v6526)
  t186 = (v6567 + v6585)
  t187 = -(v6585)
  t188 = (v6597 * v5906)
  t189 = (v6605 + v6589)
  t190 = (v6628 + v2911)
  t191 = (v6630 - v2833)
  t192 = (v6648 | v6043)
  t193 = (v6668 | v6661)
  t194 = (v6677 * v6646)
  t195 = (v6684 + v3399)
  t196 = (v6348 << 0x2c)
  t197 = (v6079 & v6496)
  t198 = (v6714 | v6707)
  t199 = (v6730 - v6721)
  t200 = (v6744 - v6721)
  t201 = (v6746 - v6740)
  t202 = (v6754 * v6661)
  t203 = (v6762 + v6740)
  t204 = (v6766 + v6721)
  t205 = (v6858 - v6851)
  t206 = (v6887 - v6872)
  t207 = (v6903 + v6895)
  t208 = (v6872 + v6868)
  t209 = (v6860 - v6872)
  t210 = (v6913 + v6923)
  t211 = (v6935 - v6923)
  t212 = (v6937 * v5906)
  t213 = (v6945 + v6927)
  t214 = zext<?>(v6988)
  t215 = concat(extract<63:8>(v6923), ((v6983 == 0) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v6989), (v3426 | ((v6983 == 0) ? 0x1 : 0x0)))
  t217 = zext<?>(v7000)
  t218 = concat(extract<63:8>(v7001), (extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))))
  t219 = concat(extract<63:8>(v7003), (extract<7:0>((v6986 + v6991)) & 0x7))
  t220 = concat(extract<63:8>(v6923), (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0))
  t221 = concat(extract<63:8>(v7001), ((extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))) & 0x7))
  t222 = concat(extract<63:8>(v7003), (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v7047)
  t224 = concat(extract<63:8>(v7048), ((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)))
  t225 = zext<?>(v7058)
  t226 = concat(extract<63:8>(v7048), (((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) << 0x3))
  t227 = concat(extract<63:8>(v7048), ((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))) & 0x7)))
  t228 = concat(extract<63:8>(v7059), (((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) & 0x7))
  t229 = concat(extract<63:8>(v3067), 0x4)
  t230 = zext<?>(v7089)
  t231 = concat(extract<63:8>(v7090), (extract<7:0>((v7028 + v7082)) & 0x7))
  t232 = concat(extract<63:8>(v6609), ((v7097 == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v6609), (((v7097 == 1) ? 0x1 : 0x0) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v6923), (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v3067), (0x4 + (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v3067), -((0x4 + (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0))))
  t237 = concat(extract<63:8>(v3067), ((v7158 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v3067), (((v7158 == 1) ? 0x1 : 0x0) & (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v3067), ((((v7158 == 1) ? 0x1 : 0x0) & (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) | (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0)))
  t240 = concat(extract<63:8>(v6609), ((((v7097 == 1) ? 0x1 : 0x0) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0)) - ((((v7158 == 1) ? 0x1 : 0x0) & (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) | (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))))
  t241 = concat(extract<63:8>(v6609), (((((v7097 == 1) ? 0x1 : 0x0) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0)) - ((((v7158 == 1) ? 0x1 : 0x0) & (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) | (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))) << 0x6))
  t242 = concat(extract<63:8>(v7048), (((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))) & 0x7)) & 0x3f))
  t243 = concat(extract<63:8>(v7048), ((((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))) & 0x7)) & 0x3f) | (((((v7097 == 1) ? 0x1 : 0x0) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0)) - ((((v7158 == 1) ? 0x1 : 0x0) & (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) | (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t244 = zext<?>(v7245)
  t245 = (v7236 + v7246)
  t246 = (v7264 - v7280)
  t247 = (v7272 + v7280)
  t248 = (v7300 + v7292)
  t249 = (v7284 * v6661)
  t250 = (v7302 + v7310)
  t251 = (v6977 - v7335)
  t252 = concat(extract<63:8>(v7003), 0x0)
  t253 = concat(extract<63:8>(v7314), 0x1)
  t254 = concat(extract<63:8>(v7314), 0x0)
  t255 = (v7337 * v7468)
  t256 = (v7475 + v7335)
  t257 = (v7498 - v7500)
  t258 = (v7502 * v7468)
  t259 = (v7510 + v7500)
  t260 = (v7541 + v7539)
  t261 = (v7543 - v7535)
  t262 = (v7551 * v6661)
  t263 = (v7563 + v7559)
  t264 = concat(0x89ba1767c0234b, ((v5663 == 1) ? 0x1 : 0x0))
  t265 = concat(0x89ba1767c0234b, (((v5663 == 1) ? 0x1 : 0x0) & ((v5737 == 1) ? 0x1 : 0x0)))
  t266 = concat(0x89ba1767c0234b, ((((v5663 == 1) ? 0x1 : 0x0) & ((v5737 == 1) ? 0x1 : 0x0)) & ((v5589 == 1) ? 0x1 : 0x0)))
  t267 = zext<?>(v7648)
  t268 = zext<?>(v7661)
  t269 = zext<?>(v7666)
  t270 = zext<?>(v7697)
  t271 = (v7732 * v7605)
  t272 = extract<127:64>((zext<?>(v7732) * 0xae878295f083735c))
  t273 = (v7613 * v7739)
  t274 = (v7742 | v7746)
  t275 = (v7741 + v3757)
  t276 = (v7750 + zext<?>(v7759))
  t277 = (v7795 * v7799)
  t278 = (v7817 + v7801)
  t279 = (v7837 - v7831)
  t280 = (v7809 - v7831)
  t281 = (v7861 + v7865)
  t282 = (v7853 - v7865)
  t283 = (v7877 * v7885)
  t284 = (v7887 + v7869)
  t285 = (v7912 * v7885)
  t286 = (v7954 + v7952)
  t287 = (v7956 - v7945)
  t288 = (v7974 + v7972)
  t289 = (v7976 * v7885)
  t290 = (v7986 + v7994)
  t291 = (v7797 * v8072)
  t292 = (v8078 - v7827)
  t293 = (v8072 + v8080)
  t294 = (v8080 - v8096)
  t295 = (v8110 + v8108)
  t296 = (v8112 * v7885)
  t297 = (v8074 + v8033)
  t298 = (v8124 + v7827)
  t299 = (v8132 + v8096)
  t300 = (v8140 + v8120)
  t301 = (v8148 + v7363)
  t302 = (v8164 + v8156)
  t303 = zext<?>(v8254)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2805)
  t389 = extract<55:48>(v2805)
  t390 = extract<47:40>(v2805)
  t391 = extract<39:32>(v2805)
  t392 = extract<31:24>(v2805)
  t393 = extract<23:16>(v2805)
  t394 = extract<15:8>(v2805)
  t395 = extract<63:56>(v2818)
  t396 = extract<55:48>(v2818)
  t397 = extract<47:40>(v2818)
  t398 = extract<39:32>(v2818)
  t399 = extract<31:24>(v2818)
  t400 = extract<23:16>(v2818)
  t401 = extract<15:8>(v2818)
  t402 = extract<63:56>(v2946)
  t403 = extract<55:48>(v2946)
  t404 = extract<47:40>(v2946)
  t405 = extract<39:32>(v2946)
  t406 = extract<31:24>(v2946)
  t407 = extract<23:16>(v2946)
  t408 = extract<15:8>(v2946)
  t409 = extract<63:56>(v2961)
  t410 = extract<55:48>(v2961)
  t411 = extract<47:40>(v2961)
  t412 = extract<39:32>(v2961)
  t413 = extract<31:24>(v2961)
  t414 = extract<23:16>(v2961)
  t415 = extract<15:8>(v2961)
  t416 = extract<63:56>(v2987)
  t417 = extract<55:48>(v2987)
  t418 = extract<47:40>(v2987)
  t419 = extract<39:32>(v2987)
  t420 = extract<31:24>(v2987)
  t421 = extract<23:16>(v2987)
  t422 = extract<15:8>(v2987)
  t423 = extract<63:56>(v3000)
  t424 = extract<55:48>(v3000)
  t425 = extract<47:40>(v3000)
  t426 = extract<39:32>(v3000)
  t427 = extract<31:24>(v3000)
  t428 = extract<23:16>(v3000)
  t429 = extract<15:8>(v3000)
  t430 = extract<63:56>(v3041)
  t431 = extract<55:48>(v3041)
  t432 = extract<47:40>(v3041)
  t433 = extract<39:32>(v3041)
  t434 = extract<31:24>(v3041)
  t435 = extract<23:16>(v3041)
  t436 = extract<15:8>(v3041)
  t437 = extract<63:56>(v2911)
  t438 = extract<55:48>(v2911)
  t439 = extract<47:40>(v2911)
  t440 = extract<39:32>(v2911)
  t441 = extract<31:24>(v2911)
  t442 = extract<23:16>(v2911)
  t443 = extract<15:8>(v2911)
  t444 = extract<63:56>(v3013)
  t445 = extract<55:48>(v3013)
  t446 = extract<47:40>(v3013)
  t447 = extract<39:32>(v3013)
  t448 = extract<31:24>(v3013)
  t449 = extract<23:16>(v3013)
  t450 = extract<15:8>(v3013)
  t451 = extract<63:56>(v3067)
  t452 = extract<55:48>(v3067)
  t453 = extract<47:40>(v3067)
  t454 = extract<39:32>(v3067)
  t455 = extract<31:24>(v3067)
  t456 = extract<23:16>(v3067)
  t457 = extract<15:8>(v3067)
  t458 = (v4830 - v4837)
  t459 = (extract<31:0>(v4856) & extract<31:0>(v4777))
  t460 = extract<63:56>(v4901)
  t461 = extract<55:48>(v4901)
  t462 = extract<47:40>(v4901)
  t463 = extract<39:32>(v4901)
  t464 = extract<31:24>(v4900)
  t465 = extract<23:16>(v4900)
  t466 = extract<15:8>(v4900)
  t467 = (v5574 - v5581)
  t468 = ((v5589 == 1) ? 0x1 : 0x0)
  t469 = (v5648 - v5655)
  t470 = ((v5663 == 1) ? 0x1 : 0x0)
  t471 = (v5722 - v5729)
  t472 = ((v5737 == 1) ? 0x1 : 0x0)
  t473 = extract<63:56>(v5794)
  t474 = extract<55:48>(v5794)
  t475 = extract<47:40>(v5794)
  t476 = extract<39:32>(v5794)
  t477 = extract<31:24>(v5794)
  t478 = extract<23:16>(v5794)
  t479 = extract<15:8>(v5794)
  t480 = extract<31:0>(v5665)
  t481 = ((((v5663 == 1) ? 0x1 : 0x0) & ((v5589 == 1) ? 0x1 : 0x0)) & ((v5737 == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v5901)
  t483 = (v5902 & 0x1)
  t484 = extract<63:56>(v5945)
  t485 = extract<55:48>(v5945)
  t486 = extract<47:40>(v5945)
  t487 = extract<39:32>(v5945)
  t488 = extract<31:24>(v5945)
  t489 = extract<23:16>(v5945)
  t490 = extract<15:8>(v5945)
  t491 = extract<31:0>(v6079)
  t492 = (v6081 & 0x3fffff)
  t493 = (v6094 & 0x10311b)
  t494 = (v6097 + v6097)
  t495 = (0x10311b + extract<31:0>(v6079))
  t496 = (v6114 & 0x3fffff)
  t497 = -(v6105)
  t498 = extract<31:0>((v6132 + v6079))
  t499 = (v6140 + 0x10311b)
  t500 = (v6143 & 0x3fffff)
  t501 = extract<31:0>(v6162)
  t502 = (v6169 & 0x3fffff)
  t503 = (v6123 - v6084)
  t504 = ((v6188 + 0x359cda) + zext<?>(v6182))
  t505 = (0x2 * extract<31:0>(v6162))
  t506 = (v6200 & 0x2b39b4)
  t507 = (v6152 - v6123)
  t508 = (v6191 & 0x3fffff)
  t509 = (v6191 - v6209)
  t510 = (v6244 - extract<31:0>(v6232))
  t511 = (0x3fffff & v6253)
  t512 = extract<31:0>(v5964)
  t513 = (v6284 & 0x7ff)
  t514 = (v6287 << 0x6)
  t515 = (extract<31:0>(v5964) << 0x6)
  t516 = (v6303 & 0x3e0000)
  t517 = (v6311 | v6295)
  t518 = extract<31:0>((v6329 + v6320))
  t519 = (v6319 & extract<31:0>(v6329))
  t520 = (v6336 - v6339)
  t521 = (v6172 >> 0x15)
  t522 = extract<31:0>((v6359 + (v6348 * 0x2)))
  t523 = (v6366 & 0xfe0f1)
  t524 = (v6209 | extract<31:0>(v6232))
  t525 = -(v6377)
  t526 = (v6385 & 0x3fffff)
  t527 = (extract<31:0>(v6408) & extract<31:0>(v6232))
  t528 = (v6262 - v6236)
  t529 = (extract<31:0>(v6433) | v6410)
  t530 = (v6435 + v6369)
  t531 = (v6236 - v6172)
  t532 = (v6347 + zext<?>(v6454))
  t533 = (v6462 - v6443)
  t534 = (v6471 + 0xff078)
  t535 = extract<63:56>(v6609)
  t536 = extract<55:48>(v6609)
  t537 = extract<47:40>(v6609)
  t538 = extract<39:32>(v6609)
  t539 = extract<31:24>(v6609)
  t540 = extract<23:16>(v6609)
  t541 = extract<15:8>(v6609)
  t542 = extract<63:56>(v5906)
  t543 = extract<55:48>(v5906)
  t544 = extract<47:40>(v5906)
  t545 = extract<39:32>(v5906)
  t546 = extract<31:24>(v5905)
  t547 = extract<23:16>(v5905)
  t548 = extract<15:8>(v5905)
  t549 = extract<63:56>(v6688)
  t550 = extract<55:48>(v6688)
  t551 = extract<47:40>(v6688)
  t552 = extract<39:32>(v6688)
  t553 = extract<31:24>(v6688)
  t554 = extract<23:16>(v6688)
  t555 = extract<15:8>(v6688)
  t556 = extract<63:56>(v6774)
  t557 = extract<55:48>(v6774)
  t558 = extract<47:40>(v6774)
  t559 = extract<39:32>(v6774)
  t560 = extract<31:24>(v6774)
  t561 = extract<23:16>(v6774)
  t562 = extract<15:8>(v6774)
  t563 = extract<63:56>(v6949)
  t564 = extract<55:48>(v6949)
  t565 = extract<47:40>(v6949)
  t566 = extract<39:32>(v6949)
  t567 = extract<31:24>(v6949)
  t568 = extract<23:16>(v6949)
  t569 = extract<15:8>(v6949)
  t570 = extract<31:0>(v6977)
  t571 = extract<31:0>(v6986)
  t572 = extract<31:0>((v6986 + v6991))
  t573 = (((v6983 == 0) ? 0x1 : 0x0) - (extract<7:0>((v6986 + v6991)) & 0x7))
  t574 = (((extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))) & 0x7) - (extract<7:0>((v6986 + v6991)) & 0x7))
  t575 = extract<31:0>(v7028)
  t576 = extract<31:0>(v7050)
  t577 = extract<31:0>((v7028 + v7082))
  t578 = ((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) & 0x7) - (extract<7:0>((v7028 + v7082)) & 0x7))
  t579 = (-((0x4 + (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0))) & 0x7)
  t580 = ((((((((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0) - (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6986 + v6991)) - (v3426 | ((v6983 == 0) ? 0x1 : 0x0))) & 0x7)) & 0x3f) | (((((v7097 == 1) ? 0x1 : 0x0) & (((~(v7022) & ~(v7026)) == 1) ? 0x1 : 0x0)) - ((((v7158 == 1) ? 0x1 : 0x0) & (((~(v7039) & ~(v7043)) == 1) ? 0x1 : 0x0)) | (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))) << 0x6))
  t581 = zext<?>(v7244)
  t582 = extract<63:56>(v7363)
  t583 = extract<55:48>(v7363)
  t584 = extract<47:40>(v7363)
  t585 = extract<39:32>(v7363)
  t586 = extract<31:24>(v7363)
  t587 = extract<23:16>(v7363)
  t588 = extract<15:8>(v7363)
  t589 = extract<63:56>(v6069)
  t590 = extract<55:48>(v6069)
  t591 = extract<47:40>(v6069)
  t592 = extract<39:32>(v6069)
  t593 = extract<31:24>(v6069)
  t594 = extract<23:16>(v6069)
  t595 = extract<15:8>(v6069)
  t596 = extract<63:56>(v7387)
  t597 = extract<55:48>(v7387)
  t598 = extract<47:40>(v7387)
  t599 = extract<39:32>(v7387)
  t600 = extract<31:24>(v7387)
  t601 = extract<23:16>(v7387)
  t602 = extract<15:8>(v7387)
  t603 = extract<63:56>(v7400)
  t604 = extract<55:48>(v7400)
  t605 = extract<47:40>(v7400)
  t606 = extract<39:32>(v7400)
  t607 = extract<31:24>(v7400)
  t608 = extract<23:16>(v7400)
  t609 = extract<15:8>(v7400)
  t610 = extract<63:56>(v7413)
  t611 = extract<55:48>(v7413)
  t612 = extract<47:40>(v7413)
  t613 = extract<39:32>(v7413)
  t614 = extract<31:24>(v7413)
  t615 = extract<23:16>(v7413)
  t616 = extract<15:8>(v7413)
  t617 = extract<63:56>(v7426)
  t618 = extract<55:48>(v7426)
  t619 = extract<47:40>(v7426)
  t620 = extract<39:32>(v7426)
  t621 = extract<31:24>(v7426)
  t622 = extract<23:16>(v7426)
  t623 = extract<15:8>(v7426)
  t624 = extract<63:56>(v7314)
  t625 = extract<55:48>(v7314)
  t626 = extract<47:40>(v7314)
  t627 = extract<39:32>(v7314)
  t628 = extract<31:24>(v7314)
  t629 = extract<23:16>(v7314)
  t630 = extract<15:8>(v7314)
  t631 = extract<63:56>(v7479)
  t632 = extract<55:48>(v7479)
  t633 = extract<47:40>(v7479)
  t634 = extract<39:32>(v7479)
  t635 = extract<31:24>(v7479)
  t636 = extract<23:16>(v7479)
  t637 = extract<15:8>(v7479)
  t638 = extract<63:56>(v7514)
  t639 = extract<55:48>(v7514)
  t640 = extract<47:40>(v7514)
  t641 = extract<39:32>(v7514)
  t642 = extract<31:24>(v7514)
  t643 = extract<23:16>(v7514)
  t644 = extract<15:8>(v7514)
  t645 = extract<63:56>(v7579)
  t646 = extract<55:48>(v7579)
  t647 = extract<47:40>(v7579)
  t648 = extract<39:32>(v7579)
  t649 = extract<31:24>(v7579)
  t650 = extract<23:16>(v7579)
  t651 = extract<15:8>(v7579)
  t652 = extract<31:0>(v7641)
  t653 = ((((v5663 == 1) ? 0x1 : 0x0) & ((v5737 == 1) ? 0x1 : 0x0)) & ((v5589 == 1) ? 0x1 : 0x0))
  t654 = zext<?>(v7660)
  t655 = (v7661 & 0x1)
  t656 = (v7666 | 0x1)
  t657 = extract<63:56>(v7757)
  t658 = extract<55:48>(v7757)
  t659 = extract<47:40>(v7757)
  t660 = extract<39:32>(v7757)
  t661 = extract<31:24>(v7757)
  t662 = extract<23:16>(v7757)
  t663 = extract<15:8>(v7757)
  t664 = extract<63:56>(v7765)
  t665 = extract<55:48>(v7765)
  t666 = extract<47:40>(v7765)
  t667 = extract<39:32>(v7765)
  t668 = extract<31:24>(v7765)
  t669 = extract<23:16>(v7765)
  t670 = extract<15:8>(v7765)
  t671 = extract<63:56>(v7891)
  t672 = extract<55:48>(v7891)
  t673 = extract<47:40>(v7891)
  t674 = extract<39:32>(v7891)
  t675 = extract<31:24>(v7891)
  t676 = extract<23:16>(v7891)
  t677 = extract<15:8>(v7891)
  t678 = extract<63:56>(v7924)
  t679 = extract<55:48>(v7924)
  t680 = extract<47:40>(v7924)
  t681 = extract<39:32>(v7924)
  t682 = extract<31:24>(v7924)
  t683 = extract<23:16>(v7924)
  t684 = extract<15:8>(v7924)
  t685 = extract<63:56>(v7998)
  t686 = extract<55:48>(v7998)
  t687 = extract<47:40>(v7998)
  t688 = extract<39:32>(v7998)
  t689 = extract<31:24>(v7998)
  t690 = extract<23:16>(v7998)
  t691 = extract<15:8>(v7998)
  t692 = concat(v7785, v7786, v7787, v7788, v7789, v7790, v7791, v7792, v7774, v7775, v7776, v7777, v7778, v7779, v7780, v7781)
  t693 = extract<7:0>(v8232)
  t694 = (0x2 * extract<7:0>(v8232))
  t695 = (0x3 * extract<7:0>(v8232))
  t696 = (0x4 * extract<7:0>(v8232))
  t697 = (0x5 * extract<7:0>(v8232))
  t698 = (0x6 * extract<7:0>(v8232))
  t699 = (0x7 * extract<7:0>(v8232))
  t700 = (0x8 * extract<7:0>(v8232))
  t701 = (0x9 * extract<7:0>(v8232))
  t702 = (0xa * extract<7:0>(v8232))
  t703 = (0xb * extract<7:0>(v8232))
  t704 = (0xc * extract<7:0>(v8232))
  t705 = (0xd * extract<7:0>(v8232))
  t706 = (0xe * extract<7:0>(v8232))
  t707 = (0xf * extract<7:0>(v8232))
  t708 = (0x10 * extract<7:0>(v8232))
  t709 = (0x11 * extract<7:0>(v8232))
  t710 = (0x12 * extract<7:0>(v8232))
  t711 = (0x13 * extract<7:0>(v8232))
  t712 = (0x14 * extract<7:0>(v8232))
  t713 = (0x15 * extract<7:0>(v8232))
  t714 = (0x16 * extract<7:0>(v8232))
  t715 = (0x17 * extract<7:0>(v8232))
  t716 = (0x18 * extract<7:0>(v8232))
  t717 = (0x19 * extract<7:0>(v8232))
  t718 = (0x1a * extract<7:0>(v8232))
  t719 = (0x1b * extract<7:0>(v8232))
  t720 = (0x1c * extract<7:0>(v8232))
  t721 = (0x1d * extract<7:0>(v8232))
  t722 = (0x1e * extract<7:0>(v8232))
  t723 = (0x1f * extract<7:0>(v8232))
  t724 = (0x20 * extract<7:0>(v8232))
  t725 = (0x21 * extract<7:0>(v8232))
  t726 = (0x22 * extract<7:0>(v8232))
  t727 = (0x23 * extract<7:0>(v8232))
  t728 = (0x24 * extract<7:0>(v8232))
  t729 = (0x25 * extract<7:0>(v8232))
  t730 = (0x26 * extract<7:0>(v8232))
  t731 = (0x27 * extract<7:0>(v8232))
  t732 = (0x28 * extract<7:0>(v8232))
  t733 = (0x29 * extract<7:0>(v8232))
  t734 = (0x2a * extract<7:0>(v8232))
  t735 = (0x2b * extract<7:0>(v8232))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aad4cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dfd825: mov rbp, rsp
    rbp = v2770;

    // 0x140dfd82f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140dfd83a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140dfd843: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140dfd84c: mov r8, r12
    r8 = v2673;

    // 0x140dfd84f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140dfd857: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140dfd88f: mov rbx, rcx
    rbx = v2877;

    // 0x140dfd89c: mov rsi, r12
    rsi = v2883;

    // 0x140dfd8af: mov r15, qword ptr [r8 + 0x50]
    r15 = v2054;

    // 0x140dfd8b3: imul rdi, rcx
    rdi = v2903;

    // 0x140dfd8bd: mov rax, r8
    rax = v2831;

    // 0x140dfd8c7: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x140dfd8d2: mov r10, qword ptr [r8 + 0xc0]
    r10 = v2390;

    // 0x140dfd8d9: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x140dfd8e4: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x140dfd8f2: mov r14, qword ptr [r8 + 0x120]
    r14 = v2057;

    // 0x140dfd900: mov r9, qword ptr [r8 + 0x150]
    r9 = v2403;

    // 0x140dfd90b: mov r8, qword ptr [r8 + 0x158]
    r8 = v2059;

    // 0x140dfd92e: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x140dfd947: mov rax, r15
    rax = v2911;

    // 0x140dfd95e: mov rsi, r12
    rsi = v2883;

    // 0x140dfd971: imul rdi, rbx
    rdi = v3101;

    // 0x140dfd996: mov rsi, r12
    rsi = v2883;

    // 0x140dfd9a9: imul rdi, rbx
    rdi = v3163;

    // 0x140dfd9ce: mov rsi, r12
    rsi = v2883;

    // 0x140dfd9e1: imul rdi, rbx
    rdi = v3225;

    // 0x140dfda06: mov rsi, r12
    rsi = v2883;

    // 0x140dfda19: imul rdi, rbx
    rdi = v3287;

    // 0x140dfda72: imul rdi, rbx
    rdi = v3385;

    // 0x140dfda92: mov rsi, rcx
    rsi = v3429;

    // 0x140dfda95: sub rsi, r8
    rsi = t1;

    // 0x140dfda98: mov r14, r8
    r14 = v3013;

    // 0x140dfdad0: lea r9, [r8 + rax]
    r9 = t2;

    // 0x140dfdad4: sub r9, r10
    r9 = t3;

    // 0x140dfdad7: imul r9, rbx
    r9 = v3494;

    // 0x140dfdae5: sub r8, r9
    r8 = t4;

    // 0x140dfdaeb: add rdi, r9
    rdi = t5;

    // 0x140dfdaee: imul r8, r15
    r8 = v3533;

    // 0x140dfdaf2: add rdi, r8
    rdi = t6;

    // 0x140dfdb1b: imul rsi, rdx
    rsi = v3433;

    // 0x140dfdb1f: mov al, byte ptr [rsi + r14]
    rax = t7;

    // 0x140dfdb2a: imul r9, rbx
    r9 = v3588;

    // 0x140dfdb5a: mov rcx, rax
    rcx = v3660;

    // 0x140dfdb78: mov rsi, r10
    rsi = v2959;

    // 0x140dfdb82: imul rdi, rbx
    rdi = v3720;

    // 0x140dfdb86: mov r14, rbx
    r14 = v2879;

    // 0x140dfdbdf: mov r8, r12
    r8 = v2883;

    // 0x140dfdbf2: imul r9, rdx
    r9 = v3841;

    // 0x140dfdc1e: mov r8, r12
    r8 = v2883;

    // 0x140dfdc31: imul r9, rdx
    r9 = v3905;

    // 0x140dfdc5d: mov r8, r12
    r8 = v2883;

    // 0x140dfdc70: imul r9, rdx
    r9 = v3969;

    // 0x140dfdc87: mov rdx, r13
    rdx = v2833;

    // 0x140dfdc8a: mov rbx, r10
    rbx = v2959;

    // 0x140dfdcb0: imul r10, r14
    r10 = v4045;

    // 0x140dfdcb4: mov rax, qword ptr [rbp - 0x10]
    rax = v3506;

    // 0x140dfdcd1: imul r9, r15
    r9 = v4077;

    // 0x140dfdd25: imul rdi, r14
    rdi = v4168;

    // 0x140dfdd29: mov rcx, rsi
    rcx = v3712;

    // 0x140dfdd2f: add rcx, qword ptr [rbp - 0x80]
    rcx = t8;

    // 0x140dfdd33: sub rcx, rdi
    rcx = t9;

    // 0x140dfdd40: add r8, rcx
    r8 = t10;

    // 0x140dfdd50: imul r8, r15
    r8 = v4208;

    // 0x140dfdd54: add rdx, r8
    rdx = t11;

    // 0x140dfdd89: imul rcx, r14
    rcx = v4289;

    // 0x140dfddb7: imul rdx, r15
    rdx = v4328;

    // 0x140dfddf2: mov r9, rdx
    r9 = v4423;

    // 0x140dfddf5: add rax, rdi
    rax = v4405;

    // 0x140dfde02: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x140dfde06: mov rdi, r8
    rdi = v4443;

    // 0x140dfde09: xor rdi, rsi
    rdi = t12;

    // 0x140dfde0c: imul rdi, rsi
    rdi = t13;

    // 0x140dfde10: mov rcx, rdi
    rcx = v4454;

    // 0x140dfde13: shr rcx, 0x3c
    rcx = t14;

    // 0x140dfde17: mov rdx, rdi
    rdx = v4454;

    // 0x140dfde1a: shr rdx, 0x20
    rdx = t15;

    // 0x140dfde1e: shr rdx, cl
    rdx = t16;

    // 0x140dfde21: imul rax, r15
    rax = v4433;

    // 0x140dfde25: mov rbx, r15
    rbx = v3471;

    // 0x140dfde32: xor rdx, rdi
    rdx = t17;

    // 0x140dfde35: imul rdx, rsi
    rdx = t18;

    // 0x140dfde43: mov rdi, r8
    rdi = v4443;

    // 0x140dfde46: mov r15, r8
    r15 = v4443;

    // 0x140dfde49: xor rdi, rsi
    rdi = t19;

    // 0x140dfde4c: imul rdi, rsi
    rdi = t20;

    // 0x140dfde50: mov rcx, rdi
    rcx = v4532;

    // 0x140dfde53: shr rcx, 0x3c
    rcx = t21;

    // 0x140dfde57: mov rax, rdi
    rax = v4532;

    // 0x140dfde5a: shr rax, 0x20
    rax = t22;

    // 0x140dfde5e: shr rax, cl
    rax = t23;

    // 0x140dfde61: xor rax, rdi
    rax = t24;

    // 0x140dfde64: imul rax, rsi
    rax = t25;

    // 0x140dfde68: xor rdx, rax
    rdx = t26;

    // 0x140dfde75: mov r9, r15
    r9 = v4523;

    // 0x140dfde78: xor r9, r8
    r9 = t27;

    // 0x140dfde7b: imul r9, r8
    r9 = t28;

    // 0x140dfde7f: mov rcx, r9
    rcx = v4590;

    // 0x140dfde82: shr rcx, 0x3c
    rcx = t29;

    // 0x140dfde86: mov rdi, r9
    rdi = v4590;

    // 0x140dfde89: shr rdi, 0x20
    rdi = t30;

    // 0x140dfde8d: shr rdi, cl
    rdi = t31;

    // 0x140dfde9a: add rsi, rdx
    rsi = t32;

    // 0x140dfde9d: xor rdi, r9
    rdi = t33;

    // 0x140dfdea0: imul rdi, r8
    rdi = t34;

    // 0x140dfdea4: xor rdi, rax
    rdi = t35;

    // 0x140dfdeb1: mov r8, r15
    r8 = v4523;

    // 0x140dfdeb4: xor r8, rdx
    r8 = t36;

    // 0x140dfdeb7: imul r8, rdx
    r8 = t37;

    // 0x140dfdebb: mov rcx, r8
    rcx = v4658;

    // 0x140dfdebe: shr rcx, 0x3c
    rcx = t38;

    // 0x140dfdec2: mov r9, r8
    r9 = v4658;

    // 0x140dfdec5: shr r9, 0x20
    r9 = t39;

    // 0x140dfdec9: shr r9, cl
    r9 = t40;

    // 0x140dfded6: xor rcx, rdi
    rcx = t41;

    // 0x140dfded9: xor r9, r8
    r9 = t42;

    // 0x140dfdedc: imul r9, rdx
    r9 = t43;

    // 0x140dfdee0: xor r9, rax
    r9 = t44;

    // 0x140dfdeed: xor rdi, r9
    rdi = t45;

    // 0x140dfdef0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3660;

    // 0x140dfdf07: or rdi, rcx
    rdi = t46;

    // 0x140dfdf0a: sete dl
    rdx = t47;

    // 0x140dfdf17: mov r8, r15
    r8 = v4523;

    // 0x140dfdf1a: xor r8, rdi
    r8 = t48;

    // 0x140dfdf1d: imul r8, rdi
    r8 = t49;

    // 0x140dfdf21: mov rcx, r8
    rcx = v4790;

    // 0x140dfdf24: shr rcx, 0x3c
    rcx = t50;

    // 0x140dfdf28: mov r9, r8
    r9 = v4790;

    // 0x140dfdf2b: shr r9, 0x20
    r9 = t51;

    // 0x140dfdf2f: shr r9, cl
    r9 = t52;

    // 0x140dfdf32: xor r9, r8
    r9 = t53;

    // 0x140dfdf35: imul r9, rdi
    r9 = t54;

    // 0x140dfdf39: xor r9, rax
    r9 = t55;

    // 0x140dfdf4b: sete cl
    rcx = t56;

    // 0x140dfdf4e: mov r9, rcx
    r9 = v4854;

    // 0x140dfdf5b: mov r15, qword ptr [rbp - 0x20]
    r15 = v4119;

    // 0x140dfdf5f: mov rdi, r15
    rdi = v4860;

    // 0x140dfdf69: mov rcx, rdi
    rcx = v4871;

    // 0x140dfdf70: mov r8, rdi
    r8 = v4871;

    // 0x140dfdf7a: and r9d, edx
    r9 = t57;

    // 0x140dfdf95: mov rdi, r15
    rdi = v4860;

    // 0x140dfdf9f: mov rcx, rdi
    rcx = v4941;

    // 0x140dfdfa6: mov rax, rdi
    rax = v4941;

    // 0x140dfdfb7: imul rsi, r9
    rsi = t58;

    // 0x140dfdfda: sub rdi, rsi
    rdi = t59;

    // 0x140dfdfdd: imul rdi, rcx
    rdi = v5029;

    // 0x140dfe00a: mov r8, r15
    r8 = v4860;

    // 0x140dfe00d: mov r12, r15
    r12 = v4860;

    // 0x140dfe017: mov rcx, r8
    rcx = v5087;

    // 0x140dfe01e: mov r9, r8
    r9 = v5087;

    // 0x140dfe04b: mov r15, rcx
    r15 = v5161;

    // 0x140dfe05f: mov r8, r12
    r8 = v5078;

    // 0x140dfe069: mov rcx, r8
    rcx = v5187;

    // 0x140dfe070: mov r9, r8
    r9 = v5187;

    // 0x140dfe0b6: mov r9, r12
    r9 = v5078;

    // 0x140dfe0c0: mov rcx, r9
    rcx = v5299;

    // 0x140dfe0c7: mov r10, r9
    r10 = v5299;

    // 0x140dfe0ce: shr r10, cl
    r10 = v5314;

    // 0x140dfe0e2: add rdi, rsi
    rdi = t60;

    // 0x140dfe0e5: mov rax, r10
    rax = v5339;

    // 0x140dfe0e8: sub rax, rdi
    rax = t61;

    // 0x140dfe0f5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2946;

    // 0x140dfe0f9: mov r10, r12
    r10 = v5377;

    // 0x140dfe0fc: xor r10, r9
    r10 = t62;

    // 0x140dfe0ff: imul r10, r9
    r10 = t63;

    // 0x140dfe103: mov rcx, r10
    rcx = v5388;

    // 0x140dfe106: shr rcx, 0x3c
    rcx = t64;

    // 0x140dfe10a: mov rsi, r10
    rsi = v5388;

    // 0x140dfe10d: shr rsi, 0x20
    rsi = t65;

    // 0x140dfe111: shr rsi, cl
    rsi = t66;

    // 0x140dfe11e: add r8, rax
    r8 = t67;

    // 0x140dfe121: xor rsi, r10
    rsi = t68;

    // 0x140dfe124: imul rsi, r9
    rsi = t69;

    // 0x140dfe132: mov r10, r12
    r10 = v5377;

    // 0x140dfe135: xor r10, r9
    r10 = t70;

    // 0x140dfe138: imul r10, r9
    r10 = t71;

    // 0x140dfe13c: mov rcx, r10
    rcx = v5449;

    // 0x140dfe13f: shr rcx, 0x3c
    rcx = t72;

    // 0x140dfe143: mov rax, r10
    rax = v5449;

    // 0x140dfe146: shr rax, 0x20
    rax = t73;

    // 0x140dfe14a: shr rax, cl
    rax = t74;

    // 0x140dfe14d: xor rax, r10
    rax = t75;

    // 0x140dfe150: imul rax, r9
    rax = t76;

    // 0x140dfe166: mov r10, rbx
    r10 = v4487;

    // 0x140dfe173: lea rdx, [rdi + r8]
    rdx = v5357;

    // 0x140dfe177: neg rdx
    rdx = t77;

    // 0x140dfe184: lea rbx, [r9 + rdx]
    rbx = t78;

    // 0x140dfe188: add rbx, 0x75f28
    rbx = t79;

    // 0x140dfe196: imul rbx, rcx
    rbx = v5549;

    // 0x140dfe19a: xor rsi, rax
    rsi = t80;

    // 0x140dfe1aa: sete r11b
    r11 = t81;

    // 0x140dfe1bc: mov rsi, r12
    rsi = v5377;

    // 0x140dfe1bf: xor rsi, rdx
    rsi = t82;

    // 0x140dfe1c2: imul rsi, rdx
    rsi = t83;

    // 0x140dfe1c6: mov rcx, rsi
    rcx = v5608;

    // 0x140dfe1c9: shr rcx, 0x3c
    rcx = t84;

    // 0x140dfe1cd: mov r9, rsi
    r9 = v5608;

    // 0x140dfe1d0: shr r9, 0x20
    r9 = t85;

    // 0x140dfe1d4: shr r9, cl
    r9 = t86;

    // 0x140dfe1d7: xor r9, rsi
    r9 = t87;

    // 0x140dfe1da: imul r9, rdx
    r9 = t88;

    // 0x140dfe1de: xor r9, rax
    r9 = t89;

    // 0x140dfe1ee: sete r13b
    r13 = t90;

    // 0x140dfe200: mov rsi, r12
    rsi = v5377;

    // 0x140dfe203: xor rsi, rdx
    rsi = t91;

    // 0x140dfe206: imul rsi, rdx
    rsi = t92;

    // 0x140dfe20a: mov rcx, rsi
    rcx = v5682;

    // 0x140dfe20d: shr rcx, 0x3c
    rcx = t93;

    // 0x140dfe211: mov r9, rsi
    r9 = v5682;

    // 0x140dfe214: shr r9, 0x20
    r9 = t94;

    // 0x140dfe218: shr r9, cl
    r9 = t95;

    // 0x140dfe21b: xor r9, rsi
    r9 = t96;

    // 0x140dfe21e: imul r9, rdx
    r9 = t97;

    // 0x140dfe222: xor r9, rax
    r9 = t98;

    // 0x140dfe232: sete r9b
    r9 = t99;

    // 0x140dfe244: xor r12, rdx
    r12 = t100;

    // 0x140dfe247: imul r12, rdx
    r12 = t101;

    // 0x140dfe24b: mov rcx, r12
    rcx = v5754;

    // 0x140dfe24e: shr rcx, 0x3c
    rcx = t102;

    // 0x140dfe252: mov r14, r12
    r14 = v5754;

    // 0x140dfe255: shr r14, 0x20
    r14 = t103;

    // 0x140dfe259: shr r14, cl
    r14 = t104;

    // 0x140dfe25c: xor r14, r12
    r14 = t105;

    // 0x140dfe25f: imul r14, rdx
    r14 = t106;

    // 0x140dfe263: xor r14, rax
    r14 = t107;

    // 0x140dfe26d: mov rcx, r14
    rcx = v5794;

    // 0x140dfe270: sub rcx, rdi
    rcx = t108;

    // 0x140dfe273: sub rcx, r8
    rcx = v5814;

    // 0x140dfe276: sub rcx, rbx
    rcx = t109;

    // 0x140dfe283: add rax, rcx
    rax = t110;

    // 0x140dfe286: add rdi, qword ptr [rbp - 0x88]
    rdi = t111;

    // 0x140dfe28d: add rdi, r8
    rdi = v5848;

    // 0x140dfe290: add rdi, rbx
    rdi = t112;

    // 0x140dfe29d: add rcx, rdi
    rcx = t113;

    // 0x140dfe2a0: mov rsi, rcx
    rsi = v5874;

    // 0x140dfe2a3: mov ecx, r13d
    rcx = t114;

    // 0x140dfe2a6: and cl, r11b
    rcx = t115;

    // 0x140dfe2a9: and cl, r9b
    rcx = t116;

    // 0x140dfe2ac: movzx r12d, cl
    r12 = t117;

    // 0x140dfe2b0: and r12d, r10d
    r12 = t118;

    // 0x140dfe2b3: imul rax, r12
    rax = t119;

    // 0x140dfe2b7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2835;

    // 0x140dfe2c3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4119;

    // 0x140dfe2ca: add rsi, rax
    rsi = t120;

    // 0x140dfe2d4: mov r14, qword ptr [rbp - 0x60]
    r14 = v2805;

    // 0x140dfe2d8: mov r11, r14
    r11 = v5964;

    // 0x140dfe2db: sub r11, rdx
    r11 = t121;

    // 0x140dfe2de: or r15, qword ptr [rbp - 0x10]
    r15 = v5009;

    // 0x140dfe2e9: imul r15, r11
    r15 = v5968;

    // 0x140dfe2fd: sub rcx, r15
    rcx = t122;

    // 0x140dfe30a: add rsi, rcx
    rsi = t123;

    // 0x140dfe30d: lea rcx, [r15 + rdx]
    rcx = t124;

    // 0x140dfe311: sub r11, r15
    r11 = t125;

    // 0x140dfe314: mov r15, qword ptr [rbp - 0x50]
    r15 = v5557;

    // 0x140dfe318: imul rsi, r15
    rsi = v6025;

    // 0x140dfe31c: add rcx, rsi
    rcx = t126;

    // 0x140dfe31f: sub r11, rsi
    r11 = t127;

    // 0x140dfe322: imul r11, r12
    r11 = t128;

    // 0x140dfe326: add r11, rcx
    r11 = t129;

    // 0x140dfe32e: mov r13, qword ptr [rbp - 0x70]
    r13 = v3041;

    // 0x140dfe332: mov esi, r13d
    rsi = t130;

    // 0x140dfe335: and esi, ebx
    rsi = t131;

    // 0x140dfe33c: mov eax, r13d
    rax = t132;

    // 0x140dfe33f: and eax, edi
    rax = t133;

    // 0x140dfe341: add eax, eax
    rax = t134;

    // 0x140dfe343: add edi, r13d
    rdi = t135;

    // 0x140dfe346: and edi, ebx
    rdi = t136;

    // 0x140dfe348: neg eax
    rax = t137;

    // 0x140dfe34a: lea edx, [rax + r13]
    rdx = t138;

    // 0x140dfe34e: add edx, 0x10311b
    rdx = t139;

    // 0x140dfe354: and edx, ebx
    rdx = t140;

    // 0x140dfe356: mov rcx, r13
    rcx = v6079;

    // 0x140dfe359: shr rcx, 0x16
    rcx = t141;

    // 0x140dfe35d: mov r10d, ecx
    r10 = t142;

    // 0x140dfe360: and r10d, ebx
    r10 = t143;

    // 0x140dfe365: mov eax, ecx
    rax = t144;

    // 0x140dfe367: adc eax, 0x359cda
    rax = t145;

    // 0x140dfe36c: add ecx, ecx
    rcx = t146;

    // 0x140dfe36e: and ecx, 0x2b39b4
    rcx = t147;

    // 0x140dfe379: seta r8b
    r8 = t148;

    // 0x140dfe37d: mov r9d, eax
    r9 = t145;

    // 0x140dfe380: and r9d, ebx
    r9 = t149;

    // 0x140dfe383: sub eax, ecx
    rax = t150;

    // 0x140dfe385: sub eax, r8d
    rax = t151;

    // 0x140dfe388: and ebx, eax
    rbx = t152;

    // 0x140dfe38a: shl rax, 0x16
    rax = t153;

    // 0x140dfe38e: or rdx, rax
    rdx = t154;

    // 0x140dfe391: mov eax, r14d
    rax = t155;

    // 0x140dfe394: and eax, 0x7ff
    rax = t156;

    // 0x140dfe399: shl eax, 6
    rax = t157;

    // 0x140dfe39c: shl r14d, 6
    r14 = t158;

    // 0x140dfe3a0: and r14d, 0x3e0000
    r14 = t159;

    // 0x140dfe3a7: or r14d, eax
    r14 = t160;

    // 0x140dfe3aa: mov rax, r13
    rax = v6079;

    // 0x140dfe3ad: shr rax, 0x2c
    rax = t161;

    // 0x140dfe3b1: lea edi, [rax + r14]
    rdi = t162;

    // 0x140dfe3b5: and r14d, eax
    r14 = t163;

    // 0x140dfe3b8: sub edi, r14d
    rdi = t164;

    // 0x140dfe3bb: mov eax, r10d
    rax = t143;

    // 0x140dfe3be: shr eax, 0x15
    rax = t165;

    // 0x140dfe3c1: lea esi, [rax + rdi*2]
    rsi = t166;

    // 0x140dfe3c4: and esi, 0xfe0f1
    rsi = t167;

    // 0x140dfe3ca: or ecx, r8d
    rcx = t168;

    // 0x140dfe3cd: neg ecx
    rcx = t169;

    // 0x140dfe3d7: sete al
    rax = t170;

    // 0x140dfe3da: and eax, r8d
    rax = t171;

    // 0x140dfe3e2: seta cl
    rcx = t172;

    // 0x140dfe3e5: or ecx, eax
    rcx = t173;

    // 0x140dfe3e7: add ecx, esi
    rcx = t174;

    // 0x140dfe3ec: mov esi, edi
    rsi = t164;

    // 0x140dfe3ee: adc esi, 0
    rsi = t175;

    // 0x140dfe3f1: sub esi, ecx
    rsi = t176;

    // 0x140dfe3f3: add esi, 0xff078
    rsi = t177;

    // 0x140dfe3f9: shl rsi, 0x2c
    rsi = t178;

    // 0x140dfe407: and rdx, rax
    rdx = t179;

    // 0x140dfe40a: or rdx, rsi
    rdx = t180;

    // 0x140dfe40d: mov r10, qword ptr [rbp - 0x30]
    r10 = v2818;

    // 0x140dfe411: sub r10, rdx
    r10 = t181;

    // 0x140dfe414: mov r14, qword ptr [rbp - 0x90]
    r14 = v5976;

    // 0x140dfe41b: mov rcx, r14
    rcx = v6522;

    // 0x140dfe41e: imul rcx, r10
    rcx = v6514;

    // 0x140dfe42c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2835;

    // 0x140dfe433: sub rsi, rdx
    rsi = t182;

    // 0x140dfe436: sub rsi, rcx
    rsi = t183;

    // 0x140dfe443: add r8, rsi
    r8 = t184;

    // 0x140dfe446: add rdx, rcx
    rdx = t185;

    // 0x140dfe449: mov r9, r10
    r9 = v6514;

    // 0x140dfe44f: imul r8, r15
    r8 = v6559;

    // 0x140dfe453: add rdx, r8
    rdx = t186;

    // 0x140dfe456: sub r9, r8
    r9 = t187;

    // 0x140dfe459: imul r9, r12
    r9 = t188;

    // 0x140dfe45d: add r9, rdx
    r9 = t189;

    // 0x140dfe464: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3358;

    // 0x140dfe46b: add rcx, qword ptr [rbp - 0x108]
    rcx = t190;

    // 0x140dfe472: sub rcx, qword ptr [rbp - 0x68]
    rcx = t191;

    // 0x140dfe476: mov rdx, rcx
    rdx = v6638;

    // 0x140dfe479: mov rcx, r12
    rcx = v5906;

    // 0x140dfe483: or rcx, r15
    rcx = t192;

    // 0x140dfe486: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5009;

    // 0x140dfe48a: or rsi, rcx
    rsi = t193;

    // 0x140dfe48d: or rsi, qword ptr [rbp - 0x58]
    rsi = v6670;

    // 0x140dfe491: imul rsi, rdx
    rsi = t194;

    // 0x140dfe495: add rsi, qword ptr [rbp - 0x78]
    rsi = t195;

    // 0x140dfe49d: shl rdi, 0x2c
    rdi = t196;

    // 0x140dfe4a1: and r13, rax
    r13 = t197;

    // 0x140dfe4a4: or r13, rdi
    r13 = t198;

    // 0x140dfe4a7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4119;

    // 0x140dfe4ab: mov rsi, rdi
    rsi = v6728;

    // 0x140dfe4ae: sub rsi, r13
    rsi = t199;

    // 0x140dfe4b1: imul rsi, r14
    rsi = v6732;

    // 0x140dfe4b5: mov r10, qword ptr [rbp - 0x18]
    r10 = v2946;

    // 0x140dfe4b9: sub r10, r13
    r10 = t200;

    // 0x140dfe4bc: sub r10, rsi
    r10 = t201;

    // 0x140dfe4bf: imul r10, rcx
    r10 = t202;

    // 0x140dfe4c3: add r10, rsi
    r10 = t203;

    // 0x140dfe4c6: add r10, r13
    r10 = t204;

    // 0x140dfe4cd: mov rdx, rdi
    rdx = v6728;

    // 0x140dfe4e0: mov rsi, rdi
    rsi = v6728;

    // 0x140dfe4ed: mov r10, qword ptr [rbp - 0x38]
    r10 = v2961;

    // 0x140dfe4f1: sub r10, rsi
    r10 = t205;

    // 0x140dfe4f4: mov rdi, rsi
    rdi = v6851;

    // 0x140dfe4f7: mov rax, r14
    rax = v6522;

    // 0x140dfe4fa: imul rax, r10
    rax = v6860;

    // 0x140dfe508: mov r13, rbx
    r13 = v6532;

    // 0x140dfe511: sub rdx, rax
    rdx = t206;

    // 0x140dfe51e: add rsi, rdx
    rsi = t207;

    // 0x140dfe521: lea rdx, [rax + rdi]
    rdx = t208;

    // 0x140dfe525: sub r10, rax
    r10 = t209;

    // 0x140dfe528: imul rsi, r15
    rsi = v6905;

    // 0x140dfe52c: add rdx, rsi
    rdx = t210;

    // 0x140dfe52f: mov rax, r10
    rax = v6915;

    // 0x140dfe532: sub rax, rsi
    rax = t211;

    // 0x140dfe535: imul rax, r12
    rax = t212;

    // 0x140dfe539: add rax, rdx
    rax = t213;

    // 0x140dfe54d: mov r10, qword ptr [rbp - 0x138]
    r10 = v2987;

    // 0x140dfe557: mov r12, qword ptr [rbp - 0x118]
    r12 = v3611;

    // 0x140dfe55e: mov edx, r12d
    rdx = t214;

    // 0x140dfe561: setns sil
    rsi = t215;

    // 0x140dfe565: or dl, sil
    rdx = t216;

    // 0x140dfe568: lea edi, [r12 + rsi]
    rdi = t217;

    // 0x140dfe56c: mov ebx, edi
    rbx = t217;

    // 0x140dfe56e: sub dil, dl
    rdi = t218;

    // 0x140dfe571: and bl, 7
    rbx = t219;

    // 0x140dfe577: seta sil
    rsi = t220;

    // 0x140dfe57b: and dil, 7
    rdi = t221;

    // 0x140dfe582: seta bl
    rbx = t222;

    // 0x140dfe585: mov edx, esi
    rdx = t223;

    // 0x140dfe587: sub dl, bl
    rdx = t224;

    // 0x140dfe589: mov r8d, edx
    r8 = t225;

    // 0x140dfe58c: shl dl, 3
    rdx = t226;

    // 0x140dfe58f: or dl, dil
    rdx = t227;

    // 0x140dfe592: and r8b, 7
    r8 = t228;

    // 0x140dfe596: shr r12b, 3
    r12 = t229;

    // 0x140dfe59a: lea edi, [rsi + r12]
    rdi = t230;

    // 0x140dfe59e: and dil, 7
    rdi = t231;

    // 0x140dfe5a2: sete r9b
    r9 = t232;

    // 0x140dfe5a6: and r9b, sil
    r9 = t233;

    // 0x140dfe5ac: seta sil
    rsi = t234;

    // 0x140dfe5ba: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4367;

    // 0x140dfe5c1: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4489;

    // 0x140dfe5cc: mov rdi, r12
    rdi = v7082;

    // 0x140dfe5cf: add dil, bl
    rdi = t235;

    // 0x140dfe5d2: neg dil
    rdi = t236;

    // 0x140dfe5d9: sete dil
    rdi = t237;

    // 0x140dfe5dd: and dil, bl
    rdi = t238;

    // 0x140dfe5e0: or dil, sil
    rdi = t239;

    // 0x140dfe5e3: sub r9b, dil
    r9 = t240;

    // 0x140dfe5e6: shl r9b, 6
    r9 = t241;

    // 0x140dfe5ea: and dl, 0x3f
    rdx = t242;

    // 0x140dfe5ed: or dl, r9b
    rdx = t243;

    // 0x140dfe5f0: mov r8, qword ptr [rbp - 0x178]
    r8 = v2974;

    // 0x140dfe5f7: mov rdi, r8
    rdi = v7205;

    // 0x140dfe60b: mov r9, qword ptr [rbp - 0x68]
    r9 = v2833;

    // 0x140dfe612: add rdi, rsi
    rdi = v7220;

    // 0x140dfe618: movzx edx, dl
    rdx = t244;

    // 0x140dfe61b: add rdi, rdx
    rdi = t245;

    // 0x140dfe61e: add rsi, r8
    rsi = v7220;

    // 0x140dfe627: imul rdi, r14
    rdi = v7248;

    // 0x140dfe62b: sub rsi, rdi
    rsi = t246;

    // 0x140dfe62e: add rax, rdi
    rax = t247;

    // 0x140dfe63b: add rdx, rax
    rdx = t248;

    // 0x140dfe63e: imul rsi, rcx
    rsi = t249;

    // 0x140dfe642: add rdx, rsi
    rdx = t250;

    // 0x140dfe645: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5259;

    // 0x140dfe658: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3935;

    // 0x140dfe65f: sub r10, rdi
    r10 = t251;

    // 0x140dfe662: mov bl, byte ptr [rbp - 1]
    rbx = t252;

    // 0x140dfe66e: mov r12, qword ptr [rbp - 0x158]
    r12 = v2831;

    // 0x140dfe675: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5945;

    // 0x140dfe685: mov r8, qword ptr [rbp - 0x30]
    r8 = v6609;

    // 0x140dfe68e: mov r8, qword ptr [rbp - 0x10]
    r8 = v6688;

    // 0x140dfe697: mov r8, qword ptr [rbp - 0x18]
    r8 = v6774;

    // 0x140dfe6a3: mov r8, qword ptr [rbp - 0x38]
    r8 = v6949;

    // 0x140dfe6b7: setne dl
    rdx = t253;

    // 0x140dfe6ba: or dl, bl
    rdx = t253;

    // 0x140dfe6bc: and dl, al
    rdx = t254;

    // 0x140dfe6c1: or rax, rcx
    rax = v6661;

    // 0x140dfe6c4: imul r10, rax
    r10 = t255;

    // 0x140dfe6c8: add r10, rdi
    r10 = t256;

    // 0x140dfe6d3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3000;

    // 0x140dfe6d7: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3871;

    // 0x140dfe6de: sub rdx, rsi
    rdx = t257;

    // 0x140dfe6e1: imul rdx, rax
    rdx = t258;

    // 0x140dfe6e5: add rdx, rsi
    rdx = t259;

    // 0x140dfe6f0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4744;

    // 0x140dfe6f7: imul rdx, r14
    rdx = v7533;

    // 0x140dfe6fb: mov r9, qword ptr [rbp - 0x160]
    r9 = v3013;

    // 0x140dfe702: mov rax, qword ptr [rbp - 0x28]
    rax = v4725;

    // 0x140dfe706: add rax, r9
    rax = t260;

    // 0x140dfe709: sub rax, rdx
    rax = t261;

    // 0x140dfe70c: imul rax, rcx
    rax = t262;

    // 0x140dfe717: add rdx, rax
    rdx = t263;

    // 0x140dfe71a: mov rsi, rdx
    rsi = v7571;

    // 0x140dfe71d: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3028;

    // 0x140dfe735: mov r8, qword ptr [rbp - 0x188]
    r8 = v3015;

    // 0x140dfe757: mov al, byte ptr [rbp - 3]
    rax = t264;

    // 0x140dfe75a: and al, byte ptr [rbp - 2]
    rax = t265;

    // 0x140dfe75d: and al, byte ptr [rbp - 4]
    rax = t266;

    // 0x140dfe760: mov edx, eax
    rdx = t267;

    // 0x140dfe768: movzx edx, dl
    rdx = t268;

    // 0x140dfe76b: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4487;

    // 0x140dfe772: and edx, esi
    rdx = t269;

    // 0x140dfe776: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3726;

    // 0x140dfe781: or edx, eax
    rdx = t270;

    // 0x140dfe78f: mov rax, qword ptr [rbp - 0xd8]
    rax = v5161;

    // 0x140dfe798: or eax, edx
    rax = t270;

    // 0x140dfe79a: mov rsi, rax
    rsi = v7732;

    // 0x140dfe79d: mul rcx
    rax = t271;
    rdx = t272;

    // 0x140dfe7a0: imul r8, rsi
    r8 = t273;

    // 0x140dfe7a4: or rdx, r8
    rdx = t274;

    // 0x140dfe7a7: add rax, qword ptr [rbp - 0x168]
    rax = t275;

    // 0x140dfe7ae: adc rdx, qword ptr [rbp - 0x170]
    rdx = t276;

    // 0x140dfe7c5: mov r10, qword ptr [rbp - 0x100]
    r10 = v4901;

    // 0x140dfe7cc: mov rax, r10
    rax = v7795;

    // 0x140dfe7d9: imul r10, rcx
    r10 = t277;

    // 0x140dfe7dd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3041;

    // 0x140dfe7e1: mov r8, qword ptr [rbp - 0x128]
    r8 = v4257;

    // 0x140dfe7e8: sub rdi, r8
    rdi = v7805;

    // 0x140dfe7f5: add rcx, r10
    rcx = t278;

    // 0x140dfe7f8: imul rcx, r14
    rcx = v7819;

    // 0x140dfe7fc: imul r14, rdi
    r14 = v7809;

    // 0x140dfe800: mov rsi, r9
    rsi = v7539;

    // 0x140dfe803: sub rsi, r8
    rsi = v7835;

    // 0x140dfe806: sub rsi, r14
    rsi = t279;

    // 0x140dfe809: sub rdi, r14
    rdi = t280;

    // 0x140dfe80c: lea rdx, [r14 + r8]
    rdx = v7831;

    // 0x140dfe810: mov r11, qword ptr [rbp - 0x50]
    r11 = v5557;

    // 0x140dfe814: imul rsi, r11
    rsi = v7845;

    // 0x140dfe818: add rdx, rsi
    rdx = t281;

    // 0x140dfe81b: sub rdi, rsi
    rdi = t282;

    // 0x140dfe81e: mov r9, qword ptr [rbp - 0x98]
    r9 = v5906;

    // 0x140dfe825: imul rdi, r9
    rdi = t283;

    // 0x140dfe829: add rdi, rdx
    rdi = t284;

    // 0x140dfe83e: sub rdx, r8
    rdx = v7910;

    // 0x140dfe841: imul rdx, r9
    rdx = t285;

    // 0x140dfe845: add rdx, r8
    rdx = v7920;

    // 0x140dfe85d: mov r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x140dfe864: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5794;

    // 0x140dfe86b: add rsi, r8
    rsi = t286;

    // 0x140dfe86e: sub rsi, rdx
    rsi = t287;

    // 0x140dfe871: mov rdi, rsi
    rdi = v7964;

    // 0x140dfe87e: add rsi, rdi
    rsi = t288;

    // 0x140dfe88e: imul rsi, r9
    rsi = t289;

    // 0x140dfe892: add rdi, rsi
    rdi = t290;

    // 0x140dfe8b3: mov rdi, r8
    rdi = v7952;

    // 0x140dfe8b6: mov r8, qword ptr [rbp - 0x148]
    r8 = v4008;

    // 0x140dfe8cd: add rsi, rdx
    rsi = v8045;

    // 0x140dfe8e2: imul rax, rdx
    rax = t291;

    // 0x140dfe8e6: mov rsi, r10
    rsi = v7801;

    // 0x140dfe8e9: sub rsi, rcx
    rsi = t292;

    // 0x140dfe8ec: add rdx, rsi
    rdx = t293;

    // 0x140dfe8ef: imul rdx, r11
    rdx = v8088;

    // 0x140dfe8f3: sub rsi, rdx
    rsi = t294;

    // 0x140dfe8f6: mov rdi, rsi
    rdi = v8100;

    // 0x140dfe903: add rsi, rdi
    rsi = t295;

    // 0x140dfe906: imul rsi, r9
    rsi = t296;

    // 0x140dfe90a: add rax, r8
    rax = t297;

    // 0x140dfe90d: add rax, rcx
    rax = t298;

    // 0x140dfe910: add rax, rdx
    rax = t299;

    // 0x140dfe913: add rax, rsi
    rax = t300;

    // 0x140dfe916: add rax, r15
    rax = t301;

    // 0x140dfe923: add rcx, rax
    rcx = t302;

    // 0x140dfe92d: pop rbp
    rbp = v2057;

    // 0x14041f7ca: mov rsp, r12
    rsp = v7361;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6069;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7387;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7400;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7413;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7314;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7479;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7514;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7579;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t303;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7891;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041f7da: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1404200f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aad4e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aad4f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dfd824: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dfd833: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x66;
    *(uint8_t*)0x7fff001fedae = 0x72;
    *(uint8_t*)0x7fff001fedad = 0x11;
    *(uint8_t*)0x7fff001fedac = 0xc4;
    *(uint8_t*)0x7fff001fedab = 0x3f;
    *(uint8_t*)0x7fff001fedaa = 0x4;
    *(uint8_t*)0x7fff001feda9 = 0x53;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x140dfd83f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t388;
    *(uint8_t*)0x7fff001fedd6 = t389;
    *(uint8_t*)0x7fff001fedd5 = t390;
    *(uint8_t*)0x7fff001fedd4 = t391;
    *(uint8_t*)0x7fff001fedd3 = t392;
    *(uint8_t*)0x7fff001fedd2 = t393;
    *(uint8_t*)0x7fff001fedd1 = t394;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140dfd848: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t395;
    *(uint8_t*)0x7fff001fee06 = t396;
    *(uint8_t*)0x7fff001fee05 = t397;
    *(uint8_t*)0x7fff001fee04 = t398;
    *(uint8_t*)0x7fff001fee03 = t399;
    *(uint8_t*)0x7fff001fee02 = t400;
    *(uint8_t*)0x7fff001fee01 = t401;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x140dfd876: cmp r11, rax
    *(bytes<0>*)<sym> = 0xabb43c979a477d69;

    // 0x140dfd879: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140dfd889: cmp r11, rax
    *(bytes<0>*)<sym> = 0xabb43c979a477d6a;

    // 0x140dfd8c0: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x140dfd8ce: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t402;
    *(uint8_t*)0x7fff001fee1e = t403;
    *(uint8_t*)0x7fff001fee1d = t404;
    *(uint8_t*)0x7fff001fee1c = t405;
    *(uint8_t*)0x7fff001fee1b = t406;
    *(uint8_t*)0x7fff001fee1a = t407;
    *(uint8_t*)0x7fff001fee19 = t408;
    *(uint64_t*)0x7fff001fee18 = v2946;

    // 0x140dfd8e0: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t409;
    *(uint8_t*)0x7fff001fedfe = t410;
    *(uint8_t*)0x7fff001fedfd = t411;
    *(uint8_t*)0x7fff001fedfc = t412;
    *(uint8_t*)0x7fff001fedfb = t413;
    *(uint8_t*)0x7fff001fedfa = t414;
    *(uint8_t*)0x7fff001fedf9 = t415;
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x140dfd8eb: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2974;

    // 0x140dfd8f9: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t416;
    *(uint8_t*)0x7fff001fecfe = t417;
    *(uint8_t*)0x7fff001fecfd = t418;
    *(uint8_t*)0x7fff001fecfc = t419;
    *(uint8_t*)0x7fff001fecfb = t420;
    *(uint8_t*)0x7fff001fecfa = t421;
    *(uint8_t*)0x7fff001fecf9 = t422;
    *(uint64_t*)0x7fff001fecf8 = v2987;

    // 0x140dfd907: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t423;
    *(uint8_t*)0x7fff001fedb6 = t424;
    *(uint8_t*)0x7fff001fedb5 = t425;
    *(uint8_t*)0x7fff001fedb4 = t426;
    *(uint8_t*)0x7fff001fedb3 = t427;
    *(uint8_t*)0x7fff001fedb2 = t428;
    *(uint8_t*)0x7fff001fedb1 = t429;
    *(uint64_t*)0x7fff001fedb0 = v3000;

    // 0x140dfd919: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3015;

    // 0x140dfd927: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3028;

    // 0x140dfd935: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t430;
    *(uint8_t*)0x7fff001fedc6 = t431;
    *(uint8_t*)0x7fff001fedc5 = t432;
    *(uint8_t*)0x7fff001fedc4 = t433;
    *(uint8_t*)0x7fff001fedc3 = t434;
    *(uint8_t*)0x7fff001fedc2 = t435;
    *(uint8_t*)0x7fff001fedc1 = t436;
    *(uint64_t*)0x7fff001fedc0 = v3041;

    // 0x140dfd943: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7fff001fec97 = t437;
    *(uint8_t*)0x7fff001fec96 = t438;
    *(uint8_t*)0x7fff001fec95 = t439;
    *(uint8_t*)0x7fff001fec94 = t440;
    *(uint8_t*)0x7fff001fec93 = t441;
    *(uint8_t*)0x7fff001fec92 = t442;
    *(uint8_t*)0x7fff001fec91 = t443;
    *(uint64_t*)0x7fff001fec90 = v2911;

    // 0x140dfd94a: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v2911;

    // 0x140dfd985: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fec97 = t402;
    *(uint8_t*)0x7fff001fec96 = t403;
    *(uint8_t*)0x7fff001fec95 = t404;
    *(uint8_t*)0x7fff001fec94 = t405;
    *(uint8_t*)0x7fff001fec93 = t406;
    *(uint8_t*)0x7fff001fec92 = t407;
    *(uint8_t*)0x7fff001fec91 = t408;
    *(uint64_t*)0x7fff001fec90 = v2946;

    // 0x140dfd9bd: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001fec97 = t444;
    *(uint8_t*)0x7fff001fec96 = t445;
    *(uint8_t*)0x7fff001fec95 = t446;
    *(uint8_t*)0x7fff001fec94 = t447;
    *(uint8_t*)0x7fff001fec93 = t448;
    *(uint8_t*)0x7fff001fec92 = t449;
    *(uint8_t*)0x7fff001fec91 = t450;
    *(uint64_t*)0x7fff001fec90 = v3013;

    // 0x140dfd9f5: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001fec97 = t416;
    *(uint8_t*)0x7fff001fec96 = t417;
    *(uint8_t*)0x7fff001fec95 = t418;
    *(uint8_t*)0x7fff001fec94 = t419;
    *(uint8_t*)0x7fff001fec93 = t420;
    *(uint8_t*)0x7fff001fec92 = t421;
    *(uint8_t*)0x7fff001fec91 = t422;
    *(uint64_t*)0x7fff001fec90 = v2987;

    // 0x140dfda2d: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001fec97 = t423;
    *(uint8_t*)0x7fff001fec96 = t424;
    *(uint8_t*)0x7fff001fec95 = t425;
    *(uint8_t*)0x7fff001fec94 = t426;
    *(uint8_t*)0x7fff001fec93 = t427;
    *(uint8_t*)0x7fff001fec92 = t428;
    *(uint8_t*)0x7fff001fec91 = t429;
    *(uint64_t*)0x7fff001fec90 = v3000;

    // 0x140dfda65: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x31;
    *(uint8_t*)0x7fff001fed26 = 0x89;
    *(uint8_t*)0x7fff001fed25 = 0x7d;
    *(uint8_t*)0x7fff001fed24 = 0x21;
    *(uint8_t*)0x7fff001fed23 = 0x8f;
    *(uint8_t*)0x7fff001fed22 = 0x82;
    *(uint8_t*)0x7fff001fed21 = 0x8c;
    *(uint64_t*)0x7fff001fed20 = v3358;

    // 0x140dfda83: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xce;
    *(uint8_t*)0x7fff001fedbe = 0x77;
    *(uint8_t*)0x7fff001fedbd = 0x2;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0x70;
    *(uint8_t*)0x7fff001fedba = 0x9d;
    *(uint8_t*)0x7fff001fedb9 = 0x63;
    *(uint64_t*)0x7fff001fedb8 = v3399;

    // 0x140dfda87: mov qword ptr [rdi + r9], rsi
    *(uint64_t*)0x7fff001fec90 = v3339;

    // 0x140dfda9b: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t444;
    *(uint8_t*)0x7fff001fecd6 = t445;
    *(uint8_t*)0x7fff001fecd5 = t446;
    *(uint8_t*)0x7fff001fecd4 = t447;
    *(uint8_t*)0x7fff001fecd3 = t448;
    *(uint8_t*)0x7fff001fecd2 = t449;
    *(uint8_t*)0x7fff001fecd1 = t450;
    *(uint64_t*)0x7fff001fecd0 = v3013;

    // 0x140dfdaaf: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x15a8ccbe5006b274;

    // 0x140dfdade: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3506;

    // 0x140dfdb23: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t451;
    *(uint8_t*)0x7fff001fed1e = t452;
    *(uint8_t*)0x7fff001fed1d = t453;
    *(uint8_t*)0x7fff001fed1c = t454;
    *(uint8_t*)0x7fff001fed1b = t455;
    *(uint8_t*)0x7fff001fed1a = t456;
    *(uint8_t*)0x7fff001fed19 = t457;
    *(uint64_t*)0x7fff001fed18 = v3611;

    // 0x140dfdb3c: mov qword ptr [rsi + rdi], r9
    *(uint64_t*)0x7fff001fec90 = v3628;

    // 0x140dfdb5d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3660;

    // 0x140dfdb71: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x2d;
    *(uint8_t*)0x7fff001fecf6 = 0x74;
    *(uint8_t*)0x7fff001fecf5 = 0xfa;
    *(uint8_t*)0x7fff001fecf4 = 0x2c;
    *(uint8_t*)0x7fff001fecf3 = 0x90;
    *(uint8_t*)0x7fff001fecf2 = 0x9e;
    *(uint8_t*)0x7fff001fecf1 = 0x73;
    *(uint64_t*)0x7fff001fecf0 = v3691;

    // 0x140dfdb96: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xba;
    *(uint8_t*)0x7fff001fece6 = 0x42;
    *(uint8_t*)0x7fff001fece5 = 0x46;
    *(uint8_t*)0x7fff001fece4 = 0x3c;
    *(uint8_t*)0x7fff001fece3 = 0xc0;
    *(uint8_t*)0x7fff001fece2 = 0xc0;
    *(uint8_t*)0x7fff001fece1 = 0x6e;
    *(uint64_t*)0x7fff001fece0 = v3730;

    // 0x140dfdbad: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x51;
    *(uint8_t*)0x7fff001fecce = 0x78;
    *(uint8_t*)0x7fff001feccd = 0x7d;
    *(uint8_t*)0x7fff001feccc = 0x6a;
    *(uint8_t*)0x7fff001feccb = 0xf;
    *(uint8_t*)0x7fff001fecca = 0x7c;
    *(uint8_t*)0x7fff001fecc9 = 0x8c;
    *(uint64_t*)0x7fff001fecc8 = v3757;

    // 0x140dfdbb8: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3776;

    // 0x140dfdbcd: movdqu xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x51;
    *(uint8_t*)0x7fff001fec96 = 0x78;
    *(uint8_t*)0x7fff001fec95 = 0x7d;
    *(uint8_t*)0x7fff001fec94 = 0x6a;
    *(uint8_t*)0x7fff001fec93 = 0xf;
    *(uint8_t*)0x7fff001fec92 = 0x7c;
    *(uint8_t*)0x7fff001fec91 = 0x8c;
    *(uint128_t*)0x7fff001fec90 = 0x51787d6a0f7c8ca4;

    // 0x140dfdc0a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x51;
    *(uint8_t*)0x7fff001fed06 = 0x78;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0x6a;
    *(uint8_t*)0x7fff001fed03 = 0xf;
    *(uint8_t*)0x7fff001fed02 = 0x7c;
    *(uint8_t*)0x7fff001fed01 = 0x8c;
    *(uint64_t*)0x7fff001fed00 = v3871;

    // 0x140dfdc49: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x51;
    *(uint8_t*)0x7fff001fed16 = 0x78;
    *(uint8_t*)0x7fff001fed15 = 0x7d;
    *(uint8_t*)0x7fff001fed14 = 0x6a;
    *(uint8_t*)0x7fff001fed13 = 0xf;
    *(uint8_t*)0x7fff001fed12 = 0x7c;
    *(uint8_t*)0x7fff001fed11 = 0x8c;
    *(uint64_t*)0x7fff001fed10 = v3935;

    // 0x140dfdcf4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x51;
    *(uint8_t*)0x7fff001fee16 = 0x78;
    *(uint8_t*)0x7fff001fee15 = 0x7d;
    *(uint8_t*)0x7fff001fee14 = 0x6a;
    *(uint8_t*)0x7fff001fee13 = 0xf;
    *(uint8_t*)0x7fff001fee12 = 0x7c;
    *(uint8_t*)0x7fff001fee11 = 0x8c;
    *(uint64_t*)0x7fff001fee10 = v4119;

    // 0x140dfdd43: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v4008;

    // 0x140dfdd65: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4257;

    // 0x140dfddad: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x140dfddbe: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x1a;
    *(uint8_t*)0x7fff001fed3e = 0xc9;
    *(uint8_t*)0x7fff001fed3d = 0x9b;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0xaa;
    *(uint8_t*)0x7fff001fed3a = 0xc4;
    *(uint8_t*)0x7fff001fed39 = 0x7;
    *(uint64_t*)0x7fff001fed38 = v4367;

    // 0x140dfde2b: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4489;

    // 0x140dfdef7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0x8b;
    *(uint8_t*)0x7fff001fee0d = 0x5;
    *(uint8_t*)0x7fff001fee0c = 0xd3;
    *(uint8_t*)0x7fff001fee0b = 0x6f;
    *(uint8_t*)0x7fff001fee0a = 0x61;
    *(uint8_t*)0x7fff001fee09 = 0x8c;
    *(uint64_t*)0x7fff001fee08 = v4725;

    // 0x140dfdefe: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x24;
    *(uint8_t*)0x7fff001fed46 = 0x3;
    *(uint8_t*)0x7fff001fed45 = 0x83;
    *(uint8_t*)0x7fff001fed44 = 0x3d;
    *(uint8_t*)0x7fff001fed43 = 0x7e;
    *(uint8_t*)0x7fff001fed42 = 0xde;
    *(uint8_t*)0x7fff001fed41 = 0x19;
    *(uint64_t*)0x7fff001fed40 = v4744;

    // 0x140dfdf48: cmp r9, rax
    *(bytes<0>*)<sym> = t458;

    // 0x140dfdf7a: and r9d, edx
    *(bytes<0>*)<sym> = t459;

    // 0x140dfdf7d: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t460;
    *(uint8_t*)0x7fff001fed36 = t461;
    *(uint8_t*)0x7fff001fed35 = t462;
    *(uint8_t*)0x7fff001fed34 = t463;
    *(uint8_t*)0x7fff001fed33 = t464;
    *(uint8_t*)0x7fff001fed32 = t465;
    *(uint8_t*)0x7fff001fed31 = t466;
    *(uint64_t*)0x7fff001fed30 = v4901;

    // 0x140dfdfbb: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xec;
    *(uint8_t*)0x7fff001fedee = 0xc6;
    *(uint8_t*)0x7fff001feded = 0x5f;
    *(uint8_t*)0x7fff001fedec = 0x2e;
    *(uint8_t*)0x7fff001fedeb = 0x7c;
    *(uint8_t*)0x7fff001fedea = 0x37;
    *(uint8_t*)0x7fff001fede9 = 0x9d;
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x140dfdfc2: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3726;

    // 0x140dfdfcc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5009;

    // 0x140dfdff1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x82;
    *(uint8_t*)0x7fff001fed6e = 0xb5;
    *(uint8_t*)0x7fff001fed6d = 0x80;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0x2a;
    *(uint8_t*)0x7fff001fed6a = 0x3d;
    *(uint8_t*)0x7fff001fed69 = 0xb;
    *(uint64_t*)0x7fff001fed68 = v5050;

    // 0x140dfdffc: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140dfe041: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x4f;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0xcc;
    *(uint8_t*)0x7fff001fed74 = 0x21;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x8d;
    *(uint8_t*)0x7fff001fed71 = 0xaf;
    *(uint64_t*)0x7fff001fed70 = v5143;

    // 0x140dfe04e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5161;

    // 0x140dfe09c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x27;
    *(uint8_t*)0x7fff001fed7e = 0xfd;
    *(uint8_t*)0x7fff001fed7d = 0xae;
    *(uint8_t*)0x7fff001fed7c = 0xa1;
    *(uint8_t*)0x7fff001fed7b = 0x15;
    *(uint8_t*)0x7fff001fed7a = 0xca;
    *(uint8_t*)0x7fff001fed79 = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v5259;

    // 0x140dfe0a9: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x140dfe0db: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xce;
    *(uint8_t*)0x7fff001fed4e = 0x38;
    *(uint8_t*)0x7fff001fed4d = 0x12;
    *(uint8_t*)0x7fff001fed4c = 0x2c;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0x2e;
    *(uint8_t*)0x7fff001fed49 = 0x8d;
    *(uint64_t*)0x7fff001fed48 = v5339;

    // 0x140dfe15f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5491;

    // 0x140dfe169: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4487;

    // 0x140dfe192: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5557;

    // 0x140dfe1a7: cmp rsi, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x140dfe1ae: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t468;
    *(uint8_t*)0x7fff001fee2c = t468;

    // 0x140dfe1eb: cmp r9, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x140dfe1f2: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t470;
    *(uint8_t*)0x7fff001fee2d = t470;

    // 0x140dfe22f: cmp r9, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x140dfe236: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t472;
    *(uint8_t*)0x7fff001fee2e = t472;

    // 0x140dfe266: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t473;
    *(uint8_t*)0x7fff001fed8e = t474;
    *(uint8_t*)0x7fff001fed8d = t475;
    *(uint8_t*)0x7fff001fed8c = t476;
    *(uint8_t*)0x7fff001fed8b = t477;
    *(uint8_t*)0x7fff001fed8a = t478;
    *(uint8_t*)0x7fff001fed89 = t479;
    *(uint64_t*)0x7fff001fed88 = v5794;

    // 0x140dfe2a3: mov ecx, r13d
    *(bytes<0>*)<sym> = t480;

    // 0x140dfe2ac: movzx r12d, cl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x140dfe2b0: and r12d, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x140dfe2cd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t484;
    *(uint8_t*)0x7fff001fed96 = t485;
    *(uint8_t*)0x7fff001fed95 = t486;
    *(uint8_t*)0x7fff001fed94 = t487;
    *(uint8_t*)0x7fff001fed93 = t488;
    *(uint8_t*)0x7fff001fed92 = t489;
    *(uint8_t*)0x7fff001fed91 = t490;
    *(uint64_t*)0x7fff001fed90 = v5945;

    // 0x140dfe2e2: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5976;

    // 0x140dfe332: mov esi, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x140dfe335: and esi, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x140dfe33c: mov eax, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x140dfe33f: and eax, edi
    *(bytes<0>*)<sym> = t493;

    // 0x140dfe341: add eax, eax
    *(bytes<0>*)<sym> = t494;

    // 0x140dfe343: add edi, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x140dfe346: and edi, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x140dfe348: neg eax
    *(bytes<0>*)<sym> = t497;

    // 0x140dfe34a: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t498;

    // 0x140dfe34e: add edx, 0x10311b
    *(bytes<0>*)<sym> = t499;

    // 0x140dfe354: and edx, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x140dfe35d: mov r10d, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x140dfe360: and r10d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x140dfe363: cmp edi, esi
    *(bytes<0>*)<sym> = t503;

    // 0x140dfe365: mov eax, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x140dfe367: adc eax, 0x359cda
    *(bytes<0>*)<sym> = t504;

    // 0x140dfe36c: add ecx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x140dfe36e: and ecx, 0x2b39b4
    *(bytes<0>*)<sym> = t506;

    // 0x140dfe377: cmp edx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140dfe380: and r9d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x140dfe383: sub eax, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x140dfe385: sub eax, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x140dfe388: and ebx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x140dfe391: mov eax, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x140dfe394: and eax, 0x7ff
    *(bytes<0>*)<sym> = t513;

    // 0x140dfe399: shl eax, 6
    *(bytes<0>*)<sym> = t514;

    // 0x140dfe39c: shl r14d, 6
    *(bytes<0>*)<sym> = t515;

    // 0x140dfe3a0: and r14d, 0x3e0000
    *(bytes<0>*)<sym> = t516;

    // 0x140dfe3a7: or r14d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140dfe3b1: lea edi, [rax + r14]
    *(bytes<0>*)<sym> = t518;

    // 0x140dfe3b5: and r14d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x140dfe3b8: sub edi, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x140dfe3be: shr eax, 0x15
    *(bytes<0>*)<sym> = t521;

    // 0x140dfe3c1: lea esi, [rax + rdi*2]
    *(bytes<0>*)<sym> = t522;

    // 0x140dfe3c4: and esi, 0xfe0f1
    *(bytes<0>*)<sym> = t523;

    // 0x140dfe3ca: or ecx, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x140dfe3cd: neg ecx
    *(bytes<0>*)<sym> = t525;

    // 0x140dfe3d1: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t526;

    // 0x140dfe3da: and eax, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x140dfe3df: cmp ebx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x140dfe3e5: or ecx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x140dfe3e7: add ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x140dfe3e9: cmp r9d, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x140dfe3ee: adc esi, 0
    *(bytes<0>*)<sym> = t532;

    // 0x140dfe3f1: sub esi, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x140dfe3f3: add esi, 0xff078
    *(bytes<0>*)<sym> = t534;

    // 0x140dfe460: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t535;
    *(uint8_t*)0x7fff001fee06 = t536;
    *(uint8_t*)0x7fff001fee05 = t537;
    *(uint8_t*)0x7fff001fee04 = t538;
    *(uint8_t*)0x7fff001fee03 = t539;
    *(uint8_t*)0x7fff001fee02 = t540;
    *(uint8_t*)0x7fff001fee01 = t541;
    *(uint64_t*)0x7fff001fee00 = v6609;

    // 0x140dfe47c: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t542;
    *(uint8_t*)0x7fff001fed9e = t543;
    *(uint8_t*)0x7fff001fed9d = t544;
    *(uint8_t*)0x7fff001fed9c = t545;
    *(uint8_t*)0x7fff001fed9b = t546;
    *(uint8_t*)0x7fff001fed9a = t547;
    *(uint8_t*)0x7fff001fed99 = t548;
    *(uint64_t*)0x7fff001fed98 = v5906;

    // 0x140dfe499: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v6688;

    // 0x140dfe4c9: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t556;
    *(uint8_t*)0x7fff001fee1e = t557;
    *(uint8_t*)0x7fff001fee1d = t558;
    *(uint8_t*)0x7fff001fee1c = t559;
    *(uint8_t*)0x7fff001fee1b = t560;
    *(uint8_t*)0x7fff001fee1a = t561;
    *(uint8_t*)0x7fff001fee19 = t562;
    *(uint64_t*)0x7fff001fee18 = v6774;

    // 0x140dfe53c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t567;
    *(uint8_t*)0x7fff001fedfa = t568;
    *(uint8_t*)0x7fff001fedf9 = t569;
    *(uint64_t*)0x7fff001fedf8 = v6949;

    // 0x140dfe554: test r10d, r10d
    *(bytes<0>*)<sym> = t570;

    // 0x140dfe55e: mov edx, r12d
    *(bytes<0>*)<sym> = t571;

    // 0x140dfe568: lea edi, [r12 + rsi]
    *(bytes<0>*)<sym> = t572;

    // 0x140dfe574: cmp sil, bl
    *(bytes<0>*)<sym> = t573;

    // 0x140dfe57f: cmp dil, bl
    *(bytes<0>*)<sym> = t574;

    // 0x140dfe585: mov edx, esi
    *(bytes<0>*)<sym> = t575;

    // 0x140dfe589: mov r8d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x140dfe59a: lea edi, [rsi + r12]
    *(bytes<0>*)<sym> = t577;

    // 0x140dfe5a9: cmp r8b, dil
    *(bytes<0>*)<sym> = t578;

    // 0x140dfe5c8: mov qword ptr [rdi + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7122;

    // 0x140dfe5d5: test dil, 7
    *(bytes<0>*)<sym> = t579;

    // 0x140dfe618: movzx edx, dl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x140dfe67c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v7363;

    // 0x140dfe680: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v6069;

    // 0x140dfe689: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v7387;

    // 0x140dfe692: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t603;
    *(uint8_t*)0x7fff001fee96 = t604;
    *(uint8_t*)0x7fff001fee95 = t605;
    *(uint8_t*)0x7fff001fee94 = t606;
    *(uint8_t*)0x7fff001fee93 = t607;
    *(uint8_t*)0x7fff001fee92 = t608;
    *(uint8_t*)0x7fff001fee91 = t609;
    *(uint64_t*)0x7fff001fee90 = v7400;

    // 0x140dfe69b: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v7413;

    // 0x140dfe6a7: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t617;
    *(uint8_t*)0x7fff001fef2e = t618;
    *(uint8_t*)0x7fff001fef2d = t619;
    *(uint8_t*)0x7fff001fef2c = t620;
    *(uint8_t*)0x7fff001fef2b = t621;
    *(uint8_t*)0x7fff001fef2a = t622;
    *(uint8_t*)0x7fff001fef29 = t623;
    *(uint64_t*)0x7fff001fef28 = v7426;

    // 0x140dfe6af: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t624;
    *(uint8_t*)0x7fff001fef36 = t625;
    *(uint8_t*)0x7fff001fef35 = t626;
    *(uint8_t*)0x7fff001fef34 = t627;
    *(uint8_t*)0x7fff001fef33 = t628;
    *(uint8_t*)0x7fff001fef32 = t629;
    *(uint8_t*)0x7fff001fef31 = t630;
    *(uint64_t*)0x7fff001fef30 = v7314;

    // 0x140dfe6cb: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t631;
    *(uint8_t*)0x7fff001fef66 = t632;
    *(uint8_t*)0x7fff001fef65 = t633;
    *(uint8_t*)0x7fff001fef64 = t634;
    *(uint8_t*)0x7fff001fef63 = t635;
    *(uint8_t*)0x7fff001fef62 = t636;
    *(uint8_t*)0x7fff001fef61 = t637;
    *(uint64_t*)0x7fff001fef60 = v7479;

    // 0x140dfe6e8: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t638;
    *(uint8_t*)0x7fff001fef96 = t639;
    *(uint8_t*)0x7fff001fef95 = t640;
    *(uint8_t*)0x7fff001fef94 = t641;
    *(uint8_t*)0x7fff001fef93 = t642;
    *(uint8_t*)0x7fff001fef92 = t643;
    *(uint8_t*)0x7fff001fef91 = t644;
    *(uint64_t*)0x7fff001fef90 = v7514;

    // 0x140dfe74f: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t645;
    *(uint8_t*)0x7fff001fef9e = t646;
    *(uint8_t*)0x7fff001fef9d = t647;
    *(uint8_t*)0x7fff001fef9c = t648;
    *(uint8_t*)0x7fff001fef9b = t649;
    *(uint8_t*)0x7fff001fef9a = t650;
    *(uint8_t*)0x7fff001fef99 = t651;
    *(uint64_t*)0x7fff001fef98 = v7579;

    // 0x140dfe760: mov edx, eax
    *(bytes<0>*)<sym> = t652;

    // 0x140dfe768: movzx edx, dl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x140dfe772: and edx, esi
    *(bytes<0>*)<sym> = t655;

    // 0x140dfe781: or edx, eax
    *(bytes<0>*)<sym> = t656;

    // 0x140dfe7b5: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t657;
    *(uint8_t*)0x7fff001fefa6 = t658;
    *(uint8_t*)0x7fff001fefa5 = t659;
    *(uint8_t*)0x7fff001fefa4 = t660;
    *(uint8_t*)0x7fff001fefa3 = t661;
    *(uint8_t*)0x7fff001fefa2 = t662;
    *(uint8_t*)0x7fff001fefa1 = t663;
    *(uint64_t*)0x7fff001fefa0 = v7757;

    // 0x140dfe7bd: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t664;
    *(uint8_t*)0x7fff001fefae = t665;
    *(uint8_t*)0x7fff001fefad = t666;
    *(uint8_t*)0x7fff001fefac = t667;
    *(uint8_t*)0x7fff001fefab = t668;
    *(uint8_t*)0x7fff001fefaa = t669;
    *(uint8_t*)0x7fff001fefa9 = t670;
    *(uint64_t*)0x7fff001fefa8 = v7765;

    // 0x140dfe82c: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t671;
    *(uint8_t*)0x7fff001fefb6 = t672;
    *(uint8_t*)0x7fff001fefb5 = t673;
    *(uint8_t*)0x7fff001fefb4 = t674;
    *(uint8_t*)0x7fff001fefb3 = t675;
    *(uint8_t*)0x7fff001fefb2 = t676;
    *(uint8_t*)0x7fff001fefb1 = t677;
    *(uint64_t*)0x7fff001fefb0 = v7891;

    // 0x140dfe848: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v7924;

    // 0x140dfe895: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v7998;

    // 0x140dfe8d0: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0x7e;
    *(uint64_t*)0x7fff001fefe8 = v8053;

    // 0x14041f7cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14041f7d2;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t692;

    // 0x14041f7da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14041f7de;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;
```

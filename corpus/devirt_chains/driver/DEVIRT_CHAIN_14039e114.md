# Devirtualized pseudocode — chain driver_14039e114

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039e114` |
| seed | `0x3cee93cbd66048c6` |
| insns_emulated | `10000` |
| expected_insns | `2189` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc12dfd5b77dfc69c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3023 |
| raw mem_writes | 16416 |
| stmts after lifting | 19439 |
| constant-only writes before fold | 17248 |
| constant-only writes after fold  | 17248 |
| byte-stores coalesced | 313 |
| stmts killed by DCE | 16449 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x25d0d5cf38a2217
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc12dfd5b77dfc69e
```

## CSE common sub-expressions

```
    t1 = (v4832 ^ v4828)
    t2 = (v4834 * v4828)
    t3 = (v4845 >> 0x3c)
    t4 = (v4854 >> 0x20)
    t5 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
    t6 = (v4863 ^ v4841)
    t7 = (v4879 ^ v4877)
    t8 = (v4881 * v4877)
    t9 = (v4892 >> 0x3c)
   t10 = (v4901 >> 0x20)
   t11 = (v4903 >> (zext<64>(extract<7:0>(v4894)) & 0x3f))
   t12 = (v4870 * v4828)
   t13 = (v4910 ^ v4888)
   t14 = (v4921 * v4877)
   t15 = (v4917 ^ v4928)
   t16 = (v4941 ^ v4939)
   t17 = (v4943 * v4939)
   t18 = (v4954 >> 0x3c)
   t19 = (v4963 >> 0x20)
   t20 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
   t21 = (v4979 ^ v4932)
   t22 = (v4972 ^ v4950)
   t23 = (v4988 * v4939)
   t24 = (v4995 ^ v4928)
   t25 = (v5006 ^ v4999)
   t26 = (v5008 | v4981)
   t27 = (v5024 ^ v5022)
   t28 = (v5028 * v5022)
   t29 = (v5039 >> 0x3c)
   t30 = (v5048 >> 0x20)
   t31 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t32 = (v5057 ^ v5035)
   t33 = (v5064 * v5022)
   t34 = (v5071 ^ v4928)
   t35 = (v5082 ^ v5075)
   t36 = (v5084 | v5015)
   t37 = concat(0x0, ((v5136 == 1) ? 0x1 : 0x0))
   t38 = (v5153 ^ v5151)
   t39 = (v5155 * v5151)
   t40 = (v5166 >> 0x3c)
   t41 = (v5175 >> 0x20)
   t42 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
   t43 = (v5184 ^ v5162)
   t44 = (v5191 * v5151)
   t45 = (v5198 ^ v4928)
   t46 = (v5238 * v5026)
   t47 = (v5246 ^ v5244)
   t48 = (v5250 * v5244)
   t49 = (v5261 >> 0x3c)
   t50 = (v5270 >> 0x20)
   t51 = (v5272 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
   t52 = (v5286 + v5230)
   t53 = (v5279 ^ v5257)
   t54 = (v5296 * v5244)
   t55 = (v5309 ^ v5307)
   t56 = (v5313 * v5307)
   t57 = (v5324 >> 0x3c)
   t58 = (v5333 >> 0x20)
   t59 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
   t60 = (v5342 ^ v5320)
   t61 = (v5349 * v5307)
   t62 = (v5303 ^ v5356)
   t63 = (v5367 ^ v5360)
   t64 = (v5248 ^ v5376)
   t65 = (v5389 * v5376)
   t66 = (v5400 >> 0x3c)
   t67 = (v5409 >> 0x20)
   t68 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t69 = (v5418 ^ v5396)
   t70 = (v5425 * v5376)
   t71 = (v5432 ^ v5356)
   t72 = (v5445 ^ v5443)
   t73 = (v5447 * v5443)
   t74 = (v5458 >> 0x3c)
   t75 = (v5467 >> 0x20)
   t76 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
   t77 = (v5483 ^ v5436)
   t78 = (v5485 | v5369)
   t79 = (v5476 ^ v5454)
   t80 = (v5499 * v5443)
   t81 = (v5506 ^ v5356)
   t82 = (v5517 ^ v5510)
   t83 = (v5519 | v5492)
   t84 = concat(0x0, ((v5619 == 0) ? 0x1 : 0x0))
   t85 = zext<?>(v5887)
   t86 = zext<?>(v5892)
   t87 = zext<?>(v5900)
   t88 = zext<?>(v5909)
   t89 = zext<?>(v5914)
   t90 = (v5923 >> 0x1c)
   t91 = zext<?>(v5943)
   t92 = zext<?>(v6000)
   t93 = zext<?>(v6008)
   t94 = (v6036 >> 0x1d)
   t95 = concat(0x0, (((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((~(v6071) & ~(v6075)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6079)
   t98 = zext<?>(v6082)
   t99 = zext<?>(v6093)
  t100 = zext<?>(v6101)
  t101 = zext<?>(v6110)
  t102 = zext<?>(v6119)
  t103 = (v6111 << 0x1d)
  t104 = (v6009 | v6127)
  t105 = (v6143 >> 0x39)
  t106 = (v6177 >> 0x3a)
  t107 = concat(extract<63:8>(v6141), (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6196)
  t109 = concat(extract<63:8>(v6197), ((v6210 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, (((((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v6094), (((~(v6230) & ~(v6234)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6238)
  t114 = zext<?>(v6247)
  t115 = concat(extract<63:8>(v6248), ((v6261 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((((~(v6071) & ~(v6075)) == 1) ? 0x1 : 0x0) & ((v6261 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, (((((~(v6071) & ~(v6075)) == 1) ? 0x1 : 0x0) & ((v6261 == 1) ? 0x1 : 0x0)) | (((~(v6230) & ~(v6234)) == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v6287), (extract<7:0>(v6287) + (((((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0))))
  t119 = concat(extract<63:8>(v6287), ((extract<7:0>(v6287) + (((((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0))) - (((((~(v6071) & ~(v6075)) == 1) ? 0x1 : 0x0) & ((v6261 == 1) ? 0x1 : 0x0)) | (((~(v6230) & ~(v6234)) == 1) ? 0x1 : 0x0))))
  t120 = (v6311 & v6134)
  t121 = zext<?>(v6321)
  t122 = (v6322 << 0x3a)
  t123 = (v6313 | v6324)
  t124 = (v6401 + v6338)
  t125 = (v6565 + v6557)
  t126 = (v6557 + v5248)
  t127 = (v6698 * v6694)
  t128 = (v6728 * v6726)
  t129 = (v6726 * v6734)
  t130 = (v6736 + v6700)
  t131 = (v6765 & v6370)
  t132 = (v6767 - v6696)
  t133 = (v6774 + v6782)
  t134 = (v6784 * v6694)
  t135 = (v6796 * v6734)
  t136 = (v6792 + v6730)
  t137 = (v6798 + v6730)
  t138 = (v6949 - v6942)
  t139 = (v6959 + v6951)
  t140 = (v6370 & v7082)
  t141 = (v7091 | v7084)
  t142 = (v7100 * v7093)
  t143 = (v7106 * v7093)
  t144 = (v7148 * v7082)
  t145 = (v7140 + v7082)
  t146 = (v7150 + v7140)
  t147 = (v7294 * v7296)
  t148 = (v7296 + v7302)
  t149 = (v7304 + v7286)
  t150 = (v7298 + v7286)
  t151 = (v7334 + v7302)
  t152 = (v7934 * v7936)
  t153 = (v7936 + v7926)
  t154 = (v7938 + v7926)
  t155 = (v7972 + v7964)
  t156 = (v8086 - v8088)
  t157 = (v8098 + v8088)
  t158 = (v8205 + v8203)
  t159 = (v8833 + v8760)
  t160 = (v10195 ^ v10193)
  t161 = (v10197 * v10193)
  t162 = (v10208 >> 0x3c)
  t163 = (v10217 >> 0x20)
  t164 = (v10219 >> (zext<64>(extract<7:0>(v10210)) & 0x3f))
  t165 = (v10226 ^ v10204)
  t166 = (v10242 ^ v10240)
  t167 = (v10244 * v10240)
  t168 = (v10255 >> 0x3c)
  t169 = (v10264 >> 0x20)
  t170 = (v10266 >> (zext<64>(extract<7:0>(v10257)) & 0x3f))
  t171 = (v10233 * v10193)
  t172 = (v10273 ^ v10251)
  t173 = (v10284 * v10240)
  t174 = (v10280 ^ v10291)
  t175 = (v10304 ^ v10302)
  t176 = (v10317 * v10302)
  t177 = (v10328 >> 0x3c)
  t178 = (v10337 >> 0x20)
  t179 = (v10339 >> (zext<64>(extract<7:0>(v10330)) & 0x3f))
  t180 = (v10353 ^ v10295)
  t181 = (v10346 ^ v10324)
  t182 = (v10362 * v10302)
  t183 = (v10369 ^ v10291)
  t184 = (v10422 ^ v10415)
  t185 = concat(0x0, ((v10436 == 1) ? 0x1 : 0x0))
  t186 = (v10191 ^ v10451)
  t187 = (v10453 * v10451)
  t188 = (v10464 >> 0x3c)
  t189 = (v10473 >> 0x20)
  t190 = (v10475 >> (zext<64>(extract<7:0>(v10466)) & 0x3f))
  t191 = (v10482 ^ v10460)
  t192 = (v10489 * v10451)
  t193 = (v10496 ^ v10291)
  t194 = (v10507 ^ v10500)
  t195 = (v10509 | v10355)
  t196 = (v10431 | v10516)
  t197 = concat(0x0, ((v10546 == 0) ? 0x1 : 0x0))
  t198 = zext<?>(v11828)
  t199 = zext<?>(v11831)
  t200 = (v11832 + v11832)
  t201 = (v11826 + v11847)
  t202 = (v11849 - v11839)
  t203 = (v11851 & v11861)
  t204 = (v11870 >> 0x21)
  t205 = (v11879 >> 0x20)
  t206 = zext<?>(v11888)
  t207 = zext<?>(v11904)
  t208 = (v11853 & v11861)
  t209 = zext<?>(v11930)
  t210 = zext<?>(v11939)
  t211 = (v11940 << 0x21)
  t212 = (v11948 | v11913)
  t213 = -(v11955)
  t214 = (v12151 + v12164)
  t215 = (v11974 + v12180)
  t216 = (v12192 * v12194)
  t217 = (v12196 + v12164)
  t218 = (v12200 - v12180)
  t219 = (v12194 + v12164)
  t220 = (v12216 - v12180)
  t221 = (v12164 + v10191)
  t222 = (v12232 - v12180)
  t223 = (v12254 + v12302)
  t224 = (v12270 - v12302)
  t225 = (v12344 + v12306)
  t226 = (v12541 - v12358)
  t227 = (v12567 - v12585)
  t228 = (v12609 + v12647)
  t229 = (v12391 - v12670)
  t230 = (v12689 + v12670)
  t231 = (v12703 * v12705)
  t232 = (v12728 * v12726)
  t233 = (v12730 + v12707)
  t234 = (v12722 * v12701)
  t235 = (v12746 * v12705)
  t236 = (v12705 * v12726)
  t237 = (v12748 + v12742)
  t238 = (v12752 + v12742)
  t239 = (v12734 + v12774)
  t240 = (v12764 - v12774)
  t241 = (v12796 + v12778)
  t242 = concat(0x0, ((v12974 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v12980)
  t244 = (v13006 | v12772)
  t245 = (v12997 | v13015)
  t246 = (v13022 * v13029)
  t247 = (v13035 - v13031)
  t248 = (v13031 + v12941)
  t249 = (v13059 + v13051)
  t250 = (v13061 + v13069)
  t251 = (v13107 - v12821)
  t252 = (v13160 + v12821)
  t253 = (v13178 * v13174)
  t254 = (v13180 + v13172)
  t255 = (v13192 * v13172)
  t256 = (v13198 * v13174)
  t257 = (v13200 + v13194)
  t258 = (v13665 - v13581)
  t259 = (v13679 - v13675)
  t260 = (v13675 + v13581)
  t261 = (v13699 + v13695)
  t262 = (v18296 * v18210)
  t263 = (v18399 * v18401)
  t264 = (v18401 - v18302)
  t265 = (v18403 - v18302)
  t266 = (v18488 - v18495)
  t267 = (v18505 + v18497)
  t268 = (v18635 - v18647)
  t269 = (v18665 + v18655)
  t270 = zext<?>(v19209)
  t271 = zext<?>(v19212)
  t272 = zext<?>(v19220)
  t273 = zext<?>(v19229)
  t274 = zext<?>(v19234)
  t275 = zext<?>(v19242)
  t276 = zext<?>(v19251)
  t277 = zext<?>(v19254)
  t278 = zext<?>(v19263)
  t279 = (v19271 >> 0x1c)
  t280 = (v19280 >> 0x1b)
  t281 = zext<?>(v19289)
  t282 = concat(0x0, ((v19306 == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v19331)
  t285 = zext<?>(v19342)
  t286 = zext<?>(v19347)
  t287 = zext<?>(v19355)
  t288 = zext<?>(v19364)
  t289 = zext<?>(v19373)
  t290 = (v19365 << 0x1c)
  t291 = (v19264 | v19381)
  t292 = (v19395 >> 0x38)
  t293 = (v19207 >> 0x37)
  t294 = concat(extract<63:8>(v19404), (extract<7:0>(v19404) & 0xa))
  t295 = concat(extract<63:8>(v19332), ((v19451 == 1) ? 0x1 : 0x0))
  t296 = concat(0x0, (((v19306 == 1) ? 0x1 : 0x0) & ((v19451 == 1) ? 0x1 : 0x0)))
  t297 = concat(0x481ba86bcb1705, ((v19466 == 1) ? 0x1 : 0x0))
  t298 = concat(0x481ba86bcb1705, (((v19466 == 1) ? 0x1 : 0x0) | (((v19306 == 1) ? 0x1 : 0x0) & ((v19451 == 1) ? 0x1 : 0x0))))
  t299 = concat(0x7fff001fee, (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v19606)
  t301 = concat(extract<63:8>(v19348), ((v19612 == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, ((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)))
  t303 = concat(0x0, (((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)) | (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, ((((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)) | (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v19404) & 0xa)))
  t305 = concat(0x481ba86bcb1705, ((((v19466 == 1) ? 0x1 : 0x0) | (((v19306 == 1) ? 0x1 : 0x0) & ((v19451 == 1) ? 0x1 : 0x0))) + extract<7:0>(v19397)))
  t306 = (v19645 & v19388)
  t307 = concat(0x481ba86bcb17, (0xfd * zext<16>(((((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)) | (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v19404) & 0xa)))))
  t308 = concat(0x481ba86bcb1705, (((((v19466 == 1) ? 0x1 : 0x0) | (((v19306 == 1) ? 0x1 : 0x0) & ((v19451 == 1) ? 0x1 : 0x0))) + extract<7:0>(v19397)) + extract<7:0>((0xfd * zext<16>(((((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)) | (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v19404) & 0xa)))))))
  t309 = concat(0x481ba86bcb1705, ((((((v19466 == 1) ? 0x1 : 0x0) | (((v19306 == 1) ? 0x1 : 0x0) & ((v19451 == 1) ? 0x1 : 0x0))) + extract<7:0>(v19397)) + extract<7:0>((0xfd * zext<16>(((((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)) | (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v19404) & 0xa)))))) + 0x85))
  t310 = zext<?>(v19677)
  t311 = (v19678 << 0x38)
  t312 = (v19687 + v19680)
  t313 = (v19703 * v15569)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2807)
  t399 = extract<55:48>(v2807)
  t400 = extract<47:40>(v2807)
  t401 = extract<39:32>(v2807)
  t402 = extract<31:24>(v2807)
  t403 = extract<23:16>(v2807)
  t404 = extract<15:8>(v2807)
  t405 = extract<63:56>(v2974)
  t406 = extract<55:48>(v2974)
  t407 = extract<47:40>(v2974)
  t408 = extract<39:32>(v2974)
  t409 = extract<31:24>(v2974)
  t410 = extract<23:16>(v2974)
  t411 = extract<15:8>(v2974)
  t412 = extract<63:56>(v3014)
  t413 = extract<55:48>(v3014)
  t414 = extract<47:40>(v3014)
  t415 = extract<39:32>(v3014)
  t416 = extract<31:24>(v3014)
  t417 = extract<23:16>(v3014)
  t418 = extract<15:8>(v3014)
  t419 = extract<63:56>(v3053)
  t420 = extract<55:48>(v3053)
  t421 = extract<47:40>(v3053)
  t422 = extract<39:32>(v3053)
  t423 = extract<31:24>(v3053)
  t424 = extract<23:16>(v3053)
  t425 = extract<15:8>(v3053)
  t426 = extract<63:56>(v3079)
  t427 = extract<55:48>(v3079)
  t428 = extract<47:40>(v3079)
  t429 = extract<39:32>(v3079)
  t430 = extract<31:24>(v3079)
  t431 = extract<23:16>(v3079)
  t432 = extract<15:8>(v3079)
  t433 = extract<63:56>(v3105)
  t434 = extract<55:48>(v3105)
  t435 = extract<47:40>(v3105)
  t436 = extract<39:32>(v3105)
  t437 = extract<31:24>(v3105)
  t438 = extract<23:16>(v3105)
  t439 = extract<15:8>(v3105)
  t440 = extract<63:56>(v3118)
  t441 = extract<55:48>(v3118)
  t442 = extract<47:40>(v3118)
  t443 = extract<39:32>(v3118)
  t444 = extract<31:24>(v3118)
  t445 = extract<23:16>(v3118)
  t446 = extract<15:8>(v3118)
  t447 = extract<63:56>(v3131)
  t448 = extract<55:48>(v3131)
  t449 = extract<47:40>(v3131)
  t450 = extract<39:32>(v3131)
  t451 = extract<31:24>(v3131)
  t452 = extract<23:16>(v3131)
  t453 = extract<15:8>(v3131)
  t454 = extract<63:56>(v5202)
  t455 = extract<55:48>(v5202)
  t456 = extract<47:40>(v5202)
  t457 = extract<39:32>(v5202)
  t458 = extract<31:24>(v5202)
  t459 = extract<23:16>(v5202)
  t460 = extract<15:8>(v5202)
  t461 = extract<63:56>(v5248)
  t462 = extract<55:48>(v5248)
  t463 = extract<47:40>(v5248)
  t464 = extract<39:32>(v5248)
  t465 = extract<31:24>(v5248)
  t466 = extract<23:16>(v5248)
  t467 = extract<15:8>(v5248)
  t468 = extract<63:56>(v5866)
  t469 = extract<55:48>(v5866)
  t470 = extract<47:40>(v5866)
  t471 = extract<39:32>(v5866)
  t472 = extract<31:24>(v5866)
  t473 = extract<23:16>(v5866)
  t474 = extract<15:8>(v5866)
  t475 = extract<31:0>(v5885)
  t476 = (v5887 & 0x400)
  t477 = (v5892 + v5892)
  t478 = extract<31:0>((v5885 + v5623))
  t479 = (v5909 - v5900)
  t480 = (extract<31:0>(v5927) & 0x60000)
  t481 = (v5909 & 0x1fffffff)
  t482 = (v5914 & 0x1fffffff)
  t483 = (0x400 - v6000)
  t484 = (v6008 - v6000)
  t485 = extract<31:0>((v6038 + v6016))
  t486 = (v6079 + extract<31:0>(v6060))
  t487 = (v6082 & 0x1fffffff)
  t488 = (v6082 - v5943)
  t489 = (v6101 - extract<31:0>(v6077))
  t490 = (0x1fffffff & v6110)
  t491 = (0x30000 - v6093)
  t492 = (extract<31:0>(v6038) + extract<31:0>(v6060))
  t493 = (v6196 & 0x1fffffff)
  t494 = (v6119 - v6093)
  t495 = (v5943 + extract<31:0>(v6077))
  t496 = -(v6238)
  t497 = (v6247 & 0x1fffffff)
  t498 = ((extract<7:0>(v6287) + (((((~(v6054) & ~(v6058)) == 1) ? 0x1 : 0x0) & ((v6210 == 1) ? 0x1 : 0x0)) | (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0))) - (((((~(v6071) & ~(v6075)) == 1) ? 0x1 : 0x0) & ((v6261 == 1) ? 0x1 : 0x0)) | (((~(v6230) & ~(v6234)) == 1) ? 0x1 : 0x0)))
  t499 = zext<?>(v6320)
  t500 = extract<63:56>(v6331)
  t501 = extract<55:48>(v6331)
  t502 = extract<47:40>(v6331)
  t503 = extract<39:32>(v6331)
  t504 = extract<31:24>(v6331)
  t505 = extract<23:16>(v6331)
  t506 = extract<15:8>(v6331)
  t507 = extract<63:56>(v6846)
  t508 = extract<55:48>(v6846)
  t509 = extract<47:40>(v6846)
  t510 = extract<39:32>(v6846)
  t511 = extract<31:24>(v6846)
  t512 = extract<23:16>(v6846)
  t513 = extract<15:8>(v6846)
  t514 = extract<63:56>(v7698)
  t515 = extract<55:48>(v7698)
  t516 = extract<47:40>(v7698)
  t517 = extract<39:32>(v7698)
  t518 = extract<31:24>(v7698)
  t519 = extract<23:16>(v7698)
  t520 = extract<15:8>(v7698)
  t521 = extract<63:56>(v7737)
  t522 = extract<55:48>(v7737)
  t523 = extract<47:40>(v7737)
  t524 = extract<39:32>(v7737)
  t525 = extract<31:24>(v7737)
  t526 = extract<23:16>(v7737)
  t527 = extract<15:8>(v7737)
  t528 = extract<63:56>(v7224)
  t529 = extract<55:48>(v7224)
  t530 = extract<47:40>(v7224)
  t531 = extract<39:32>(v7224)
  t532 = extract<31:24>(v7224)
  t533 = extract<23:16>(v7224)
  t534 = extract<15:8>(v7224)
  t535 = extract<63:56>(v8102)
  t536 = extract<55:48>(v8102)
  t537 = extract<47:40>(v8102)
  t538 = extract<39:32>(v8102)
  t539 = extract<31:24>(v8102)
  t540 = extract<23:16>(v8102)
  t541 = extract<15:8>(v8102)
  t542 = extract<63:56>(v8532)
  t543 = extract<55:48>(v8532)
  t544 = extract<47:40>(v8532)
  t545 = extract<39:32>(v8532)
  t546 = extract<31:24>(v8532)
  t547 = extract<23:16>(v8532)
  t548 = extract<15:8>(v8532)
  t549 = extract<63:56>(v8835)
  t550 = extract<55:48>(v8835)
  t551 = extract<47:40>(v8835)
  t552 = extract<39:32>(v8835)
  t553 = extract<31:24>(v8835)
  t554 = extract<23:16>(v8835)
  t555 = extract<15:8>(v8835)
  t556 = extract<63:56>(v10191)
  t557 = extract<55:48>(v10191)
  t558 = extract<47:40>(v10191)
  t559 = extract<39:32>(v10191)
  t560 = extract<31:24>(v10191)
  t561 = extract<23:16>(v10191)
  t562 = extract<15:8>(v10191)
  t563 = extract<63:56>(v10516)
  t564 = extract<55:48>(v10516)
  t565 = extract<47:40>(v10516)
  t566 = extract<39:32>(v10516)
  t567 = extract<31:24>(v10516)
  t568 = extract<23:16>(v10516)
  t569 = extract<15:8>(v10516)
  t570 = extract<63:56>(v11405)
  t571 = extract<55:48>(v11405)
  t572 = extract<47:40>(v11405)
  t573 = extract<39:32>(v11405)
  t574 = extract<31:24>(v11405)
  t575 = extract<23:16>(v11405)
  t576 = extract<15:8>(v11405)
  t577 = extract<63:56>(v11431)
  t578 = extract<55:48>(v11431)
  t579 = extract<47:40>(v11431)
  t580 = extract<39:32>(v11431)
  t581 = extract<31:24>(v11431)
  t582 = extract<23:16>(v11431)
  t583 = extract<15:8>(v11431)
  t584 = extract<63:56>(v11444)
  t585 = extract<55:48>(v11444)
  t586 = extract<47:40>(v11444)
  t587 = extract<39:32>(v11444)
  t588 = extract<31:24>(v11444)
  t589 = extract<23:16>(v11444)
  t590 = extract<15:8>(v11444)
  t591 = extract<63:56>(v11483)
  t592 = extract<55:48>(v11483)
  t593 = extract<47:40>(v11483)
  t594 = extract<39:32>(v11483)
  t595 = extract<31:24>(v11483)
  t596 = extract<23:16>(v11483)
  t597 = extract<15:8>(v11483)
  t598 = extract<63:56>(v11500)
  t599 = extract<55:48>(v11500)
  t600 = extract<47:40>(v11500)
  t601 = extract<39:32>(v11500)
  t602 = extract<31:24>(v11500)
  t603 = extract<23:16>(v11500)
  t604 = extract<15:8>(v11500)
  t605 = extract<31:0>(v11826)
  t606 = (v11828 & 0xc70329ba)
  t607 = (extract<31:0>(v11881) & 0x6dbefecb)
  t608 = (v11863 - v11847)
  t609 = (extract<31:0>(v11872) + zext<?>(v11898))
  t610 = (v11863 - v11913)
  t611 = (v11904 - (v11888 + zext<?>(v11924)))
  t612 = (v11930 + 0x36df7f65)
  t613 = extract<63:56>(v12651)
  t614 = extract<55:48>(v12651)
  t615 = extract<47:40>(v12651)
  t616 = extract<39:32>(v12651)
  t617 = extract<31:24>(v12651)
  t618 = extract<23:16>(v12651)
  t619 = extract<15:8>(v12651)
  t620 = extract<63:56>(v12800)
  t621 = extract<55:48>(v12800)
  t622 = extract<47:40>(v12800)
  t623 = extract<39:32>(v12800)
  t624 = extract<31:24>(v12800)
  t625 = extract<23:16>(v12800)
  t626 = extract<15:8>(v12800)
  t627 = (extract<31:0>(v12978) & extract<31:0>(v12976))
  t628 = extract<63:56>(v13073)
  t629 = extract<55:48>(v13073)
  t630 = extract<47:40>(v13073)
  t631 = extract<39:32>(v13073)
  t632 = extract<31:24>(v13073)
  t633 = extract<23:16>(v13073)
  t634 = extract<15:8>(v13073)
  t635 = extract<63:56>(v12348)
  t636 = extract<55:48>(v12348)
  t637 = extract<47:40>(v12348)
  t638 = extract<39:32>(v12348)
  t639 = extract<31:24>(v12348)
  t640 = extract<23:16>(v12348)
  t641 = extract<15:8>(v12348)
  t642 = extract<63:56>(v13415)
  t643 = extract<55:48>(v13415)
  t644 = extract<47:40>(v13415)
  t645 = extract<39:32>(v13415)
  t646 = extract<31:24>(v13415)
  t647 = extract<23:16>(v13415)
  t648 = extract<15:8>(v13415)
  t649 = extract<63:56>(v12693)
  t650 = extract<55:48>(v12693)
  t651 = extract<47:40>(v12693)
  t652 = extract<39:32>(v12693)
  t653 = extract<31:24>(v12693)
  t654 = extract<23:16>(v12693)
  t655 = extract<15:8>(v12693)
  t656 = extract<63:56>(v13439)
  t657 = extract<55:48>(v13439)
  t658 = extract<47:40>(v13439)
  t659 = extract<39:32>(v13439)
  t660 = extract<31:24>(v13439)
  t661 = extract<23:16>(v13439)
  t662 = extract<15:8>(v13439)
  t663 = extract<63:56>(v13452)
  t664 = extract<55:48>(v13452)
  t665 = extract<47:40>(v13452)
  t666 = extract<39:32>(v13452)
  t667 = extract<31:24>(v13452)
  t668 = extract<23:16>(v13452)
  t669 = extract<15:8>(v13452)
  t670 = extract<63:56>(v13164)
  t671 = extract<55:48>(v13164)
  t672 = extract<47:40>(v13164)
  t673 = extract<39:32>(v13164)
  t674 = extract<31:24>(v13164)
  t675 = extract<23:16>(v13164)
  t676 = extract<15:8>(v13164)
  t677 = extract<63:56>(v13216)
  t678 = extract<55:48>(v13216)
  t679 = extract<47:40>(v13216)
  t680 = extract<39:32>(v13216)
  t681 = extract<31:24>(v13216)
  t682 = extract<23:16>(v13216)
  t683 = extract<15:8>(v13216)
  t684 = extract<63:56>(v13707)
  t685 = extract<55:48>(v13707)
  t686 = extract<47:40>(v13707)
  t687 = extract<39:32>(v13707)
  t688 = extract<31:24>(v13707)
  t689 = extract<23:16>(v13707)
  t690 = extract<15:8>(v13707)
  t691 = extract<63:56>(v14102)
  t692 = extract<55:48>(v14102)
  t693 = extract<47:40>(v14102)
  t694 = extract<39:32>(v14102)
  t695 = extract<31:24>(v14102)
  t696 = extract<23:16>(v14102)
  t697 = extract<15:8>(v14102)
  t698 = extract<63:56>(v14108)
  t699 = extract<55:48>(v14108)
  t700 = extract<47:40>(v14108)
  t701 = extract<39:32>(v14108)
  t702 = extract<31:24>(v14108)
  t703 = extract<23:16>(v14108)
  t704 = extract<15:8>(v14108)
  t705 = extract<63:56>(v14112)
  t706 = extract<55:48>(v14112)
  t707 = extract<47:40>(v14112)
  t708 = extract<39:32>(v14112)
  t709 = extract<31:24>(v14112)
  t710 = extract<23:16>(v14112)
  t711 = extract<15:8>(v14112)
  t712 = extract<63:56>(v14122)
  t713 = extract<55:48>(v14122)
  t714 = extract<47:40>(v14122)
  t715 = extract<39:32>(v14122)
  t716 = extract<31:24>(v14122)
  t717 = extract<23:16>(v14122)
  t718 = extract<15:8>(v14122)
  t719 = extract<63:56>(v14132)
  t720 = extract<55:48>(v14132)
  t721 = extract<47:40>(v14132)
  t722 = extract<39:32>(v14132)
  t723 = extract<31:24>(v14132)
  t724 = extract<23:16>(v14132)
  t725 = extract<15:8>(v14132)
  t726 = extract<63:56>(v14136)
  t727 = extract<55:48>(v14136)
  t728 = extract<47:40>(v14136)
  t729 = extract<39:32>(v14136)
  t730 = extract<31:24>(v14136)
  t731 = extract<23:16>(v14136)
  t732 = extract<15:8>(v14136)
  t733 = extract<63:56>(v14144)
  t734 = extract<55:48>(v14144)
  t735 = extract<47:40>(v14144)
  t736 = extract<39:32>(v14144)
  t737 = extract<31:24>(v14144)
  t738 = extract<23:16>(v14144)
  t739 = extract<15:8>(v14144)
  t740 = extract<63:56>(v14158)
  t741 = extract<55:48>(v14158)
  t742 = extract<47:40>(v14158)
  t743 = extract<39:32>(v14158)
  t744 = extract<31:24>(v14158)
  t745 = extract<23:16>(v14158)
  t746 = extract<15:8>(v14158)
  t747 = extract<63:56>(v15439)
  t748 = extract<55:48>(v15439)
  t749 = extract<47:40>(v15439)
  t750 = extract<39:32>(v15439)
  t751 = extract<31:24>(v15439)
  t752 = extract<23:16>(v15439)
  t753 = extract<15:8>(v15439)
  t754 = extract<63:56>(v15452)
  t755 = extract<55:48>(v15452)
  t756 = extract<47:40>(v15452)
  t757 = extract<39:32>(v15452)
  t758 = extract<31:24>(v15452)
  t759 = extract<23:16>(v15452)
  t760 = extract<15:8>(v15452)
  t761 = extract<63:56>(v15465)
  t762 = extract<55:48>(v15465)
  t763 = extract<47:40>(v15465)
  t764 = extract<39:32>(v15465)
  t765 = extract<31:24>(v15465)
  t766 = extract<23:16>(v15465)
  t767 = extract<15:8>(v15465)
  t768 = extract<63:56>(v15491)
  t769 = extract<55:48>(v15491)
  t770 = extract<47:40>(v15491)
  t771 = extract<39:32>(v15491)
  t772 = extract<31:24>(v15491)
  t773 = extract<23:16>(v15491)
  t774 = extract<15:8>(v15491)
  t775 = extract<63:56>(v15517)
  t776 = extract<55:48>(v15517)
  t777 = extract<47:40>(v15517)
  t778 = extract<39:32>(v15517)
  t779 = extract<31:24>(v15517)
  t780 = extract<23:16>(v15517)
  t781 = extract<15:8>(v15517)
  t782 = extract<63:56>(v15543)
  t783 = extract<55:48>(v15543)
  t784 = extract<47:40>(v15543)
  t785 = extract<39:32>(v15543)
  t786 = extract<31:24>(v15543)
  t787 = extract<23:16>(v15543)
  t788 = extract<15:8>(v15543)
  t789 = extract<63:56>(v15569)
  t790 = extract<55:48>(v15569)
  t791 = extract<47:40>(v15569)
  t792 = extract<39:32>(v15569)
  t793 = extract<31:24>(v15569)
  t794 = extract<23:16>(v15569)
  t795 = extract<15:8>(v15569)
  t796 = extract<63:56>(v18707)
  t797 = extract<55:48>(v18707)
  t798 = extract<47:40>(v18707)
  t799 = extract<39:32>(v18707)
  t800 = extract<31:24>(v18707)
  t801 = extract<23:16>(v18707)
  t802 = extract<15:8>(v18707)
  t803 = extract<63:56>(v19112)
  t804 = extract<55:48>(v19112)
  t805 = extract<47:40>(v19112)
  t806 = extract<39:32>(v19112)
  t807 = extract<31:24>(v19112)
  t808 = extract<23:16>(v19112)
  t809 = extract<15:8>(v19112)
  t810 = extract<31:0>(v19207)
  t811 = (v19209 & 0x3bf8ab9)
  t812 = (v19212 + v19212)
  t813 = extract<31:0>((v19207 + v19205))
  t814 = (v19229 & 0xfffffff)
  t815 = -(v19220)
  t816 = extract<31:0>((v19207 + v19243))
  t817 = (v19251 + 0x3bf8ab9)
  t818 = (v19254 & 0xfffffff)
  t819 = (extract<31:0>(v19282) & 0xefa296)
  t820 = (v19234 - 0x3bf8ab9)
  t821 = (v19263 - v19234)
  t822 = (extract<31:0>(v19273) + extract<31:0>(v19312))
  t823 = extract<31:0>((v19332 + v19340))
  t824 = (v19342 & 0xfffffff)
  t825 = (v19342 - v19289)
  t826 = (v19355 - extract<31:0>(v19329))
  t827 = (0xfffffff & v19364)
  t828 = (v19331 & 0xfffffff)
  t829 = (v19347 - 0x77d14b)
  t830 = (v19373 - v19347)
  t831 = extract<63:56>(v19530)
  t832 = extract<55:48>(v19530)
  t833 = extract<47:40>(v19530)
  t834 = extract<39:32>(v19530)
  t835 = extract<31:24>(v19530)
  t836 = extract<23:16>(v19530)
  t837 = extract<15:8>(v19530)
  t838 = extract<63:56>(v19578)
  t839 = extract<55:48>(v19578)
  t840 = extract<47:40>(v19578)
  t841 = extract<39:32>(v19578)
  t842 = extract<31:24>(v19578)
  t843 = extract<23:16>(v19578)
  t844 = extract<15:8>(v19578)
  t845 = (v19289 | extract<31:0>(v19329))
  t846 = ((((((v19466 == 1) ? 0x1 : 0x0) | (((v19306 == 1) ? 0x1 : 0x0) & ((v19451 == 1) ? 0x1 : 0x0))) + extract<7:0>(v19397)) + extract<7:0>((0xfd * zext<16>(((((((~(v19323) & ~(v19327)) == 1) ? 0x1 : 0x0) & ((v19612 == 1) ? 0x1 : 0x0)) | (((~(v19483) & ~(v19487)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v19404) & 0xa)))))) + 0x85)
  t847 = zext<?>(v19676)
  t848 = extract<63:56>(v20059)
  t849 = extract<55:48>(v20059)
  t850 = extract<47:40>(v20059)
  t851 = extract<39:32>(v20059)
  t852 = extract<31:24>(v20059)
  t853 = extract<23:16>(v20059)
  t854 = extract<15:8>(v20059)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140014ebe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415a03bb: mov rbp, rsp
    rbp = v2770;

    // 0x1415a03c5: mov r10, r12
    r10 = v2673;

    // 0x1415a03c8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1415a03d3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1415a03e5: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1415a03ed: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1415a0415: mov r11, rsi
    r11 = v2863;

    // 0x1415a043f: mov rsi, rax
    rsi = v2835;

    // 0x1415a0446: mov rax, rdi
    rax = v2916;

    // 0x1415a045a: mov rdi, rdx
    rdi = v2933;

    // 0x1415a046d: mov rdi, rax
    rdi = v2918;

    // 0x1415a0470: or rdi, r11
    rdi = v2961;

    // 0x1415a0473: imul r8, rdi
    r8 = v2953;

    // 0x1415a0477: mov rax, qword ptr [r10 + 0x50]
    rax = v2054;

    // 0x1415a048c: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x1415a0497: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x1415a04a5: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x1415a04b0: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x1415a04c9: mov rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x1415a04e5: mov rdi, qword ptr [r10 + 0x150]
    rdi = v2403;

    // 0x1415a04f3: mov rdi, qword ptr [r10 + 0x158]
    rdi = v2059;

    // 0x1415a0501: mov rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x1415a0548: mov rbx, r13
    rbx = v3146;

    // 0x1415a054b: xor rbx, r11
    rbx = v3186;

    // 0x1415a0552: mov rcx, rbx
    rcx = v3197;

    // 0x1415a0559: mov r10, rbx
    r10 = v3197;

    // 0x1415a0581: mov rbx, r13
    rbx = v3146;

    // 0x1415a0584: xor rbx, r11
    rbx = v3247;

    // 0x1415a058b: mov rcx, rbx
    rcx = v3258;

    // 0x1415a0592: mov rdi, rbx
    rdi = v3258;

    // 0x1415a05b0: mov rbx, r13
    rbx = v3146;

    // 0x1415a05b7: xor rbx, r11
    rbx = v3305;

    // 0x1415a05be: mov rcx, rbx
    rcx = v3327;

    // 0x1415a05c5: mov r14, rbx
    r14 = v3327;

    // 0x1415a05dc: mov r10, rax
    r10 = v3358;

    // 0x1415a060d: or rcx, r10
    rcx = v3365;

    // 0x1415a061d: xor r13, r10
    r13 = v3441;

    // 0x1415a0624: mov rcx, r13
    rcx = v3450;

    // 0x1415a062b: mov r14, r13
    r14 = v3450;

    // 0x1415a065a: mov r10, rcx
    r10 = v3521;

    // 0x1415a0671: imul r9, r10
    r9 = v3228;

    // 0x1415a0690: lea r9, [rax + rcx]
    r9 = v3418;

    // 0x1415a06c4: sub rdx, r10
    rdx = v3649;

    // 0x1415a06d7: add rax, rcx
    rax = v3675;

    // 0x1415a06da: add rax, r10
    rax = v3683;

    // 0x1415a06e1: add rax, r8
    rax = v3691;

    // 0x1415a06f0: mov r8, qword ptr [rbp - 0x20]
    r8 = v2820;

    // 0x1415a0723: mov rax, r8
    rax = v3724;

    // 0x1415a072a: mov rsi, rax
    rsi = v3799;

    // 0x1415a0734: mov rax, r8
    rax = v3724;

    // 0x1415a0737: mov r13, r8
    r13 = v3724;

    // 0x1415a0789: mov rsi, r13
    rsi = v3821;

    // 0x1415a078c: mov rax, r13
    rax = v3821;

    // 0x1415a07fa: mov r13, qword ptr [rbp - 0x90]
    r13 = v2914;

    // 0x1415a0836: sub rcx, r8
    rcx = v4164;

    // 0x1415a0846: add r8, r15
    r8 = v4096;

    // 0x1415a0853: mov rax, qword ptr [rbp - 0x38]
    rax = v3040;

    // 0x1415a0857: mov r10, rax
    r10 = v4200;

    // 0x1415a085a: xor r10, r9
    r10 = v4198;

    // 0x1415a0861: mov rcx, r10
    rcx = v4211;

    // 0x1415a0868: mov rdx, r10
    rdx = v4211;

    // 0x1415a0872: mov r15, qword ptr [rbp - 0x10]
    r15 = v2863;

    // 0x1415a087a: add rsi, r8
    rsi = v4190;

    // 0x1415a0895: mov r9, rax
    r9 = v4200;

    // 0x1415a0898: mov rsi, rax
    rsi = v4200;

    // 0x1415a089b: xor r9, r8
    r9 = v4276;

    // 0x1415a08a2: mov rcx, r9
    rcx = v4289;

    // 0x1415a08a9: mov rax, r9
    rax = v4289;

    // 0x1415a08bd: mov r11, rsi
    r11 = v4280;

    // 0x1415a08c0: xor r11, r10
    r11 = v4318;

    // 0x1415a08c7: mov rcx, r11
    rcx = v4329;

    // 0x1415a08ce: mov rbx, r11
    rbx = v4329;

    // 0x1415a0923: mov r11, rsi
    r11 = v4280;

    // 0x1415a0926: xor r11, r9
    r11 = v4444;

    // 0x1415a092d: mov rcx, r11
    rcx = v4455;

    // 0x1415a0934: mov rbx, r11
    rbx = v4455;

    // 0x1415a0973: mov r9, rsi
    r9 = v4280;

    // 0x1415a0976: xor r9, r8
    r9 = v4547;

    // 0x1415a097d: mov rcx, r9
    rcx = v4558;

    // 0x1415a0984: mov r11, r9
    r11 = v4558;

    // 0x1415a09bb: mov rsi, rax
    rsi = v4639;

    // 0x1415a09cb: mov r11, rax
    r11 = v4661;

    // 0x1415a09dc: mov r8, qword ptr [rbp - 8]
    r8 = v3146;

    // 0x1415a09e0: xor r8, rdx
    r8 = v4681;

    // 0x1415a09e7: mov rcx, r8
    rcx = v4692;

    // 0x1415a09ee: mov rax, r8
    rax = v4692;

    // 0x1415a09f8: mov r9, qword ptr [rbp - 0x48]
    r9 = v3521;

    // 0x1415a0a0d: mov rdx, rax
    rdx = v4752;

    // 0x1415a0a25: sub rcx, r10
    rcx = v4776;

    // 0x1415a0a2c: add rcx, r10
    rcx = v4772;

    // 0x1415a0a2f: sub rdx, rcx
    rdx = v4759;

    // 0x1415a0a43: add r14, rcx
    r14 = v4790;

    // 0x1415a0a50: mov rax, qword ptr [rbp - 0x30]
    rax = v2974;

    // 0x1415a0a54: mov rdx, rax
    rdx = v4830;

    // 0x1415a0a57: xor rdx, rdi
    rdx = t1;

    // 0x1415a0a5a: imul rdx, rdi
    rdx = t2;

    // 0x1415a0a5e: mov rcx, rdx
    rcx = v4841;

    // 0x1415a0a61: shr rcx, 0x3c
    rcx = t3;

    // 0x1415a0a65: mov rsi, rdx
    rsi = v4841;

    // 0x1415a0a68: shr rsi, 0x20
    rsi = t4;

    // 0x1415a0a6c: shr rsi, cl
    rsi = t5;

    // 0x1415a0a6f: xor rsi, rdx
    rsi = t6;

    // 0x1415a0a7c: mov r9, rax
    r9 = v4830;

    // 0x1415a0a7f: xor r9, r8
    r9 = t7;

    // 0x1415a0a82: imul r9, r8
    r9 = t8;

    // 0x1415a0a86: mov rcx, r9
    rcx = v4888;

    // 0x1415a0a89: shr rcx, 0x3c
    rcx = t9;

    // 0x1415a0a8d: mov rdx, r9
    rdx = v4888;

    // 0x1415a0a90: shr rdx, 0x20
    rdx = t10;

    // 0x1415a0a94: shr rdx, cl
    rdx = t11;

    // 0x1415a0a97: imul rsi, rdi
    rsi = t12;

    // 0x1415a0a9b: xor rdx, r9
    rdx = t13;

    // 0x1415a0a9e: imul rdx, r8
    rdx = t14;

    // 0x1415a0aa2: xor rsi, rdx
    rsi = t15;

    // 0x1415a0aaf: mov r8, rax
    r8 = v4830;

    // 0x1415a0ab2: xor r8, rdi
    r8 = t16;

    // 0x1415a0ab5: imul r8, rdi
    r8 = t17;

    // 0x1415a0ab9: mov rcx, r8
    rcx = v4950;

    // 0x1415a0abc: shr rcx, 0x3c
    rcx = t18;

    // 0x1415a0ac0: mov r9, r8
    r9 = v4950;

    // 0x1415a0ac3: shr r9, 0x20
    r9 = t19;

    // 0x1415a0ac7: shr r9, cl
    r9 = t20;

    // 0x1415a0ad4: xor rcx, rsi
    rcx = t21;

    // 0x1415a0ad7: xor r9, r8
    r9 = t22;

    // 0x1415a0ada: imul r9, rdi
    r9 = t23;

    // 0x1415a0ade: xor r9, rdx
    r9 = t24;

    // 0x1415a0aeb: xor rdi, r9
    rdi = t25;

    // 0x1415a0aee: or rdi, rcx
    rdi = t26;

    // 0x1415a0afb: mov r8, rax
    r8 = v4830;

    // 0x1415a0afe: mov r10, rax
    r10 = v4830;

    // 0x1415a0b01: xor r8, rsi
    r8 = t27;

    // 0x1415a0b04: imul r8, rsi
    r8 = t28;

    // 0x1415a0b08: mov rcx, r8
    rcx = v5035;

    // 0x1415a0b0b: shr rcx, 0x3c
    rcx = t29;

    // 0x1415a0b0f: mov r9, r8
    r9 = v5035;

    // 0x1415a0b12: shr r9, 0x20
    r9 = t30;

    // 0x1415a0b16: shr r9, cl
    r9 = t31;

    // 0x1415a0b19: xor r9, r8
    r9 = t32;

    // 0x1415a0b1c: imul r9, rsi
    r9 = t33;

    // 0x1415a0b20: xor r9, rdx
    r9 = t34;

    // 0x1415a0b2d: xor rcx, r9
    rcx = t35;

    // 0x1415a0b30: mov r8, r15
    r8 = v4240;

    // 0x1415a0b43: sub rsi, r14
    rsi = v5102;

    // 0x1415a0b4d: mov r12, rax
    r12 = v5112;

    // 0x1415a0b54: or rcx, rdi
    rcx = t36;

    // 0x1415a0b5c: sete al
    rax = t37;

    // 0x1415a0b62: mov r15, rax
    r15 = v5142;

    // 0x1415a0b6f: mov rdi, r10
    rdi = v5026;

    // 0x1415a0b72: xor rdi, rax
    rdi = t38;

    // 0x1415a0b75: imul rdi, rax
    rdi = t39;

    // 0x1415a0b79: mov rcx, rdi
    rcx = v5162;

    // 0x1415a0b7c: shr rcx, 0x3c
    rcx = t40;

    // 0x1415a0b80: mov r8, rdi
    r8 = v5162;

    // 0x1415a0b83: shr r8, 0x20
    r8 = t41;

    // 0x1415a0b87: shr r8, cl
    r8 = t42;

    // 0x1415a0b8a: xor r8, rdi
    r8 = t43;

    // 0x1415a0b8d: imul r8, rax
    r8 = t44;

    // 0x1415a0b91: xor r8, rdx
    r8 = t45;

    // 0x1415a0b9b: mov rdx, r8
    rdx = v5202;

    // 0x1415a0b9e: sub rdx, r14
    rdx = v5220;

    // 0x1415a0ba1: sub rdx, rsi
    rdx = v5222;

    // 0x1415a0bae: imul rax, r10
    rax = t46;

    // 0x1415a0bbc: mov r9, rax
    r9 = v5240;

    // 0x1415a0bbf: mov r10, rax
    r10 = v5240;

    // 0x1415a0bc2: xor r9, rdi
    r9 = t47;

    // 0x1415a0bc5: imul r9, rdi
    r9 = t48;

    // 0x1415a0bc9: mov rcx, r9
    rcx = v5257;

    // 0x1415a0bcc: shr rcx, 0x3c
    rcx = t49;

    // 0x1415a0bd0: mov r8, r9
    r8 = v5257;

    // 0x1415a0bd3: shr r8, 0x20
    r8 = t50;

    // 0x1415a0bd7: shr r8, cl
    r8 = t51;

    // 0x1415a0be4: add rax, rdx
    rax = t52;

    // 0x1415a0be7: xor r8, r9
    r8 = t53;

    // 0x1415a0bea: imul r8, rdi
    r8 = t54;

    // 0x1415a0bf8: mov r9, r10
    r9 = v5248;

    // 0x1415a0bfb: mov r11, r10
    r11 = v5248;

    // 0x1415a0bfe: xor r9, rdi
    r9 = t55;

    // 0x1415a0c01: imul r9, rdi
    r9 = t56;

    // 0x1415a0c05: mov rcx, r9
    rcx = v5320;

    // 0x1415a0c08: shr rcx, 0x3c
    rcx = t57;

    // 0x1415a0c0c: mov rdx, r9
    rdx = v5320;

    // 0x1415a0c0f: shr rdx, 0x20
    rdx = t58;

    // 0x1415a0c13: shr rdx, cl
    rdx = t59;

    // 0x1415a0c16: xor rdx, r9
    rdx = t60;

    // 0x1415a0c19: imul rdx, rdi
    rdx = t61;

    // 0x1415a0c1d: xor r8, rdx
    r8 = t62;

    // 0x1415a0c2a: xor rdi, r8
    rdi = t63;

    // 0x1415a0c3e: xor r10, r9
    r10 = t64;

    // 0x1415a0c41: imul r10, r9
    r10 = t65;

    // 0x1415a0c45: mov rcx, r10
    rcx = v5396;

    // 0x1415a0c48: shr rcx, 0x3c
    rcx = t66;

    // 0x1415a0c4c: mov r8, r10
    r8 = v5396;

    // 0x1415a0c4f: shr r8, 0x20
    r8 = t67;

    // 0x1415a0c53: shr r8, cl
    r8 = t68;

    // 0x1415a0c56: xor r8, r10
    r8 = t69;

    // 0x1415a0c59: imul r8, r9
    r8 = t70;

    // 0x1415a0c5d: xor r8, rdx
    r8 = t71;

    // 0x1415a0c6a: mov r10, r11
    r10 = v5311;

    // 0x1415a0c6d: xor r10, r9
    r10 = t72;

    // 0x1415a0c70: imul r10, r9
    r10 = t73;

    // 0x1415a0c74: mov rcx, r10
    rcx = v5454;

    // 0x1415a0c77: shr rcx, 0x3c
    rcx = t74;

    // 0x1415a0c7b: mov r11, r10
    r11 = v5454;

    // 0x1415a0c7e: shr r11, 0x20
    r11 = t75;

    // 0x1415a0c82: shr r11, cl
    r11 = t76;

    // 0x1415a0c8f: xor rbx, r8
    rbx = t77;

    // 0x1415a0c92: or rbx, rdi
    rbx = t78;

    // 0x1415a0c95: xor r11, r10
    r11 = t79;

    // 0x1415a0c98: imul r11, r9
    r11 = t80;

    // 0x1415a0c9c: xor r11, rdx
    r11 = t81;

    // 0x1415a0ca9: xor rdx, r11
    rdx = t82;

    // 0x1415a0cac: mov r9, r15
    r9 = v5149;

    // 0x1415a0cba: mov r15, qword ptr [rbp - 0x28]
    r15 = v3636;

    // 0x1415a0cc8: add r8, rax
    r8 = v5539;

    // 0x1415a0cd5: sub rcx, r8
    rcx = v5564;

    // 0x1415a0cf0: or rdx, rbx
    rdx = t83;

    // 0x1415a0cf3: setne dil
    rdi = t84;

    // 0x1415a0cf7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2820;

    // 0x1415a0d01: sub r8, rcx
    r8 = v5574;

    // 0x1415a0d0e: add rdx, r8
    rdx = v5647;

    // 0x1415a0d11: add r14, qword ptr [rbp - 0xb8]
    r14 = v2794;

    // 0x1415a0d18: add r14, rsi
    r14 = v5657;

    // 0x1415a0d1b: add r14, rax
    r14 = v5665;

    // 0x1415a0d1e: add r14, rcx
    r14 = v5673;

    // 0x1415a0d36: add r14, rdx
    r14 = v5706;

    // 0x1415a0d40: mov r10, qword ptr [rbp - 0x50]
    r10 = v3499;

    // 0x1415a0d44: or r10, qword ptr [rbp - 0x18]
    r10 = v3398;

    // 0x1415a0d48: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2807;

    // 0x1415a0d4c: mov rsi, qword ptr [rbp - 8]
    rsi = v3146;

    // 0x1415a0d50: sub rdx, rsi
    rdx = v5742;

    // 0x1415a0d64: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2916;

    // 0x1415a0d6e: or r10, qword ptr [rbp - 0x60]
    r10 = v3358;

    // 0x1415a0d7a: mov rax, r15
    rax = v5632;

    // 0x1415a0d7d: or rax, r11
    rax = v5590;

    // 0x1415a0d87: mov rdi, r12
    rdi = v5118;

    // 0x1415a0d8a: or rdi, r9
    rdi = v5526;

    // 0x1415a0d8d: or rdi, rax
    rdi = v5819;

    // 0x1415a0d93: or rdi, rax
    rdi = v5853;

    // 0x1415a0d96: imul rdi, rdx
    rdi = v5746;

    // 0x1415a0d9a: add rdi, rsi
    rdi = v5862;

    // 0x1415a0da1: mov r12, qword ptr [rbp - 0x40]
    r12 = v3014;

    // 0x1415a0da5: mov ecx, r12d
    rcx = t85;

    // 0x1415a0da8: mov rsi, rbx
    rsi = v5623;

    // 0x1415a0dab: and ecx, esi
    rcx = t86;

    // 0x1415a0dad: add ecx, ecx
    rcx = t87;

    // 0x1415a0daf: lea r14d, [r12 + rbx]
    r14 = t88;

    // 0x1415a0db3: mov eax, r14d
    rax = t88;

    // 0x1415a0db6: sub r14d, ecx
    r14 = t89;

    // 0x1415a0db9: mov rdx, r12
    rdx = v5885;

    // 0x1415a0dbc: mov r10, r12
    r10 = v5885;

    // 0x1415a0dbf: shr rdx, 0x1c
    rdx = t90;

    // 0x1415a0dc3: mov rcx, rbx
    rcx = v5623;

    // 0x1415a0dca: and edx, ecx
    rdx = t91;

    // 0x1415a0dcc: mov r11, qword ptr [rbp - 0x88]
    r11 = v4639;

    // 0x1415a0df3: add r11, rbx
    r11 = v5623;

    // 0x1415a0df6: mov rsi, r12
    rsi = v5959;

    // 0x1415a0e05: and eax, ecx
    rax = t92;

    // 0x1415a0e07: and r14d, ecx
    r14 = t93;

    // 0x1415a0e0a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3823;

    // 0x1415a0e1e: mov rdi, r10
    rdi = v5925;

    // 0x1415a0e21: shr rdi, 0x1d
    rdi = t94;

    // 0x1415a0e2b: seta r13b
    r13 = t95;

    // 0x1415a0e34: seta cl
    rcx = t96;

    // 0x1415a0e37: lea eax, [rdi + rsi]
    rax = t97;

    // 0x1415a0e3a: add eax, r13d
    rax = t98;

    // 0x1415a0e3d: mov ebx, eax
    rbx = t98;

    // 0x1415a0e3f: and ebx, r15d
    rbx = t99;

    // 0x1415a0e42: sub eax, edx
    rax = t100;

    // 0x1415a0e44: sub eax, ecx
    rax = t101;

    // 0x1415a0e46: and r15d, eax
    r15 = t102;

    // 0x1415a0e49: shl rax, 0x1d
    rax = t103;

    // 0x1415a0e4d: or r14, rax
    r14 = t104;

    // 0x1415a0e50: mov rsi, r10
    rsi = v5925;

    // 0x1415a0e53: mov r8, r10
    r8 = v5925;

    // 0x1415a0e56: shr r8, 0x39
    r8 = t105;

    // 0x1415a0e5a: mov r10, qword ptr [rbp - 0x20]
    r10 = v2820;

    // 0x1415a0e5e: mov rax, r10
    rax = v6152;

    // 0x1415a0e6c: mov rax, rsi
    rax = v6141;

    // 0x1415a0e6f: shr rax, 0x3a
    rax = t106;

    // 0x1415a0e76: seta sil
    rsi = t107;

    // 0x1415a0e7a: add edi, r13d
    rdi = t108;

    // 0x1415a0e83: sete dil
    rdi = t109;

    // 0x1415a0e87: and r13b, dil
    r13 = t110;

    // 0x1415a0e8a: or r13b, sil
    r13 = t111;

    // 0x1415a0e90: seta bl
    rbx = t112;

    // 0x1415a0e93: add edx, ecx
    rdx = t113;

    // 0x1415a0e95: neg edx
    rdx = t114;

    // 0x1415a0e9d: sete dl
    rdx = t115;

    // 0x1415a0ea0: and cl, dl
    rcx = t116;

    // 0x1415a0ea2: or cl, bl
    rcx = t117;

    // 0x1415a0ea4: add cl, r8b
    rcx = t117;

    // 0x1415a0ea7: add al, r10b
    rax = v6179;

    // 0x1415a0eaa: add al, r13b
    rax = t118;

    // 0x1415a0ead: sub al, cl
    rax = t119;

    // 0x1415a0eb9: and rcx, r14
    rcx = t120;

    // 0x1415a0ebc: movzx eax, al
    rax = t121;

    // 0x1415a0ebf: shl rax, 0x3a
    rax = t122;

    // 0x1415a0ec3: or rcx, rax
    rcx = t123;

    // 0x1415a0ec6: mov rdx, rcx
    rdx = v6331;

    // 0x1415a0ecd: mov r10, qword ptr [rbp - 0x90]
    r10 = v2914;

    // 0x1415a0ee2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2820;

    // 0x1415a0ef6: mov rax, qword ptr [rbp - 8]
    rax = v5979;

    // 0x1415a0efd: add rax, rdx
    rax = t124;

    // 0x1415a0f00: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4661;

    // 0x1415a0f08: add r11, rax
    r11 = v5969;

    // 0x1415a0f0b: sub r12, rax
    r12 = v5959;

    // 0x1415a0f0e: sub r9, rax
    r9 = v6403;

    // 0x1415a0f11: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4723;

    // 0x1415a0f15: or rcx, qword ptr [rbp - 0xa0]
    rcx = v5149;

    // 0x1415a0f1c: mov rax, rcx
    rax = v6451;

    // 0x1415a0f1f: mov rbx, rcx
    rbx = v6451;

    // 0x1415a0f22: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5112;

    // 0x1415a0f26: or rax, rsi
    rax = v6462;

    // 0x1415a0f2d: add r11, rax
    r11 = v6425;

    // 0x1415a0f30: sub r9, rax
    r9 = v6441;

    // 0x1415a0f33: sub r12, rax
    r12 = v6433;

    // 0x1415a0f36: mov r15, qword ptr [rbp - 0x10]
    r15 = v5590;

    // 0x1415a0f3e: add r11, r9
    r11 = v6475;

    // 0x1415a0f41: sub r12, r9
    r12 = v6491;

    // 0x1415a0f49: add r12, r11
    r12 = v6505;

    // 0x1415a0f5d: mov r11, r10
    r11 = v6351;

    // 0x1415a0f6d: mov r8, qword ptr [rbp - 0x30]
    r8 = v2974;

    // 0x1415a0f71: add r8, rcx
    r8 = t125;

    // 0x1415a0f74: add rcx, qword ptr [rbp - 0xc8]
    rcx = t126;

    // 0x1415a0f7b: mov rax, rsi
    rax = v6462;

    // 0x1415a0f7e: or rax, rdi
    rax = v6419;

    // 0x1415a0f81: mov rsi, rbx
    rsi = v6460;

    // 0x1415a0f84: mov r10, rbx
    r10 = v6460;

    // 0x1415a0f87: or r10, rax
    r10 = v6585;

    // 0x1415a0f92: sub rcx, r8
    rcx = v6575;

    // 0x1415a0f95: add r8, rdx
    r8 = v6546;

    // 0x1415a0fa5: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5819;

    // 0x1415a0fb0: add rdx, rcx
    rdx = v6636;

    // 0x1415a0fb7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4431;

    // 0x1415a0fc5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4622;

    // 0x1415a0fcf: or rdx, rax
    rdx = v6680;

    // 0x1415a0fdc: mov r12, qword ptr [rbp - 0x40]
    r12 = v3014;

    // 0x1415a0fe0: mov rdi, r12
    rdi = v6696;

    // 0x1415a0fe3: imul rdi, rax
    rdi = t127;

    // 0x1415a0fe7: or rdx, rbx
    rdx = v6687;

    // 0x1415a0fee: imul rdx, r12
    rdx = v6696;

    // 0x1415a0ff2: mov rcx, rdx
    rcx = v6722;

    // 0x1415a0ff9: imul rdx, rcx
    rdx = t128;

    // 0x1415a1007: imul rcx, r8
    rcx = t129;

    // 0x1415a100b: add rcx, rdi
    rcx = t130;

    // 0x1415a1017: mov rdi, r12
    rdi = v6696;

    // 0x1415a101a: and rdi, r14
    rdi = t131;

    // 0x1415a101d: sub rdi, r12
    rdi = t132;

    // 0x1415a1024: add rdi, r9
    rdi = t133;

    // 0x1415a1027: imul rdi, rax
    rdi = t134;

    // 0x1415a102b: mov rax, r12
    rax = v6696;

    // 0x1415a102e: imul rax, r8
    rax = t135;

    // 0x1415a1032: add rdi, rdx
    rdi = t136;

    // 0x1415a1035: add rax, rdx
    rax = t137;

    // 0x1415a1038: mov rbx, r15
    rbx = v6499;

    // 0x1415a103f: add rcx, rdi
    rcx = v6740;

    // 0x1415a1042: sub rax, rdi
    rax = v6810;

    // 0x1415a1045: mov r15, qword ptr [rbp - 0x28]
    r15 = v5632;

    // 0x1415a104d: add rax, rcx
    rax = v6824;

    // 0x1415a105e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4096;

    // 0x1415a1077: mov r9, qword ptr [rbp - 0x88]
    r9 = v4639;

    // 0x1415a107e: or r10, r9
    r10 = v6879;

    // 0x1415a1081: mov r8, qword ptr [rbp - 0x38]
    r8 = v3040;

    // 0x1415a1085: lea rdi, [rcx + r8]
    rdi = v6875;

    // 0x1415a109b: add r12, rcx
    r12 = v6875;

    // 0x1415a109e: add rax, rdi
    rax = v6869;

    // 0x1415a10a1: sub r12, rdi
    r12 = v6902;

    // 0x1415a10a8: add r12, rax
    r12 = v6910;

    // 0x1415a10b5: mov r8, r11
    r8 = v6553;

    // 0x1415a10bb: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3053;

    // 0x1415a10c2: sub rdx, rax
    rdx = t138;

    // 0x1415a10cf: add rcx, rdx
    rcx = t139;

    // 0x1415a10d2: mov rdx, rbx
    rdx = v6818;

    // 0x1415a10d5: or rdx, qword ptr [rbp - 0x80]
    rdx = v4661;

    // 0x1415a10d9: or rdx, qword ptr [rbp - 0x78]
    rdx = v5112;

    // 0x1415a10dd: or rdx, r15
    rdx = v6840;

    // 0x1415a10e0: or rdx, rsi
    rdx = v6592;

    // 0x1415a10f4: add rcx, rdx
    rcx = v7005;

    // 0x1415a1105: mov rax, qword ptr [rbp - 0x70]
    rax = v3066;

    // 0x1415a1111: mov r11, r13
    r11 = v6644;

    // 0x1415a1114: add rcx, rax
    rcx = v7034;

    // 0x1415a111b: mov rax, r8
    rax = v6940;

    // 0x1415a1122: mov r10, qword ptr [rbp - 0x150]
    r10 = v3079;

    // 0x1415a1129: and r14, r10
    r14 = t140;

    // 0x1415a112f: or rax, r14
    rax = t141;

    // 0x1415a113c: imul rcx, rax
    rcx = t142;

    // 0x1415a114a: imul rsi, rax
    rsi = t143;

    // 0x1415a114e: mov r8, rax
    r8 = v7093;

    // 0x1415a1151: mov rdx, r9
    rdx = v6879;

    // 0x1415a1166: add rax, rcx
    rax = v7102;

    // 0x1415a1177: add rcx, rsi
    rcx = v7108;

    // 0x1415a1184: imul r8, r10
    r8 = t144;

    // 0x1415a1188: lea rdi, [rcx + r10]
    rdi = t145;

    // 0x1415a118c: add r8, rcx
    r8 = t146;

    // 0x1415a118f: mov r13, qword ptr [rbp - 8]
    r13 = v6596;

    // 0x1415a1193: mov rcx, r13
    rcx = v7164;

    // 0x1415a119a: add rax, rcx
    rax = v7126;

    // 0x1415a119d: sub r8, rcx
    r8 = v7156;

    // 0x1415a11a0: sub rdi, rcx
    rdi = v7154;

    // 0x1415a11a3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5590;

    // 0x1415a11ab: add rax, r8
    rax = v7172;

    // 0x1415a11ae: sub rdi, r8
    rdi = v7188;

    // 0x1415a11b1: mov rsi, r15
    rsi = v6840;

    // 0x1415a11b8: add rdi, rax
    rdi = v7202;

    // 0x1415a11c5: mov rax, qword ptr [rbp - 0x158]
    rax = v3092;

    // 0x1415a11d4: add rbx, rax
    rbx = v7234;

    // 0x1415a11e1: mov r8, qword ptr [rbp - 0x118]
    r8 = v2833;

    // 0x1415a1219: sub r14, rcx
    r14 = v7278;

    // 0x1415a1226: mov r8, qword ptr [rbp - 0x160]
    r8 = v3105;

    // 0x1415a122d: imul r10, r8
    r10 = t147;

    // 0x1415a123b: add r8, r15
    r8 = t148;

    // 0x1415a123e: add r8, r14
    r8 = t149;

    // 0x1415a1241: add r10, r14
    r10 = t150;

    // 0x1415a1244: mov r14, r13
    r14 = v7164;

    // 0x1415a124b: sub r10, r14
    r10 = v7320;

    // 0x1415a124e: add r10, r15
    r10 = t151;

    // 0x1415a1251: add rcx, rax
    rcx = v7272;

    // 0x1415a1254: sub r8, r14
    r8 = v7312;

    // 0x1415a1257: add rcx, r14
    rcx = v7350;

    // 0x1415a125e: sub r8, r10
    r8 = v7358;

    // 0x1415a1261: add rcx, r10
    rcx = v7366;

    // 0x1415a1275: add r9, r8
    r9 = v7396;

    // 0x1415a1278: mov rax, qword ptr [rbp - 0x20]
    rax = v2820;

    // 0x1415a12a9: mov r11, qword ptr [rbp - 0x98]
    r11 = v3823;

    // 0x1415a12d5: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3703;

    // 0x1415a12dc: mov rax, qword ptr [rbp - 0x108]
    rax = v4246;

    // 0x1415a12e7: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3799;

    // 0x1415a1311: mov rax, qword ptr [rbp - 0x120]
    rax = v3962;

    // 0x1415a1348: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5714;

    // 0x1415a134f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x1415a1359: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5866;

    // 0x1415a1361: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6525;

    // 0x1415a1369: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6650;

    // 0x1415a1371: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6846;

    // 0x1415a1383: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7013;

    // 0x1415a138e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7046;

    // 0x1415a13b1: mov r12, rsi
    r12 = v7685;

    // 0x1415a13fb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4639;

    // 0x1415a1414: add rax, rdx
    rax = v7890;

    // 0x1415a1425: add rdx, rsi
    rdx = v7896;

    // 0x1415a1432: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3118;

    // 0x1415a1439: imul rcx, rsi
    rcx = t152;

    // 0x1415a143d: add rsi, rdx
    rsi = t153;

    // 0x1415a1440: add rcx, rdx
    rcx = t154;

    // 0x1415a1443: mov r8, qword ptr [rbp - 8]
    r8 = v6596;

    // 0x1415a144b: sub rcx, r8
    rcx = v7950;

    // 0x1415a1458: add rdx, rcx
    rdx = t155;

    // 0x1415a145b: add rax, r8
    rax = v7912;

    // 0x1415a145e: sub rsi, r8
    rsi = v7942;

    // 0x1415a1461: mov r11, qword ptr [rbp - 0x10]
    r11 = v5590;

    // 0x1415a1469: add rax, rdx
    rax = v7982;

    // 0x1415a146c: sub rsi, rdx
    rsi = v7990;

    // 0x1415a146f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5632;

    // 0x1415a1477: add rsi, rax
    rsi = v8004;

    // 0x1415a1482: mov rax, qword ptr [rbp - 0x68]
    rax = v5767;

    // 0x1415a1486: or rax, qword ptr [rbp - 0xa8]
    rax = v2916;

    // 0x1415a148d: or rax, r11
    rax = v8047;

    // 0x1415a1490: mov r8, qword ptr [rbp - 0x78]
    r8 = v5112;

    // 0x1415a1494: or rax, r8
    rax = v8054;

    // 0x1415a1497: or rax, rbx
    rax = v8063;

    // 0x1415a149a: or rax, qword ptr [rbp - 0x50]
    rax = v8070;

    // 0x1415a149e: mov rcx, rax
    rcx = v8077;

    // 0x1415a14a1: mov rax, qword ptr [rbp - 0x170]
    rax = v3131;

    // 0x1415a14a8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6331;

    // 0x1415a14ac: sub rax, rdx
    rax = t156;

    // 0x1415a14af: imul rax, rcx
    rax = v8090;

    // 0x1415a14b3: add rax, rdx
    rax = t157;

    // 0x1415a14d3: mov rsi, rdi
    rsi = v7900;

    // 0x1415a14d6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4752;

    // 0x1415a14dd: sub rdx, rax
    rdx = v8137;

    // 0x1415a14ed: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4723;

    // 0x1415a14f5: add rcx, rax
    rcx = v8131;

    // 0x1415a1502: sub rax, rcx
    rax = v8171;

    // 0x1415a1509: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5202;

    // 0x1415a1510: sub rdx, rcx
    rdx = v8185;

    // 0x1415a1513: sub rdx, rax
    rdx = v8187;

    // 0x1415a1516: mov r9, rdx
    r9 = v8195;

    // 0x1415a1523: add rdx, r9
    rdx = t158;

    // 0x1415a1526: add rax, rcx
    rax = v8163;

    // 0x1415a1529: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5149;

    // 0x1415a1534: add rax, rdx
    rax = v8225;

    // 0x1415a1541: sub rcx, rax
    rcx = v8237;

    // 0x1415a1548: add rcx, rax
    rcx = v8229;

    // 0x1415a1555: sub rax, rcx
    rax = v8259;

    // 0x1415a1558: add rcx, qword ptr [rbp - 0xb8]
    rcx = v2794;

    // 0x1415a1570: add rdx, rax
    rdx = v8279;

    // 0x1415a157b: mov rdx, rsi
    rdx = v8135;

    // 0x1415a157e: mov rax, rsi
    rax = v8135;

    // 0x1415a1599: add rcx, rdx
    rcx = v8320;

    // 0x1415a15a1: sub rdx, rcx
    rdx = v8316;

    // 0x1415a15a4: mov r10, rdx
    r10 = v8334;

    // 0x1415a15b1: lea rsi, [r10 + rdx]
    rsi = v8344;

    // 0x1415a15b9: sub r10, rsi
    r10 = v8342;

    // 0x1415a15c6: add rdi, r10
    rdi = v8360;

    // 0x1415a15d4: sub r10, rdi
    r10 = v8352;

    // 0x1415a15d7: add rdx, r10
    rdx = v8344;

    // 0x1415a15ec: sub r10, rdx
    r10 = v8382;

    // 0x1415a15ef: add r8, r10
    r8 = v8402;

    // 0x1415a15f6: sub r10, r8
    r10 = v8408;

    // 0x1415a1603: add r9, r10
    r9 = v8436;

    // 0x1415a160a: add rax, qword ptr [rbp - 0xb0]
    rax = v3027;

    // 0x1415a1611: add rax, rcx
    rax = v8450;

    // 0x1415a1614: add rax, rsi
    rax = v8458;

    // 0x1415a1617: add rax, rdi
    rax = v8466;

    // 0x1415a161a: add rax, rdx
    rax = v8474;

    // 0x1415a161d: add rax, r8
    rax = v8482;

    // 0x1415a1620: add rax, r9
    rax = v8490;

    // 0x1415a163a: pop rbp
    rbp = v2057;

    // 0x140ad9456: mov rbp, rsp
    rbp = v8537;

    // 0x140ad9460: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140ad9468: mov r10, qword ptr [r12 + 0xf0]
    r10 = v6930;

    // 0x140ad9470: mov r15, qword ptr [r12 + 0x198]
    r15 = v8291;

    // 0x140ad9478: mov r8, r12
    r8 = v7822;

    // 0x140ad949e: mov r14, rcx
    r14 = v8604;

    // 0x140ad94c8: mov rcx, r12
    rcx = v8651;

    // 0x140ad94db: imul rdx, rax
    rdx = v8671;

    // 0x140ad94fd: mov rdi, r10
    rdi = v8561;

    // 0x140ad9507: mov rcx, rdi
    rcx = v8723;

    // 0x140ad950e: mov rdx, rdi
    rdx = v8723;

    // 0x140ad951b: mov rbx, r11
    rbx = v8752;

    // 0x140ad9525: mov r11, r9
    r11 = v8559;

    // 0x140ad9539: mov r9, r10
    r9 = v8561;

    // 0x140ad9543: mov rcx, r9
    rcx = v8797;

    // 0x140ad954a: mov rdi, r9
    rdi = v8797;

    // 0x140ad9557: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x140ad955b: add rcx, rbx
    rcx = t159;

    // 0x140ad957d: mov r13, r11
    r13 = v8773;

    // 0x140ad95bb: mov r11, r10
    r11 = v8561;

    // 0x140ad95cc: mov rcx, r11
    rcx = v8957;

    // 0x140ad95d3: mov rbx, r11
    rbx = v8957;

    // 0x140ad9626: mov rcx, r10
    rcx = v9074;

    // 0x140ad962d: mov rbx, r10
    rbx = v9074;

    // 0x140ad9686: mov rbx, r14
    rbx = v8606;

    // 0x140ad9689: or rbx, rsi
    rbx = v9194;

    // 0x140ad968f: sub r9, r11
    r9 = v9205;

    // 0x140ad9692: imul r9, rbx
    r9 = v9213;

    // 0x140ad9699: add rax, r11
    rax = v9225;

    // 0x140ad96b0: mov r9, r8
    r9 = v8869;

    // 0x140ad96e4: add r9, rbx
    r9 = v9308;

    // 0x140ad96e7: mov rdi, qword ptr [rbp - 8]
    rdi = v8636;

    // 0x140ad96eb: imul r9, rdi
    r9 = v9320;

    // 0x140ad9710: imul r14, rsi
    r14 = v9355;

    // 0x140ad9726: mov r11, r12
    r11 = v8651;

    // 0x140ad974c: imul rbx, rdx
    rbx = v9406;

    // 0x140ad9795: add rcx, r11
    rcx = v9522;

    // 0x140ad9798: mov rax, rdi
    rax = v9328;

    // 0x140ad979b: imul rcx, rdi
    rcx = v9530;

    // 0x140ad97c3: imul r10, rsi
    r10 = v9556;

    // 0x140ad97e4: imul r9, rdx
    r9 = v9595;

    // 0x140ad97fc: mov rdi, r15
    rdi = v8563;

    // 0x140ad981f: imul r10, rax
    r10 = v9691;

    // 0x140ad9847: mov r11, qword ptr [rbp - 0x78]
    r11 = v7822;

    // 0x140ad984b: mov r8, qword ptr [r11 + 0xc0]
    r8 = v2390;

    // 0x140ad986c: mov rax, r8
    rax = v9782;

    // 0x140ad986f: imul r9, rdx
    r9 = v9741;

    // 0x140ad9873: mov r8, qword ptr [r11 + 0x50]
    r8 = v7724;

    // 0x140ad9877: mov rdx, r11
    rdx = v9749;

    // 0x140ad9884: mov r11, r8
    r11 = v9796;

    // 0x140ad988e: mov rcx, r11
    rcx = v9811;

    // 0x140ad9895: mov rbx, r11
    rbx = v9811;

    // 0x140ad98b0: mov r15, rbx
    r15 = v9866;

    // 0x140ad98bd: mov r11, r8
    r11 = v9796;

    // 0x140ad98c7: mov rcx, r11
    rcx = v9883;

    // 0x140ad98ce: mov r9, r11
    r9 = v9883;

    // 0x140ad98e5: mov r14, r8
    r14 = v9796;

    // 0x140ad98ef: mov rcx, r14
    rcx = v9930;

    // 0x140ad98f6: mov r11, r14
    r11 = v9930;

    // 0x140ad98fd: shr r11, cl
    r11 = v9945;

    // 0x140ad9918: mov rbx, r8
    rbx = v9796;

    // 0x140ad9922: mov rcx, rbx
    rcx = v9992;

    // 0x140ad9929: mov r14, rbx
    r14 = v9992;

    // 0x140ad9930: shr r14, cl
    r14 = v10007;

    // 0x140ad9987: mov rcx, r8
    rcx = v10110;

    // 0x140ad998e: mov r14, r8
    r14 = v10110;

    // 0x140ad99b9: mov r15, rcx
    r15 = v10171;

    // 0x140ad99c0: mov r13, qword ptr [rdx + 0x88]
    r13 = v7737;

    // 0x140ad99d1: mov r9, r13
    r9 = v10191;

    // 0x140ad99d4: xor r9, rbx
    r9 = t160;

    // 0x140ad99d7: imul r9, rbx
    r9 = t161;

    // 0x140ad99db: mov rcx, r9
    rcx = v10204;

    // 0x140ad99de: shr rcx, 0x3c
    rcx = t162;

    // 0x140ad99e2: mov r8, r9
    r8 = v10204;

    // 0x140ad99e5: shr r8, 0x20
    r8 = t163;

    // 0x140ad99e9: shr r8, cl
    r8 = t164;

    // 0x140ad99ec: xor r8, r9
    r8 = t165;

    // 0x140ad99f9: mov r12, r13
    r12 = v10191;

    // 0x140ad99fc: xor r12, r14
    r12 = t166;

    // 0x140ad99ff: imul r12, r14
    r12 = t167;

    // 0x140ad9a03: mov rcx, r12
    rcx = v10251;

    // 0x140ad9a06: shr rcx, 0x3c
    rcx = t168;

    // 0x140ad9a0a: mov r9, r12
    r9 = v10251;

    // 0x140ad9a0d: shr r9, 0x20
    r9 = t169;

    // 0x140ad9a11: shr r9, cl
    r9 = t170;

    // 0x140ad9a14: imul r8, rbx
    r8 = t171;

    // 0x140ad9a18: xor r9, r12
    r9 = t172;

    // 0x140ad9a1b: imul r9, r14
    r9 = t173;

    // 0x140ad9a1f: xor r8, r9
    r8 = t174;

    // 0x140ad9a2c: mov r11, r13
    r11 = v10191;

    // 0x140ad9a33: xor r11, r14
    r11 = t175;

    // 0x140ad9a36: imul r11, r14
    r11 = t176;

    // 0x140ad9a3a: mov rcx, r11
    rcx = v10324;

    // 0x140ad9a3d: shr rcx, 0x3c
    rcx = t177;

    // 0x140ad9a41: mov r12, r11
    r12 = v10324;

    // 0x140ad9a44: shr r12, 0x20
    r12 = t178;

    // 0x140ad9a48: shr r12, cl
    r12 = t179;

    // 0x140ad9a55: xor rbx, r8
    rbx = t180;

    // 0x140ad9a58: xor r12, r11
    r12 = t181;

    // 0x140ad9a5b: imul r12, r14
    r12 = t182;

    // 0x140ad9a63: mov rdx, qword ptr [rbp - 8]
    rdx = v8636;

    // 0x140ad9a76: sub r8, r10
    r8 = v10388;

    // 0x140ad9a80: imul r8, rax
    r8 = v10390;

    // 0x140ad9a84: xor r12, r9
    r12 = t183;

    // 0x140ad9a93: xor r14, r12
    r14 = t184;

    // 0x140ad9a96: sete al
    rax = t185;

    // 0x140ad9aaa: xor r13, r11
    r13 = t186;

    // 0x140ad9aad: imul r13, r11
    r13 = t187;

    // 0x140ad9ab1: mov rcx, r13
    rcx = v10460;

    // 0x140ad9ab4: shr rcx, 0x3c
    rcx = t188;

    // 0x140ad9ab8: mov r12, r13
    r12 = v10460;

    // 0x140ad9abb: shr r12, 0x20
    r12 = t189;

    // 0x140ad9abf: shr r12, cl
    r12 = t190;

    // 0x140ad9ac2: xor r12, r13
    r12 = t191;

    // 0x140ad9ac5: imul r12, r11
    r12 = t192;

    // 0x140ad9ac9: xor r12, r9
    r12 = t193;

    // 0x140ad9ad6: xor rax, r12
    rax = t194;

    // 0x140ad9ad9: or rax, rbx
    rax = t195;

    // 0x140ad9ae5: or r14, rax
    r14 = t196;

    // 0x140ad9ae8: setne cl
    rcx = t197;

    // 0x140ad9af2: mov r9, rcx
    r9 = v10559;

    // 0x140ad9aff: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8561;

    // 0x140ad9b06: mov rdx, rbx
    rdx = v10570;

    // 0x140ad9b10: mov rcx, rdx
    rcx = v10581;

    // 0x140ad9b17: mov r11, rdx
    r11 = v10581;

    // 0x140ad9b3e: add r8, r10
    r8 = v10411;

    // 0x140ad9b41: mov rax, r11
    rax = v10639;

    // 0x140ad9b58: add r15, r8
    r15 = v10657;

    // 0x140ad9b65: mov r10, rbx
    r10 = v10570;

    // 0x140ad9b68: mov rax, rbx
    rax = v10570;

    // 0x140ad9b72: mov rcx, rax
    rcx = v10710;

    // 0x140ad9b79: mov rdx, rax
    rdx = v10710;

    // 0x140ad9b90: mov r9, rbx
    r9 = v10570;

    // 0x140ad9b9a: mov rcx, r9
    rcx = v10757;

    // 0x140ad9ba1: mov rax, r9
    rax = v10757;

    // 0x140ad9bc3: mov r8, rbx
    r8 = v10570;

    // 0x140ad9bcd: mov rcx, r8
    rcx = v10819;

    // 0x140ad9bd4: mov r9, r8
    r9 = v10819;

    // 0x140ad9c04: mov r11, qword ptr [rbp - 0x60]
    r11 = v8563;

    // 0x140ad9c22: imul r8, rdi
    r8 = v10897;

    // 0x140ad9c26: mov r14, r8
    r14 = v10918;

    // 0x140ad9c3c: mov rsi, r10
    rsi = v10699;

    // 0x140ad9c46: mov rcx, rsi
    rcx = v10951;

    // 0x140ad9c4d: mov rdi, rsi
    rdi = v10951;

    // 0x140ad9c73: mov r9, rdx
    r9 = v11015;

    // 0x140ad9c80: mov rdi, r10
    rdi = v10699;

    // 0x140ad9c8a: mov rcx, rdi
    rcx = v11030;

    // 0x140ad9c91: mov rdx, rdi
    rdx = v11030;

    // 0x140ad9cb8: mov r13, r8
    r13 = v10918;

    // 0x140ad9cd7: mov r8, rcx
    r8 = v11128;

    // 0x140ad9cda: mov rdi, rcx
    rdi = v11128;

    // 0x140ad9ce4: mov rcx, r8
    rcx = v11145;

    // 0x140ad9ceb: mov rsi, r8
    rsi = v11145;

    // 0x140ad9d13: mov r8, rdi
    r8 = v11136;

    // 0x140ad9d1d: mov rcx, r8
    rcx = v11206;

    // 0x140ad9d24: mov rdx, r8
    rdx = v11206;

    // 0x140ad9d42: mov r8, rdi
    r8 = v11136;

    // 0x140ad9d45: mov r12, rdi
    r12 = v11136;

    // 0x140ad9d4f: mov rcx, r8
    rcx = v11266;

    // 0x140ad9d56: mov r10, r8
    r10 = v11266;

    // 0x140ad9d8b: mov r10, qword ptr [rbp - 0x50]
    r10 = v9384;

    // 0x140ad9d92: lea r8, [r14 + r13]
    r8 = v11113;

    // 0x140ad9dad: imul rdi, rax
    rdi = v11358;

    // 0x140ad9db4: mov rax, qword ptr [rbp - 0x78]
    rax = v7822;

    // 0x140ad9db8: mov rcx, qword ptr [rax]
    rcx = v7683;

    // 0x140ad9dbf: mov rcx, qword ptr [rax + 8]
    rcx = v7698;

    // 0x140ad9dca: mov rcx, qword ptr [rax + 0x48]
    rcx = v7711;

    // 0x140ad9dd2: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140ad9de0: mov rcx, qword ptr [rax + 0x120]
    rcx = v7224;

    // 0x140ad9dee: mov rsi, qword ptr [rax + 0x150]
    rsi = v7408;

    // 0x140ad9dfc: mov rcx, qword ptr [rax + 0x158]
    rcx = v8026;

    // 0x140ad9e07: mov rcx, qword ptr [rax + 0x170]
    rcx = v8102;

    // 0x140ad9e1f: mov rax, qword ptr [rbp - 0x10]
    rax = v8691;

    // 0x140ad9e23: mov rax, qword ptr [rcx + rax]
    rax = v3079;

    // 0x140ad9e38: mov rax, r12
    rax = v11257;

    // 0x140ad9e3b: mov r9, r12
    r9 = v11257;

    // 0x140ad9e4c: mov rcx, rax
    rcx = v11539;

    // 0x140ad9e53: mov r13, rax
    r13 = v11539;

    // 0x140ad9e67: mov r12, qword ptr [rbp - 0x28]
    r12 = v9241;

    // 0x140ad9e95: mov r11, qword ptr [rbp - 0x20]
    r11 = v9453;

    // 0x140ad9e99: mov rax, qword ptr [rax + r11]
    rax = v11457;

    // 0x140ad9ea7: mov r12, rcx
    r12 = v11642;

    // 0x140ad9ebb: mov rcx, r9
    rcx = v11655;

    // 0x140ad9ec2: mov r13, r9
    r13 = v11655;

    // 0x140ad9ee4: mov rax, r13
    rax = v11715;

    // 0x140ad9eee: sub rax, r14
    rax = v11743;

    // 0x140ad9f19: add rax, rcx
    rax = v11795;

    // 0x140ad9f20: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11500;

    // 0x140ad9f24: mov ecx, esi
    rcx = t198;

    // 0x140ad9f26: and ecx, 0xc70329ba
    rcx = t199;

    // 0x140ad9f2c: add rcx, rcx
    rcx = t200;

    // 0x140ad9f39: lea rax, [rsi + rdx]
    rax = t201;

    // 0x140ad9f3d: mov r8, rax
    r8 = v11849;

    // 0x140ad9f40: sub rax, rcx
    rax = t202;

    // 0x140ad9f4d: and r8, r9
    r8 = t203;

    // 0x140ad9f50: mov rdi, rsi
    rdi = v11826;

    // 0x140ad9f53: shr rdi, 0x21
    rdi = t204;

    // 0x140ad9f57: mov rcx, rsi
    rcx = v11826;

    // 0x140ad9f5a: shr rcx, 0x20
    rcx = t205;

    // 0x140ad9f5e: and ecx, 0x6dbefecb
    rcx = t206;

    // 0x140ad9f67: adc edi, 0
    rdi = t207;

    // 0x140ad9f6a: and rax, r9
    rax = t208;

    // 0x140ad9f6d: mov r12, r9
    r12 = v11861;

    // 0x140ad9f73: sbb edi, ecx
    rdi = t209;

    // 0x140ad9f75: add edi, 0x36df7f65
    rdi = t210;

    // 0x140ad9f7b: shl rdi, 0x21
    rdi = t211;

    // 0x140ad9f7f: or rdi, rax
    rdi = t212;

    // 0x140ad9f82: mov r14, rdi
    r14 = v11955;

    // 0x140ad9f98: add rax, rdi
    rax = v11955;

    // 0x140ad9f9b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8563;

    // 0x140ad9fa7: mov rbx, qword ptr [rbp - 0x80]
    rbx = v11418;

    // 0x140ad9fb5: add r8, r8
    r8 = v12005;

    // 0x140ad9fc6: mov r11, rdx
    r11 = v12022;

    // 0x140ad9fcc: sub rdx, r8
    rdx = v12022;

    // 0x140ad9fcf: mov r9, rbx
    r9 = v12001;

    // 0x140ada01f: sub r15, rdi
    r15 = t213;

    // 0x140ada022: add r9, r15
    r9 = t214;

    // 0x140ada025: imul r9, qword ptr [rbp - 0x70]
    r9 = v12172;

    // 0x140ada02a: add rax, r9
    rax = t215;

    // 0x140ada037: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11405;

    // 0x140ada03e: imul rcx, rdx
    rcx = t216;

    // 0x140ada042: add rcx, r15
    rcx = t217;

    // 0x140ada045: sub rcx, r9
    rcx = t218;

    // 0x140ada048: add rdx, r15
    rdx = t219;

    // 0x140ada04b: sub rdx, r9
    rdx = t220;

    // 0x140ada04e: add r15, qword ptr [rbp - 0x40]
    r15 = t221;

    // 0x140ada052: sub r15, r9
    r15 = t222;

    // 0x140ada055: mov r13, qword ptr [rbp - 0xa0]
    r13 = v10610;

    // 0x140ada060: add rax, rcx
    rax = v12184;

    // 0x140ada063: sub rdx, rcx
    rdx = v12224;

    // 0x140ada066: sub r15, rcx
    r15 = v12240;

    // 0x140ada069: mov r14, qword ptr [rbp - 0x90]
    r14 = v11061;

    // 0x140ada070: mov rcx, r14
    rcx = v12278;

    // 0x140ada073: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10905;

    // 0x140ada07a: or rcx, rbx
    rcx = v12282;

    // 0x140ada081: imul rdx, rcx
    rdx = v12262;

    // 0x140ada085: add rax, rdx
    rax = t223;

    // 0x140ada088: sub r15, rdx
    r15 = t224;

    // 0x140ada08b: mov rcx, qword ptr [rbp - 8]
    rcx = v11686;

    // 0x140ada08f: mov r10, qword ptr [rbp - 0x18]
    r10 = v11366;

    // 0x140ada093: or rcx, r10
    rcx = v12324;

    // 0x140ada09a: imul r15, rcx
    r15 = v12314;

    // 0x140ada09e: add r15, rax
    r15 = t225;

    // 0x140ada0b8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8877;

    // 0x140ada0d3: mov r12, qword ptr [rbp - 0x80]
    r12 = v11418;

    // 0x140ada0da: sub rsi, r8
    rsi = v12393;

    // 0x140ada0e6: mov r9, rsi
    r9 = v12403;

    // 0x140ada0ef: mov r11, rsi
    r11 = v12422;

    // 0x140ada125: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9642;

    // 0x140ada12c: mov r11, qword ptr [rbp - 0xf0]
    r11 = v9840;

    // 0x140ada145: add rsi, r9
    rsi = v12525;

    // 0x140ada148: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8835;

    // 0x140ada14c: sub rdx, rax
    rdx = t226;

    // 0x140ada152: sub rsi, rcx
    rsi = v12533;

    // 0x140ada155: sub rdx, rcx
    rdx = v12543;

    // 0x140ada158: add rax, rcx
    rax = v12551;

    // 0x140ada15b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10398;

    // 0x140ada15f: imul rsi, rdi
    rsi = v12559;

    // 0x140ada163: sub rdx, rsi
    rdx = t227;

    // 0x140ada166: mov rcx, rdx
    rcx = v12589;

    // 0x140ada179: mov rdx, rbx
    rdx = v12282;

    // 0x140ada17f: or rdx, r14
    rdx = v12619;

    // 0x140ada182: or rdx, r13
    rdx = v12626;

    // 0x140ada185: or rdx, qword ptr [rbp - 8]
    rdx = v12633;

    // 0x140ada189: imul rcx, rdx
    rcx = v12597;

    // 0x140ada18d: add rsi, rcx
    rsi = t228;

    // 0x140ada194: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11500;

    // 0x140ada198: sub r12, rcx
    r12 = t229;

    // 0x140ada19b: mov rax, rdi
    rax = v12583;

    // 0x140ada1a1: imul rdx, r12
    rdx = v12672;

    // 0x140ada1a5: add rdx, rcx
    rdx = t230;

    // 0x140ada1b6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10191;

    // 0x140ada1ba: imul r8, rdi
    r8 = t231;

    // 0x140ada1be: mov r9, r13
    r9 = v12248;

    // 0x140ada1c1: mov r12, r13
    r12 = v12248;

    // 0x140ada1c4: or r9, rax
    r9 = v12680;

    // 0x140ada1c7: imul r9, rdi
    r9 = v12705;

    // 0x140ada1d5: mov rcx, r9
    rcx = v12722;

    // 0x140ada1d8: imul rcx, r10
    rcx = t232;

    // 0x140ada1dc: add rcx, r8
    rcx = t233;

    // 0x140ada1df: imul r9, rsi
    r9 = t234;

    // 0x140ada1ed: imul rsi, rdi
    rsi = t235;

    // 0x140ada1f1: imul rdi, r10
    rdi = t236;

    // 0x140ada1f5: add rsi, r9
    rsi = t237;

    // 0x140ada1f8: add rdi, r9
    rdi = t238;

    // 0x140ada1fb: mov r13, qword ptr [rbp - 0x28]
    r13 = v12284;

    // 0x140ada1ff: imul rsi, r13
    rsi = v12756;

    // 0x140ada203: add rcx, rsi
    rcx = t239;

    // 0x140ada206: sub rdi, rsi
    rdi = t240;

    // 0x140ada209: mov r14, qword ptr [rbp - 0x20]
    r14 = v12326;

    // 0x140ada20d: imul rdi, r14
    rdi = v12786;

    // 0x140ada211: add rdi, rcx
    rdi = t241;

    // 0x140ada222: mov rax, qword ptr [rbp - 0x98]
    rax = v8561;

    // 0x140ada229: mov r9, rax
    r9 = v12821;

    // 0x140ada233: mov rcx, r9
    rcx = v12832;

    // 0x140ada23a: mov r8, r9
    r8 = v12832;

    // 0x140ada251: mov r10, rax
    r10 = v12821;

    // 0x140ada25b: mov rcx, r10
    rcx = v12879;

    // 0x140ada262: mov r11, r10
    r11 = v12879;

    // 0x140ada2ba: sete bl
    rbx = t242;

    // 0x140ada2bd: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10438;

    // 0x140ada2c4: and r8d, ebx
    r8 = t243;

    // 0x140ada2c7: mov r9, qword ptr [rbp - 0x128]
    r9 = v9138;

    // 0x140ada2d5: or r9, qword ptr [rbp - 0x130]
    r9 = v12990;

    // 0x140ada2dc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v8604;

    // 0x140ada2e3: or r8, rdi
    r8 = v12981;

    // 0x140ada2e6: mov r11, r13
    r11 = v12772;

    // 0x140ada2e9: or r8, r13
    r8 = t244;

    // 0x140ada2ec: or r9, r8
    r9 = t245;

    // 0x140ada2f3: imul r9, r8
    r9 = t246;

    // 0x140ada2fe: sub rsi, r9
    rsi = t247;

    // 0x140ada301: add r9, rcx
    r9 = t248;

    // 0x140ada30e: add rcx, r9
    rcx = t249;

    // 0x140ada311: imul rsi, r14
    rsi = v13043;

    // 0x140ada315: add rcx, rsi
    rcx = t250;

    // 0x140ada31c: mov r13, qword ptr [rbp - 0x60]
    r13 = v8563;

    // 0x140ada325: mov rsi, rdi
    rsi = v13004;

    // 0x140ada32b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11431;

    // 0x140ada332: sub rdi, rax
    rdi = t251;

    // 0x140ada33d: mov r8, r10
    r8 = v13119;

    // 0x140ada340: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11366;

    // 0x140ada344: or r8, rsi
    r8 = v13128;

    // 0x140ada34a: or r8, r12
    r8 = v13137;

    // 0x140ada34d: mov rcx, qword ptr [rbp - 8]
    rcx = v11686;

    // 0x140ada351: or r8, rcx
    r8 = v13144;

    // 0x140ada354: imul r8, rdi
    r8 = v13109;

    // 0x140ada358: add r8, rax
    r8 = t252;

    // 0x140ada35b: mov rax, qword ptr [rbp - 0xc8]
    rax = v11444;

    // 0x140ada362: imul rsi, rax
    rsi = v13172;

    // 0x140ada370: imul r11, rsi
    r11 = t253;

    // 0x140ada374: add r11, rax
    r11 = t254;

    // 0x140ada381: imul rbx, rax
    rbx = t255;

    // 0x140ada38f: imul r9, rsi
    r9 = t256;

    // 0x140ada393: add r9, rbx
    r9 = t257;

    // 0x140ada39a: add r9, r11
    r9 = v13184;

    // 0x140ada3a7: mov rax, qword ptr [rbp - 0xc0]
    rax = v11457;

    // 0x140ada3b2: imul r12, r14
    r12 = v13228;

    // 0x140ada3b9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11470;

    // 0x140ada3ce: mov r14, r13
    r14 = v13092;

    // 0x140ada3df: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v11629;

    // 0x140ada3f0: mov r13, rbx
    r13 = v13304;

    // 0x140ada406: mov r11, rdi
    r11 = v13293;

    // 0x140ada421: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7822;

    // 0x140ada425: mov r14, qword ptr [rbp - 0x48]
    r14 = v11807;

    // 0x140ada430: mov r15, qword ptr [rbp - 0x58]
    r15 = v12651;

    // 0x140ada43c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12800;

    // 0x140ada447: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13073;

    // 0x140ada467: mov r12, rcx
    r12 = v13389;

    // 0x140ada476: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10610;

    // 0x140ada47d: or r10, rbx
    r10 = v13530;

    // 0x140ada48a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11470;

    // 0x140ada499: add rdx, rsi
    rdx = v13523;

    // 0x140ada49f: mov r11, qword ptr [rbp - 0x70]
    r11 = v10398;

    // 0x140ada4a3: imul rsi, r11
    rsi = v13567;

    // 0x140ada4aa: mov rcx, rdi
    rcx = v13293;

    // 0x140ada4b0: mov r8, qword ptr [rbp - 0x28]
    r8 = v12284;

    // 0x140ada4b4: imul rcx, r8
    rcx = v13591;

    // 0x140ada4b8: mov rdi, rax
    rdi = v13543;

    // 0x140ada4c4: mov r9, qword ptr [rbp - 0x20]
    r9 = v12326;

    // 0x140ada4c8: imul rdi, r9
    rdi = v13623;

    // 0x140ada4d7: mov r10, rbx
    r10 = v13530;

    // 0x140ada4da: or r8, rbx
    r8 = v13599;

    // 0x140ada4dd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11483;

    // 0x140ada4e4: sub rcx, rsi
    rcx = t258;

    // 0x140ada4e7: imul rcx, r8
    rcx = v13667;

    // 0x140ada4ee: sub rax, rcx
    rax = t259;

    // 0x140ada4f1: imul rax, r9
    rax = v13687;

    // 0x140ada4f5: add rcx, rsi
    rcx = t260;

    // 0x140ada4f8: add rcx, rax
    rcx = t261;

    // 0x140ada50d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11392;

    // 0x140ada52c: sub rdx, rax
    rdx = v13728;

    // 0x140ada540: mov r9, qword ptr [rbp - 0x88]
    r9 = v10905;

    // 0x140ada547: imul rsi, r9
    rsi = v13770;

    // 0x140ada55b: add rsi, rax
    rsi = v13788;

    // 0x140ada56b: mov rbx, qword ptr [rbp - 8]
    rbx = v11686;

    // 0x140ada573: add rax, rdi
    rax = v13820;

    // 0x140ada597: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10171;

    // 0x140ada5b7: add rdx, rcx
    rdx = v13886;

    // 0x140ada5ba: imul rdx, r11
    rdx = v13888;

    // 0x140ada5d3: sub rcx, rsi
    rcx = v13900;

    // 0x140ada5e3: imul rdi, r9
    rdi = v13926;

    // 0x140ada5ff: sub rcx, r9
    rcx = v13938;

    // 0x140ada60f: imul r10, qword ptr [rbp - 0x18]
    r10 = v13970;

    // 0x140ada61e: add rax, qword ptr [rbp - 0x140]
    rax = v9751;

    // 0x140ada628: add rax, rsi
    rax = v14010;

    // 0x140ada62e: add rax, r9
    rax = v14026;

    // 0x140ada634: add rax, rcx
    rax = v14042;

    // 0x140ada64e: pop rbp
    rbp = v8532;

    // 0x1403d8fef: mov rsp, r12
    rsp = v13498;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12348;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13415;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12693;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7724;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13439;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13452;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13164;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7761;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7774;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13216;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7244;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13236;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13637;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13707;

    // 0x14038d0ae: pop rax
    rax = v14188;

    // 0x14038d0c9: pop rax
    rax = v14418;

    // 0x14038d18b: pop rbx
    rbx = v14152;

    // 0x14038d18c: pop rax
    rax = v14465;

    // 0x14016d892: mov rax, qword ptr [r12]
    rax = v14814;

    // 0x1406c4f96: mov rbp, rsp
    rbp = v14920;

    // 0x1406c4fa0: mov rax, qword ptr [r12 + 0xa8]
    rax = v14452;

    // 0x1406c4fa8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v14543;

    // 0x1406c4fb4: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v14881;

    // 0x1406c4fd0: mov r11, r12
    r11 = v14810;

    // 0x1406c4fd3: mov rsi, rax
    rsi = v14942;

    // 0x1406c4fdc: mov r12, rsi
    r12 = v14974;

    // 0x1406c4ff9: mov rdi, rcx
    rdi = v15002;

    // 0x1406c4ffc: mov r8, rcx
    r8 = v15002;

    // 0x1406c4fff: xor rdi, rsi
    rdi = v15004;

    // 0x1406c5006: mov rcx, rdi
    rcx = v15017;

    // 0x1406c500d: mov rdx, rdi
    rdx = v15017;

    // 0x1406c5021: mov r14, r8
    r14 = v15008;

    // 0x1406c5024: xor r14, rbx
    r14 = v15046;

    // 0x1406c502b: mov rcx, r14
    rcx = v15057;

    // 0x1406c5032: mov r13, r14
    r13 = v15057;

    // 0x1406c5068: mov rdi, r8
    rdi = v15008;

    // 0x1406c506b: xor rdi, rdx
    rdi = v15124;

    // 0x1406c5072: mov rcx, rdi
    rcx = v15146;

    // 0x1406c5079: mov rbx, rdi
    rbx = v15146;

    // 0x1406c50a0: or rcx, rsi
    rcx = v15117;

    // 0x1406c50b7: mov rdi, r8
    rdi = v15008;

    // 0x1406c50ba: xor rdi, rsi
    rdi = v15240;

    // 0x1406c50c1: mov rcx, rdi
    rcx = v15251;

    // 0x1406c50c8: mov rbx, rdi
    rbx = v15251;

    // 0x1406c50f7: imul r9, rcx
    r9 = v14994;

    // 0x1406c50fb: mov rbx, rcx
    rbx = v15322;

    // 0x1406c5146: mov rcx, r8
    rcx = v15389;

    // 0x1406c5150: mov r13, r10
    r13 = v14968;

    // 0x1406c515e: mov r9, qword ptr [r11]
    r9 = v14847;

    // 0x1406c5168: mov r9, qword ptr [r11 + 8]
    r9 = v14102;

    // 0x1406c5173: mov r9, qword ptr [r11 + 0x30]
    r9 = v14108;

    // 0x1406c517b: mov r9, qword ptr [r11 + 0x48]
    r9 = v14112;

    // 0x1406c5186: mov r9, qword ptr [r11 + 0x50]
    r9 = v14114;

    // 0x1406c518e: mov r9, qword ptr [r11 + 0x88]
    r9 = v14122;

    // 0x1406c519c: mov r9, qword ptr [r11 + 0xc0]
    r9 = v14527;

    // 0x1406c51aa: mov r10, qword ptr [r11 + 0xe8]
    r10 = v14132;

    // 0x1406c51b8: mov r10, qword ptr [r11 + 0x100]
    r10 = v14138;

    // 0x1406c51c6: mov r10, qword ptr [r11 + 0x120]
    r10 = v14144;

    // 0x1406c51d4: mov r10, qword ptr [r11 + 0x158]
    r10 = v14154;

    // 0x1406c51e2: mov r14, qword ptr [r11 + 0x170]
    r14 = v14158;

    // 0x1406c51f0: mov r10, qword ptr [r11 + 0x198]
    r10 = v14866;

    // 0x1406c5202: mov rcx, r9
    rcx = v15504;

    // 0x1406c5225: imul rdi, rbx
    rdi = v15635;

    // 0x1406c5229: mov rdx, r8
    rdx = v15389;

    // 0x1406c5232: mov r11, r13
    r11 = v15409;

    // 0x1406c526b: mov r13, r12
    r13 = v14990;

    // 0x1406c527e: mov r12, rbx
    r12 = v15333;

    // 0x1406c5281: imul rcx, rbx
    rcx = v15703;

    // 0x1406c5285: mov r9, r8
    r9 = v15389;

    // 0x1406c528e: mov r10, rsi
    r10 = v15366;

    // 0x1406c5295: imul rdx, rbx
    rdx = v15732;

    // 0x1406c52a0: mov rbx, r8
    rbx = v15389;

    // 0x1406c52b2: add rdi, rbx
    rdi = v15810;

    // 0x1406c5309: sub rcx, rbx
    rcx = v15921;

    // 0x1406c531d: mov rsi, qword ptr [rdx + rdi]
    rsi = v7528;

    // 0x1406c5364: mov r13, rsi
    r13 = v15951;

    // 0x1406c536e: mov rcx, r13
    rcx = v16032;

    // 0x1406c5375: mov r11, r13
    r11 = v16032;

    // 0x1406c539d: mov r9, rsi
    r9 = v15951;

    // 0x1406c53a7: mov rcx, r9
    rcx = v16093;

    // 0x1406c53ae: mov r13, r9
    r13 = v16093;

    // 0x1406c53bf: imul rbx, r12
    rbx = v15972;

    // 0x1406c53d4: add rax, r8
    rax = v16139;

    // 0x1406c5401: mov rax, rsi
    rax = v15951;

    // 0x1406c540f: mov rcx, rax
    rcx = v16236;

    // 0x1406c5416: mov r13, rax
    r13 = v16236;

    // 0x1406c545e: mov rcx, rsi
    rcx = v16337;

    // 0x1406c5465: mov r13, rsi
    r13 = v16337;

    // 0x1406c54a8: sub r14, r8
    r14 = v16444;

    // 0x1406c54bc: add rcx, rdi
    rcx = v16462;

    // 0x1406c54bf: mov rsi, rcx
    rsi = v16474;

    // 0x1406c54dc: mov r13, r15
    r13 = v14957;

    // 0x1406c5503: mov r10, qword ptr [rbp - 0x18]
    r10 = v15867;

    // 0x1406c550b: add rdi, rdx
    rdi = v16532;

    // 0x1406c5518: mov r8, qword ptr [rbp - 0x98]
    r8 = v15880;

    // 0x1406c551f: mov r9, r8
    r9 = v16556;

    // 0x1406c5522: xor r9, rdx
    r9 = v16554;

    // 0x1406c5529: mov rcx, r9
    rcx = v16567;

    // 0x1406c5530: mov rax, r9
    rax = v16567;

    // 0x1406c5547: mov r14, r8
    r14 = v16556;

    // 0x1406c554a: xor r14, rbx
    r14 = v16603;

    // 0x1406c5551: mov rcx, r14
    rcx = v16614;

    // 0x1406c5558: mov r9, r14
    r9 = v16614;

    // 0x1406c557a: mov r14, r8
    r14 = v16556;

    // 0x1406c557d: xor r14, rdx
    r14 = v16665;

    // 0x1406c5584: mov rcx, r14
    rcx = v16676;

    // 0x1406c558b: mov r12, r14
    r12 = v16676;

    // 0x1406c5592: shr r12, cl
    r12 = v16691;

    // 0x1406c55c3: mov r14, r8
    r14 = v16556;

    // 0x1406c55c6: xor r14, r9
    r14 = v16742;

    // 0x1406c55cd: mov rcx, r14
    rcx = v16753;

    // 0x1406c55d4: mov r12, r14
    r12 = v16753;

    // 0x1406c5611: mov r14, r8
    r14 = v16556;

    // 0x1406c5614: xor r14, rdx
    r14 = v16840;

    // 0x1406c561b: mov rcx, r14
    rcx = v16851;

    // 0x1406c5622: mov r12, r14
    r12 = v16851;

    // 0x1406c5654: mov r14, qword ptr [rbp - 0x50]
    r14 = v15008;

    // 0x1406c5658: xor r14, rax
    r14 = v16917;

    // 0x1406c565f: mov rcx, r14
    rcx = v16928;

    // 0x1406c5666: mov rdx, r14
    rdx = v16928;

    // 0x1406c5686: sub rdx, rbx
    rdx = v16986;

    // 0x1406c56a0: mov r12, qword ptr [rbp - 0x28]
    r12 = v15478;

    // 0x1406c56a4: mov r9, r12
    r9 = v17017;

    // 0x1406c56ae: mov rcx, r9
    rcx = v17028;

    // 0x1406c56b5: mov r8, r9
    r8 = v17028;

    // 0x1406c56bf: imul rsi, qword ptr [rbp - 0x90]
    rsi = v17007;

    // 0x1406c56c7: add rsi, rbx
    rsi = v17057;

    // 0x1406c56db: mov r9, r12
    r9 = v17017;

    // 0x1406c56e5: mov rcx, r9
    rcx = v17091;

    // 0x1406c56ec: mov r10, r9
    r10 = v17091;

    // 0x1406c570a: mov rbx, r12
    rbx = v17017;

    // 0x1406c5714: mov rcx, rbx
    rcx = v17149;

    // 0x1406c571b: mov rdx, rbx
    rdx = v17149;

    // 0x1406c5732: mov r15, rcx
    r15 = v17180;

    // 0x1406c574d: mov r9, r12
    r9 = v17017;

    // 0x1406c5757: mov rcx, r9
    rcx = v17229;

    // 0x1406c575e: mov rbx, r9
    rbx = v17229;

    // 0x1406c5775: mov rdx, rcx
    rdx = v17260;

    // 0x1406c5796: mov r9, rcx
    r9 = v17300;

    // 0x1406c57a7: mov rax, qword ptr [rbp - 0x10]
    rax = v15366;

    // 0x1406c57c5: mov rcx, rdx
    rcx = v17267;

    // 0x1406c57d3: mov r15, rdx
    r15 = v17390;

    // 0x1406c57e0: mov rbx, r12
    rbx = v17017;

    // 0x1406c57ea: mov rcx, rbx
    rcx = v17405;

    // 0x1406c57f1: mov r9, rbx
    r9 = v17405;

    // 0x1406c57fb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16159;

    // 0x1406c57ff: mov r8, qword ptr [rbp - 0x60]
    r8 = v16809;

    // 0x1406c580a: mov rax, r15
    rax = v17449;

    // 0x1406c581e: sub r9, r14
    r9 = v17487;

    // 0x1406c582b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v15951;

    // 0x1406c5836: mov rcx, rbx
    rcx = v17514;

    // 0x1406c583d: mov r15, rbx
    r15 = v17514;

    // 0x1406c5860: lea rcx, [rax + rsi]
    rcx = v17061;

    // 0x1406c587f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15867;

    // 0x1406c5893: mov rcx, r15
    rcx = v17593;

    // 0x1406c5899: sub rcx, r14
    rcx = v17641;

    // 0x1406c589c: sub rcx, r10
    rcx = v17649;

    // 0x1406c589f: sub rcx, rax
    rcx = v17657;

    // 0x1406c58b9: mov r8, qword ptr [rbp - 0x48]
    r8 = v14944;

    // 0x1406c58bd: mov r12, r8
    r12 = v17685;

    // 0x1406c58c0: xor r12, r9
    r12 = v17683;

    // 0x1406c58c7: mov rcx, r12
    rcx = v17696;

    // 0x1406c58ce: mov r15, r12
    r15 = v17696;

    // 0x1406c58e2: mov r13, r8
    r13 = v17685;

    // 0x1406c58e5: xor r13, rdi
    r13 = v17725;

    // 0x1406c58ec: mov rcx, r13
    rcx = v17736;

    // 0x1406c58f3: mov rbx, r13
    rbx = v17736;

    // 0x1406c590b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16418;

    // 0x1406c593d: mov r15, r8
    r15 = v17685;

    // 0x1406c5940: xor r15, rdi
    r15 = v17844;

    // 0x1406c5947: mov rcx, r15
    rcx = v17855;

    // 0x1406c594e: mov r12, r15
    r12 = v17855;

    // 0x1406c5980: mov r12, r8
    r12 = v17685;

    // 0x1406c5983: xor r12, rdi
    r12 = v17921;

    // 0x1406c598a: mov rcx, r12
    rcx = v17932;

    // 0x1406c5991: mov r13, r12
    r13 = v17932;

    // 0x1406c59c0: mov r12, rcx
    r12 = v18000;

    // 0x1406c59cd: xor r8, rdi
    r8 = v18009;

    // 0x1406c59d4: mov rcx, r8
    rcx = v18018;

    // 0x1406c59db: mov r15, r8
    r15 = v18018;

    // 0x1406c59f2: sub r15, r14
    r15 = v18065;

    // 0x1406c59f5: sub r15, r10
    r15 = v18073;

    // 0x1406c59f8: sub r15, rax
    r15 = v18081;

    // 0x1406c59fb: sub r15, r11
    r15 = v18089;

    // 0x1406c5a12: add rsi, qword ptr [rbp - 0x10]
    rsi = v18115;

    // 0x1406c5a16: add rsi, rax
    rsi = v18123;

    // 0x1406c5a19: add rsi, r11
    rsi = v18131;

    // 0x1406c5a29: mov rax, rcx
    rax = v18149;

    // 0x1406c5a2c: mov r10, qword ptr [rbp - 0x20]
    r10 = v16502;

    // 0x1406c5a39: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15671;

    // 0x1406c5a44: add rax, rdi
    rax = v18157;

    // 0x1406c5a4b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v15439;

    // 0x1406c5a52: mov rax, rsi
    rax = v18210;

    // 0x1406c5a55: sub rax, rdx
    rax = v18212;

    // 0x1406c5a58: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17449;

    // 0x1406c5a5c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v17335;

    // 0x1406c5a63: or rdi, r8
    rdi = v18224;

    // 0x1406c5a6d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15300;

    // 0x1406c5a71: or rcx, qword ptr [rbp - 0x88]
    rcx = v15220;

    // 0x1406c5a7c: mov rcx, r11
    rcx = v18260;

    // 0x1406c5a7f: or rcx, rdi
    rcx = v18226;

    // 0x1406c5a86: mov r9, rcx
    r9 = v18264;

    // 0x1406c5a8d: add rax, rdx
    rax = v18180;

    // 0x1406c5a9a: imul rcx, rsi
    rcx = t262;

    // 0x1406c5a9e: mov r15, qword ptr [rbp - 0x38]
    r15 = v15951;

    // 0x1406c5aa2: mov rdx, r15
    rdx = v18302;

    // 0x1406c5aa5: sub rdx, rax
    rdx = v18304;

    // 0x1406c5aa8: mov rdi, rdx
    rdi = v18306;

    // 0x1406c5aab: mov r13, qword ptr [rbp - 0x28]
    r13 = v17622;

    // 0x1406c5ab3: sub rcx, rax
    rcx = v18298;

    // 0x1406c5ab6: sub rcx, rdi
    rcx = v18322;

    // 0x1406c5ab9: sub rdx, rdi
    rdx = v18306;

    // 0x1406c5abc: add rdi, rax
    rdi = v18288;

    // 0x1406c5abf: mov rax, qword ptr [rbp - 0x58]
    rax = v17789;

    // 0x1406c5ac7: sub rdx, rcx
    rdx = v18338;

    // 0x1406c5aca: add rdi, rcx
    rdi = v18356;

    // 0x1406c5ad1: add rdi, rdx
    rdi = v18376;

    // 0x1406c5ae5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15452;

    // 0x1406c5ae9: imul rdx, rcx
    rdx = t263;

    // 0x1406c5aed: sub rcx, r15
    rcx = t264;

    // 0x1406c5af4: mov r14, rax
    r14 = v18354;

    // 0x1406c5af7: mov r9, rax
    r9 = v18354;

    // 0x1406c5afa: or r14, r12
    r14 = v18007;

    // 0x1406c5afd: mov rbx, r14
    rbx = v18423;

    // 0x1406c5b00: or rbx, r13
    rbx = v18316;

    // 0x1406c5b03: sub rdx, r15
    rdx = t265;

    // 0x1406c5b06: sub rdx, rcx
    rdx = v18439;

    // 0x1406c5b09: add rcx, r15
    rcx = v18302;

    // 0x1406c5b10: add rdx, rcx
    rdx = v18455;

    // 0x1406c5b24: mov r10, qword ptr [rbp - 0xe8]
    r10 = v15491;

    // 0x1406c5b2b: sub rcx, r10
    rcx = t266;

    // 0x1406c5b38: add rax, rcx
    rax = t267;

    // 0x1406c5b45: mov rsi, r15
    rsi = v18302;

    // 0x1406c5b4f: mov rcx, rsi
    rcx = v18526;

    // 0x1406c5b56: mov rdi, rsi
    rdi = v18526;

    // 0x1406c5b71: mov rsi, r15
    rsi = v18302;

    // 0x1406c5b7b: mov rcx, rsi
    rcx = v18577;

    // 0x1406c5b7e: mov r15, rsi
    r15 = v18577;

    // 0x1406c5bb1: mov rcx, r13
    rcx = v18316;

    // 0x1406c5bb8: mov rsi, r10
    rsi = v18495;

    // 0x1406c5bbb: add rsi, rcx
    rsi = v18645;

    // 0x1406c5bbe: sub rdx, rsi
    rdx = t268;

    // 0x1406c5bc1: mov rdi, rsi
    rdi = v18647;

    // 0x1406c5bce: add rsi, rdx
    rsi = t269;

    // 0x1406c5bd1: sub rax, rcx
    rax = v18507;

    // 0x1406c5bd8: add rdi, rsi
    rdi = v18663;

    // 0x1406c5bdb: sub rax, rsi
    rax = v18675;

    // 0x1406c5be2: add rax, rdi
    rax = v18687;

    // 0x1406c5bf3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15671;

    // 0x1406c5c0f: or rcx, rdx
    rcx = v18771;

    // 0x1406c5c12: mov rax, r8
    rax = v18224;

    // 0x1406c5c15: or rax, r13
    rax = v18316;

    // 0x1406c5c18: or rax, qword ptr [rbp - 0x30]
    rax = v17449;

    // 0x1406c5c1c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v15517;

    // 0x1406c5c23: sub rdx, rcx
    rdx = v18801;

    // 0x1406c5c26: or r11, rax
    r11 = v18794;

    // 0x1406c5c29: mov r13, r11
    r13 = v18811;

    // 0x1406c5c2c: or r13, r12
    r13 = v18007;

    // 0x1406c5c2f: mov r8, r9
    r8 = v18421;

    // 0x1406c5c32: or r13, r9
    r13 = v18421;

    // 0x1406c5c39: add r13, rcx
    r13 = v18778;

    // 0x1406c5c46: mov r9, qword ptr [rbp - 0x20]
    r9 = v16502;

    // 0x1406c5c57: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14944;

    // 0x1406c5c73: sub rsi, r11
    rsi = v18863;

    // 0x1406c5c7c: sub rdx, r11
    rdx = v18877;

    // 0x1406c5c7f: add r11, rcx
    r11 = v18852;

    // 0x1406c5c86: sub rdx, rsi
    rdx = v18913;

    // 0x1406c5c89: add r11, rsi
    r11 = v18921;

    // 0x1406c5c99: mov r8, r12
    r8 = v18007;

    // 0x1406c5ca4: add rcx, rdx
    rcx = v18951;

    // 0x1406c5cab: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v17300;

    // 0x1406c5cbe: mov rdi, qword ptr [rbp - 0x118]
    rdi = v15530;

    // 0x1406c5cc5: mov r9, qword ptr [rbp - 0x110]
    r9 = v15582;

    // 0x1406c5ce6: or r12, rbx
    r12 = v19052;

    // 0x1406c5ce9: imul r12, rdi
    r12 = v19012;

    // 0x1406c5cf0: or rax, qword ptr [rbp - 0x90]
    rax = v15333;

    // 0x1406c5cf7: or rax, qword ptr [rbp - 0x50]
    rax = v19073;

    // 0x1406c5cfb: or rax, r14
    rax = v19080;

    // 0x1406c5cfe: mov rcx, rax
    rcx = v19087;

    // 0x1406c5d0b: imul rax, rcx
    rax = v19096;

    // 0x1406c5d1c: imul rcx, qword ptr [rbp - 0x120]
    rcx = v15543;

    // 0x1406c5d28: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v16299;

    // 0x1406c5d36: mov rax, qword ptr [rbp - 0x108]
    rax = v15837;

    // 0x1406c5d3d: or rax, r8
    rax = v19136;

    // 0x1406c5d47: or rax, rcx
    rax = v19145;

    // 0x1406c5d4a: mov rcx, rax
    rcx = v19152;

    // 0x1406c5d57: imul rax, rcx
    rax = v19161;

    // 0x1406c5d68: imul r15, qword ptr [rbp - 0x128]
    r15 = v15556;

    // 0x1406c5d70: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15569;

    // 0x1406c5d77: mov rax, qword ptr [rbp - 0x98]
    rax = v15880;

    // 0x1406c5d7e: sub r8, rax
    r8 = v19181;

    // 0x1406c5d86: add r8, rax
    r8 = v19183;

    // 0x1406c5d8e: mov r11, qword ptr [rbp - 0x130]
    r11 = v15465;

    // 0x1406c5d95: mov eax, r11d
    rax = t270;

    // 0x1406c5d98: and eax, ecx
    rax = t271;

    // 0x1406c5d9a: add eax, eax
    rax = t272;

    // 0x1406c5d9c: lea ebx, [r11 + rcx]
    rbx = t273;

    // 0x1406c5da6: and ebx, r9d
    rbx = t274;

    // 0x1406c5da9: neg eax
    rax = t275;

    // 0x1406c5dab: lea r14d, [r11 + rax]
    r14 = t276;

    // 0x1406c5daf: add r14d, 0x3bf8ab9
    r14 = t277;

    // 0x1406c5db6: and r14d, r9d
    r14 = t278;

    // 0x1406c5db9: mov rax, r11
    rax = v19207;

    // 0x1406c5dbc: shr rax, 0x1c
    rax = t279;

    // 0x1406c5dc0: mov rdi, r11
    rdi = v19207;

    // 0x1406c5dc3: shr rdi, 0x1b
    rdi = t280;

    // 0x1406c5dc7: and edi, 0xefa296
    rdi = t281;

    // 0x1406c5dd1: setb sil
    rsi = t282;

    // 0x1406c5dda: seta dl
    rdx = t283;

    // 0x1406c5ddd: add eax, esi
    rax = t284;

    // 0x1406c5de4: lea r10d, [rax + rcx]
    r10 = t285;

    // 0x1406c5de8: mov ebx, r10d
    rbx = t285;

    // 0x1406c5deb: and ebx, r9d
    rbx = t286;

    // 0x1406c5dee: sub r10d, edi
    r10 = t287;

    // 0x1406c5df1: sub r10d, edx
    r10 = t288;

    // 0x1406c5df4: and r9d, r10d
    r9 = t289;

    // 0x1406c5df7: shl r10, 0x1c
    r10 = t290;

    // 0x1406c5dfb: or r14, r10
    r14 = t291;

    // 0x1406c5dfe: mov r10, r11
    r10 = v19207;

    // 0x1406c5e01: shr r10, 0x38
    r10 = t292;

    // 0x1406c5e05: shr r11, 0x37
    r11 = t293;

    // 0x1406c5e09: and r11b, 0xa
    r11 = t294;

    // 0x1406c5e0d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16502;

    // 0x1406c5e20: sete al
    rax = t295;

    // 0x1406c5e23: and sil, al
    rsi = t296;

    // 0x1406c5e2d: setb cl
    rcx = t297;

    // 0x1406c5e30: or cl, sil
    rcx = t298;

    // 0x1406c5e36: mov rax, qword ptr [rbp - 0x138]
    rax = v14970;

    // 0x1406c5e3d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18191;

    // 0x1406c5e44: mov rsi, qword ptr [rbp - 0x88]
    rsi = v18380;

    // 0x1406c5e4f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v18467;

    // 0x1406c5e57: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18707;

    // 0x1406c5e69: mov rsi, qword ptr [rbp - 0x48]
    rsi = v18976;

    // 0x1406c5e7b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v19112;

    // 0x1406c5e8d: mov r12, rax
    r12 = v19489;

    // 0x1406c5e90: seta al
    rax = t299;

    // 0x1406c5e93: or edi, edx
    rdi = t300;

    // 0x1406c5e95: sete bl
    rbx = t301;

    // 0x1406c5e98: and dl, bl
    rdx = t302;

    // 0x1406c5e9a: or dl, al
    rdx = t303;

    // 0x1406c5e9c: or dl, r11b
    rdx = t304;

    // 0x1406c5e9f: add cl, r10b
    rcx = t305;

    // 0x1406c5eac: and rsi, r14
    rsi = t306;

    // 0x1406c5eaf: mov rax, qword ptr [rbp - 0x20]
    rax = v19427;

    // 0x1406c5eb3: mul dl
    rax = t307;

    // 0x1406c5eb5: add cl, al
    rcx = t308;

    // 0x1406c5eb7: add cl, 0x85
    rcx = t309;

    // 0x1406c5eba: movzx eax, cl
    rax = t310;

    // 0x1406c5ebd: shl rax, 0x38
    rax = t311;

    // 0x1406c5ec1: sub rsi, r8
    rsi = v19647;

    // 0x1406c5ec4: add rsi, rax
    rsi = t312;

    // 0x1406c5ed1: imul rax, qword ptr [rbp - 0xa0]
    rax = t313;

    // 0x1406c5ed9: mov rcx, rsi
    rcx = v19695;

    // 0x1406c5edc: mov r9, qword ptr [rbp - 0x28]
    r9 = v17622;

    // 0x1406c5ee4: sub rax, r8
    rax = v19705;

    // 0x1406c5ee7: add r8, rcx
    r8 = v19713;

    // 0x1406c5eea: sub rax, rcx
    rax = v19717;

    // 0x1406c5eed: sub rsi, rcx
    rsi = v19695;

    // 0x1406c5ef0: mov r10, qword ptr [rbp - 0x58]
    r10 = v17789;

    // 0x1406c5ef8: add r8, rax
    r8 = v19751;

    // 0x1406c5efb: sub rsi, rax
    rsi = v19741;

    // 0x1406c5efe: mov r11, qword ptr [rbp - 0x60]
    r11 = v18007;

    // 0x1406c5f06: add rsi, r8
    rsi = v19755;

    // 0x1406c5f34: add rcx, rax
    rcx = v19812;

    // 0x1406c5f49: mov rdx, qword ptr [rbp - 0x50]
    rdx = v16957;

    // 0x1406c5f69: add rdx, rcx
    rdx = v19853;

    // 0x1406c5f6c: imul rdx, qword ptr [rbp - 0x90]
    rdx = v19855;

    // 0x1406c5f89: sub rcx, rsi
    rcx = v19867;

    // 0x1406c5f9e: sub rcx, r8
    rcx = v19889;

    // 0x1406c5fb2: sub rcx, r9
    rcx = v19905;

    // 0x1406c5fbc: add rax, qword ptr [rbp - 0xb0]
    rax = v15504;

    // 0x1406c5fc6: add rax, rsi
    rax = v19955;

    // 0x1406c5fc9: add rax, r8
    rax = v19963;

    // 0x1406c5fcc: add rax, r9
    rax = v19971;

    // 0x1406c5fcf: add rax, rcx
    rax = v19979;

    // 0x1406c5fea: pop rbp
    rbp = v14144;

    // 0x140424704: mov rsp, r12
    rsp = v19602;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19504;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19517;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14112;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14114;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18840;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19554;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14136;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19065;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v14140;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19578;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14146;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14540;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19177;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19777;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v20045;

    // 0x14014ff7b: mov rax, rcx
    rax = v20039;

    // 0x14014ff88: mov r10, rsi
    r10 = v20173;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x9aa85734aff17271;

    // 0x14014ff8f: mov rbx, r10
    rbx = v20181;

    // 0x14014ff96: mov rcx, r10
    rcx = v20181;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v20095;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0xd880a1fa3dad9227;

    // 0x14014ffb1: or rax, r9
    rax = v20069;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x25d0d5cf38a2217;

    // 0x140150003: sub r9, rdx
    r9 = 0xc12dfd5b77df92c4;

    // 0x140150006: mov rdx, rax
    rdx = v20237;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14039e12b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140014ecf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140014ee0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415a03ba: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415a03cc: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x1415a03d8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x1415a03e1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x1415a040e: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x82b0cd812044325c;

    // 0x1415a0418: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x1415a0429: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfdd920d994bc4012;

    // 0x1415a043c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfdd920d994bc4011;

    // 0x1415a0449: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v2916;

    // 0x1415a047b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v2974;

    // 0x1415a0485: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1415a0493: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x1415a049e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3027;

    // 0x1415a04ac: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3040;

    // 0x1415a04b7: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t419;
    *(uint8_t*)0x7fff001fecf6 = t420;
    *(uint8_t*)0x7fff001fecf5 = t421;
    *(uint8_t*)0x7fff001fecf4 = t422;
    *(uint8_t*)0x7fff001fecf3 = t423;
    *(uint8_t*)0x7fff001fecf2 = t424;
    *(uint8_t*)0x7fff001fecf1 = t425;
    *(uint64_t*)0x7fff001fecf0 = v3053;

    // 0x1415a04c5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3066;

    // 0x1415a04d0: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t426;
    *(uint8_t*)0x7fff001fece6 = t427;
    *(uint8_t*)0x7fff001fece5 = t428;
    *(uint8_t*)0x7fff001fece4 = t429;
    *(uint8_t*)0x7fff001fece3 = t430;
    *(uint8_t*)0x7fff001fece2 = t431;
    *(uint8_t*)0x7fff001fece1 = t432;
    *(uint64_t*)0x7fff001fece0 = v3079;

    // 0x1415a04de: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3092;

    // 0x1415a04ec: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t433;
    *(uint8_t*)0x7fff001fecd6 = t434;
    *(uint8_t*)0x7fff001fecd5 = t435;
    *(uint8_t*)0x7fff001fecd4 = t436;
    *(uint8_t*)0x7fff001fecd3 = t437;
    *(uint8_t*)0x7fff001fecd2 = t438;
    *(uint8_t*)0x7fff001fecd1 = t439;
    *(uint64_t*)0x7fff001fecd0 = v3105;

    // 0x1415a04fa: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t440;
    *(uint8_t*)0x7fff001fecce = t441;
    *(uint8_t*)0x7fff001feccd = t442;
    *(uint8_t*)0x7fff001feccc = t443;
    *(uint8_t*)0x7fff001feccb = t444;
    *(uint8_t*)0x7fff001fecca = t445;
    *(uint8_t*)0x7fff001fecc9 = t446;
    *(uint64_t*)0x7fff001fecc8 = v3118;

    // 0x1415a0508: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t447;
    *(uint8_t*)0x7fff001fecc6 = t448;
    *(uint8_t*)0x7fff001fecc5 = t449;
    *(uint8_t*)0x7fff001fecc4 = t450;
    *(uint8_t*)0x7fff001fecc3 = t451;
    *(uint8_t*)0x7fff001fecc2 = t452;
    *(uint8_t*)0x7fff001fecc1 = t453;
    *(uint64_t*)0x7fff001fecc0 = v3131;

    // 0x1415a0534: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v2833;

    // 0x1415a05b3: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3146;

    // 0x1415a05df: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3358;

    // 0x1415a05fa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3398;

    // 0x1415a064c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3499;

    // 0x1415a065d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3521;

    // 0x1415a0686: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2914;

    // 0x1415a06b6: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x6429a27e9f19ba34;

    // 0x1415a06bd: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3636;

    // 0x1415a06e4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf8;
    *(uint8_t*)0x7fff001fecee = 0x2c;
    *(uint8_t*)0x7fff001feced = 0x6e;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x39;
    *(uint8_t*)0x7fff001fecea = 0xd3;
    *(uint8_t*)0x7fff001fece9 = 0x3b;
    *(uint64_t*)0x7fff001fece8 = v3703;

    // 0x1415a06f9: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x400;

    // 0x1415a072d: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3799;

    // 0x1415a073e: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3823;

    // 0x1415a0751: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1415a0758: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415a0793: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3944;

    // 0x1415a079e: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v3962;

    // 0x1415a07a5: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1415a07ac: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1415a07bd: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xffff0000;

    // 0x1415a082c: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v4096;

    // 0x1415a087d: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v4246;

    // 0x1415a08e9: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4380;

    // 0x1415a0912: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4431;

    // 0x1415a095a: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4518;

    // 0x1415a09a4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c13e5fd5c48c603;

    // 0x1415a09aa: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4622;

    // 0x1415a09be: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4639;

    // 0x1415a09ce: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4661;

    // 0x1415a09ff: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4723;

    // 0x1415a0a10: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4752;

    // 0x1415a0b50: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5112;

    // 0x1415a0b94: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t454;
    *(uint8_t*)0x7fff001fed36 = t455;
    *(uint8_t*)0x7fff001fed35 = t456;
    *(uint8_t*)0x7fff001fed34 = t457;
    *(uint8_t*)0x7fff001fed33 = t458;
    *(uint8_t*)0x7fff001fed32 = t459;
    *(uint8_t*)0x7fff001fed31 = t460;
    *(uint64_t*)0x7fff001fed30 = v5202;

    // 0x1415a0c37: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t461;
    *(uint8_t*)0x7fff001fed6e = t462;
    *(uint8_t*)0x7fff001fed6d = t463;
    *(uint8_t*)0x7fff001fed6c = t464;
    *(uint8_t*)0x7fff001fed6b = t465;
    *(uint8_t*)0x7fff001fed6a = t466;
    *(uint8_t*)0x7fff001fed69 = t467;
    *(uint64_t*)0x7fff001fed68 = v5248;

    // 0x1415a0caf: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v5149;

    // 0x1415a0cea: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5590;

    // 0x1415a0d25: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5632;

    // 0x1415a0d39: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5714;

    // 0x1415a0d60: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5767;

    // 0x1415a0d80: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5819;

    // 0x1415a0d9d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t468;
    *(uint8_t*)0x7fff001fedd6 = t469;
    *(uint8_t*)0x7fff001fedd5 = t470;
    *(uint8_t*)0x7fff001fedd4 = t471;
    *(uint8_t*)0x7fff001fedd3 = t472;
    *(uint8_t*)0x7fff001fedd2 = t473;
    *(uint8_t*)0x7fff001fedd1 = t474;
    *(uint64_t*)0x7fff001fedd0 = v5866;

    // 0x1415a0da5: mov ecx, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x1415a0dab: and ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1415a0dad: add ecx, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x1415a0daf: lea r14d, [r12 + rbx]
    *(bytes<0>*)<sym> = t478;

    // 0x1415a0db6: sub r14d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1415a0dca: and edx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x1415a0dfc: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5979;

    // 0x1415a0e05: and eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1415a0e07: and r14d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1415a0e15: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x30000;

    // 0x1415a0e28: cmp dword ptr [rbp - 0x58], eax
    *(bytes<0>*)<sym> = t483;

    // 0x1415a0e31: cmp r14d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1415a0e37: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t485;

    // 0x1415a0e3a: add eax, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x1415a0e3f: and ebx, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x1415a0e42: sub eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1415a0e44: sub eax, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x1415a0e46: and r15d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1415a0e73: cmp dword ptr [rbp - 0x18], ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1415a0e7a: add edi, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x1415a0e7d: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t493;

    // 0x1415a0e8d: cmp r15d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1415a0e93: add edx, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1415a0e95: neg edx
    *(bytes<0>*)<sym> = t496;

    // 0x1415a0e97: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t497;

    // 0x1415a0ebc: movzx eax, al
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x1415a0ec9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t500;
    *(uint8_t*)0x7fff001fedde = t501;
    *(uint8_t*)0x7fff001feddd = t502;
    *(uint8_t*)0x7fff001feddc = t503;
    *(uint8_t*)0x7fff001feddb = t504;
    *(uint8_t*)0x7fff001fedda = t505;
    *(uint8_t*)0x7fff001fedd9 = t506;
    *(uint64_t*)0x7fff001fedd8 = v6331;

    // 0x1415a0f4c: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6525;

    // 0x1415a0f8e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6596;

    // 0x1415a0fb3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6650;

    // 0x1415a0fea: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6460;

    // 0x1415a1050: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t507;
    *(uint8_t*)0x7fff001fedf6 = t508;
    *(uint8_t*)0x7fff001fedf5 = t509;
    *(uint8_t*)0x7fff001fedf4 = t510;
    *(uint8_t*)0x7fff001fedf3 = t511;
    *(uint8_t*)0x7fff001fedf2 = t512;
    *(uint8_t*)0x7fff001fedf1 = t513;
    *(uint64_t*)0x7fff001fedf0 = v6846;

    // 0x1415a10f7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7013;

    // 0x1415a1117: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7046;

    // 0x1415a12ba: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1415a12c4: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415a12e3: mov qword ptr [r10 + rdx], rax
    *(uint8_t*)0x7fff001ff06f = 0x79;
    *(uint8_t*)0x7fff001ff06e = 0xe3;
    *(uint8_t*)0x7fff001ff06d = 0x48;
    *(uint8_t*)0x7fff001ff06c = 0x21;
    *(uint8_t*)0x7fff001ff06b = 0x91;
    *(uint8_t*)0x7fff001ff06a = 0x28;
    *(uint8_t*)0x7fff001ff069 = 0x7c;
    *(uint64_t*)0x7fff001ff068 = v7528;

    // 0x1415a131a: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1415a1327: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1415a1337: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffe0000;

    // 0x1415a1345: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xfffe0000;

    // 0x1415a1356: mov qword ptr [rsi], r14
    *(uint64_t*)0x7fff001fee40 = v7683;

    // 0x1415a135d: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v7698;

    // 0x1415a1365: mov qword ptr [rsi + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v7711;

    // 0x1415a136d: mov qword ptr [rsi + 0x50], rdx
    *(uint64_t*)0x7fff001fee90 = v7724;

    // 0x1415a1375: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
    *(uint64_t*)0x7fff001feec8 = v7737;

    // 0x1415a137c: mov qword ptr [rsi + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v6930;

    // 0x1415a1387: mov qword ptr [rsi + 0x100], rdx
    *(uint64_t*)0x7fff001fef40 = v7761;

    // 0x1415a1392: mov qword ptr [rsi + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v7774;

    // 0x1415a1399: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
    *(uint64_t*)0x7fff001fef60 = v7224;

    // 0x1415a13a0: mov qword ptr [rsi + 0x128], rbx
    *(uint64_t*)0x7fff001fef68 = v7244;

    // 0x1415a13aa: mov qword ptr [rsi + 0x150], r9
    *(uint64_t*)0x7fff001fef90 = v7408;

    // 0x1415a147a: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v8026;

    // 0x1415a14b6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t535;
    *(uint8_t*)0x7fff001fefb6 = t536;
    *(uint8_t*)0x7fff001fefb5 = t537;
    *(uint8_t*)0x7fff001fefb4 = t538;
    *(uint8_t*)0x7fff001fefb3 = t539;
    *(uint8_t*)0x7fff001fefb2 = t540;
    *(uint8_t*)0x7fff001fefb1 = t541;
    *(uint64_t*)0x7fff001fefb0 = v8102;

    // 0x1415a1573: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8291;

    // 0x140ad9455: push rbp
    *(uint8_t*)0x7fff001fee37 = t542;
    *(uint8_t*)0x7fff001fee36 = t543;
    *(uint8_t*)0x7fff001fee35 = t544;
    *(uint8_t*)0x7fff001fee34 = t545;
    *(uint8_t*)0x7fff001fee33 = t546;
    *(uint8_t*)0x7fff001fee32 = t547;
    *(uint8_t*)0x7fff001fee31 = t548;
    *(uint64_t*)0x7fff001fee30 = v8532;

    // 0x140ad947b: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v7822;

    // 0x140ad9498: cmp r15, rax
    *(bytes<0>*)<sym> = 0xabfcc29f94dffc77;

    // 0x140ad94a1: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v8604;

    // 0x140ad94b4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xabfcc29f94dffc78;

    // 0x140ad94ba: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8636;

    // 0x140ad94e5: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8691;

    // 0x140ad951e: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v8752;

    // 0x140ad955e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t549;
    *(uint8_t*)0x7fff001fedde = t550;
    *(uint8_t*)0x7fff001feddd = t551;
    *(uint8_t*)0x7fff001feddc = t552;
    *(uint8_t*)0x7fff001feddb = t553;
    *(uint8_t*)0x7fff001fedda = t554;
    *(uint8_t*)0x7fff001fedd9 = t555;
    *(uint64_t*)0x7fff001fedd8 = v8835;

    // 0x140ad959f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc208abcfc6fcb810;

    // 0x140ad95a6: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v8920;

    // 0x140ad95be: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8561;

    // 0x140ad95e4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8854;

    // 0x140ad95f8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x46c2a1e5b4a8d3ba;

    // 0x140ad95ff: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v9032;

    // 0x140ad9612: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x140ad964d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x69eed75206e70d0b;

    // 0x140ad9654: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v9138;

    // 0x140ad9664: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140ad967f: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x751f74198589191c;

    // 0x140ad969f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9241;

    // 0x140ad9720: cmp r15, r11
    *(bytes<0>*)<sym> = 0x41dc7a16801fb452;

    // 0x140ad973f: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v8877;

    // 0x140ad9753: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9453;

    // 0x140ad97e0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9384;

    // 0x140ad97eb: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v9642;

    // 0x140ad9830: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v8563;

    // 0x140ad9852: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v9751;

    // 0x140ad98a2: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9840;

    // 0x140ad995a: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v10057;

    // 0x140ad99ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c86e59137656b9e;

    // 0x140ad99bc: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10171;

    // 0x140ad9a2f: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t556;
    *(uint8_t*)0x7fff001fedf6 = t557;
    *(uint8_t*)0x7fff001fedf5 = t558;
    *(uint8_t*)0x7fff001fedf4 = t559;
    *(uint8_t*)0x7fff001fedf3 = t560;
    *(uint8_t*)0x7fff001fedf2 = t561;
    *(uint8_t*)0x7fff001fedf1 = t562;
    *(uint64_t*)0x7fff001fedf0 = v10191;

    // 0x140ad9a7c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10398;

    // 0x140ad9a99: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10438;

    // 0x140ad9adc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t563;
    *(uint8_t*)0x7fff001fed56 = t564;
    *(uint8_t*)0x7fff001fed55 = t565;
    *(uint8_t*)0x7fff001fed54 = t566;
    *(uint8_t*)0x7fff001fed53 = t567;
    *(uint8_t*)0x7fff001fed52 = t568;
    *(uint8_t*)0x7fff001fed51 = t569;
    *(uint64_t*)0x7fff001fed50 = v10516;

    // 0x140ad9b25: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v10610;

    // 0x140ad9b37: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v10639;

    // 0x140ad9c1b: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10905;

    // 0x140ad9c6d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe94b81a0fda7afaa;

    // 0x140ad9ca1: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v11061;

    // 0x140ad9cbb: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v10922;

    // 0x140ad9da9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11366;

    // 0x140ad9dbb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11392;

    // 0x140ad9dc3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t570;
    *(uint8_t*)0x7fff001fed8e = t571;
    *(uint8_t*)0x7fff001fed8d = t572;
    *(uint8_t*)0x7fff001fed8c = t573;
    *(uint8_t*)0x7fff001fed8b = t574;
    *(uint8_t*)0x7fff001fed8a = t575;
    *(uint8_t*)0x7fff001fed89 = t576;
    *(uint64_t*)0x7fff001fed88 = v11405;

    // 0x140ad9dce: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11418;

    // 0x140ad9dd9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t577;
    *(uint8_t*)0x7fff001fed7e = t578;
    *(uint8_t*)0x7fff001fed7d = t579;
    *(uint8_t*)0x7fff001fed7c = t580;
    *(uint8_t*)0x7fff001fed7b = t581;
    *(uint8_t*)0x7fff001fed7a = t582;
    *(uint8_t*)0x7fff001fed79 = t583;
    *(uint64_t*)0x7fff001fed78 = v11431;

    // 0x140ad9de7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t584;
    *(uint8_t*)0x7fff001fed6e = t585;
    *(uint8_t*)0x7fff001fed6d = t586;
    *(uint8_t*)0x7fff001fed6c = t587;
    *(uint8_t*)0x7fff001fed6b = t588;
    *(uint8_t*)0x7fff001fed6a = t589;
    *(uint8_t*)0x7fff001fed69 = t590;
    *(uint64_t*)0x7fff001fed68 = v11444;

    // 0x140ad9df5: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v11457;

    // 0x140ad9e03: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11470;

    // 0x140ad9e0e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v11483;

    // 0x140ad9e27: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t598;
    *(uint8_t*)0x7fff001fee26 = t599;
    *(uint8_t*)0x7fff001fee25 = t600;
    *(uint8_t*)0x7fff001fee24 = t601;
    *(uint8_t*)0x7fff001fee23 = t602;
    *(uint8_t*)0x7fff001fee22 = t603;
    *(uint8_t*)0x7fff001fee21 = t604;
    *(uint64_t*)0x7fff001fee20 = v11500;

    // 0x140ad9e3e: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v11257;

    // 0x140ad9e6b: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x7fff001fece7 = 0x61;
    *(uint8_t*)0x7fff001fece6 = 0x3b;
    *(uint8_t*)0x7fff001fece5 = 0x30;
    *(uint8_t*)0x7fff001fece4 = 0x1b;
    *(uint8_t*)0x7fff001fece3 = 0x36;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xf2;
    *(uint64_t*)0x7fff001fece0 = v11457;

    // 0x140ad9e88: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4445d1d64214794e;

    // 0x140ad9e9d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v11629;

    // 0x140ad9ed2: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v11686;

    // 0x140ad9ee0: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v11715;

    // 0x140ad9f1c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11807;

    // 0x140ad9f24: mov ecx, esi
    *(bytes<0>*)<sym> = t605;

    // 0x140ad9f26: and ecx, 0xc70329ba
    *(bytes<0>*)<sym> = t606;

    // 0x140ad9f5e: and ecx, 0x6dbefecb
    *(bytes<0>*)<sym> = t607;

    // 0x140ad9f64: cmp r8, rdx
    *(bytes<0>*)<sym> = t608;

    // 0x140ad9f67: adc edi, 0
    *(bytes<0>*)<sym> = t609;

    // 0x140ad9f70: cmp r8, rax
    *(bytes<0>*)<sym> = t610;

    // 0x140ad9f73: sbb edi, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x140ad9f75: add edi, 0x36df7f65
    *(bytes<0>*)<sym> = t612;

    // 0x140ad9fe6: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad9ff0: cmp r11, r10
    *(bytes<0>*)<sym> = 0x400;

    // 0x140ada07d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v12284;

    // 0x140ada096: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12326;

    // 0x140ada10a: cmp r11, r8
    *(bytes<0>*)<sym> = 0xe95cbf7f;

    // 0x140ada114: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ada133: mov qword ptr [r8 + rdx], r11
    *(uint64_t*)0x7fff001ff008 = v12497;

    // 0x140ada190: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t613;
    *(uint8_t*)0x7fff001fedde = t614;
    *(uint8_t*)0x7fff001feddd = t615;
    *(uint8_t*)0x7fff001feddc = t616;
    *(uint8_t*)0x7fff001feddb = t617;
    *(uint8_t*)0x7fff001fedda = t618;
    *(uint8_t*)0x7fff001fedd9 = t619;
    *(uint64_t*)0x7fff001fedd8 = v12651;

    // 0x140ada214: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t620;
    *(uint8_t*)0x7fff001fedf6 = t621;
    *(uint8_t*)0x7fff001fedf5 = t622;
    *(uint8_t*)0x7fff001fedf4 = t623;
    *(uint8_t*)0x7fff001fedf3 = t624;
    *(uint8_t*)0x7fff001fedf2 = t625;
    *(uint8_t*)0x7fff001fedf1 = t626;
    *(uint64_t*)0x7fff001fedf0 = v12800;

    // 0x140ada2b2: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v10516;

    // 0x140ada2c4: and r8d, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x140ada318: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v13073;

    // 0x140ada416: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xffffffffdba94f70;

    // 0x140ada41e: cmp r13, r14
    *(bytes<0>*)<sym> = 0x136fff290;

    // 0x140ada429: mov qword ptr [rcx], r14
    *(uint64_t*)0x7fff001fee40 = v13391;

    // 0x140ada42c: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t635;
    *(uint8_t*)0x7fff001fee4e = t636;
    *(uint8_t*)0x7fff001fee4d = t637;
    *(uint8_t*)0x7fff001fee4c = t638;
    *(uint8_t*)0x7fff001fee4b = t639;
    *(uint8_t*)0x7fff001fee4a = t640;
    *(uint8_t*)0x7fff001fee49 = t641;
    *(uint64_t*)0x7fff001fee48 = v12348;

    // 0x140ada434: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t642;
    *(uint8_t*)0x7fff001fee76 = t643;
    *(uint8_t*)0x7fff001fee75 = t644;
    *(uint8_t*)0x7fff001fee74 = t645;
    *(uint8_t*)0x7fff001fee73 = t646;
    *(uint8_t*)0x7fff001fee72 = t647;
    *(uint8_t*)0x7fff001fee71 = t648;
    *(uint64_t*)0x7fff001fee70 = v13415;

    // 0x140ada438: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t649;
    *(uint8_t*)0x7fff001fee8e = t650;
    *(uint8_t*)0x7fff001fee8d = t651;
    *(uint8_t*)0x7fff001fee8c = t652;
    *(uint8_t*)0x7fff001fee8b = t653;
    *(uint8_t*)0x7fff001fee8a = t654;
    *(uint8_t*)0x7fff001fee89 = t655;
    *(uint64_t*)0x7fff001fee88 = v12693;

    // 0x140ada440: mov qword ptr [rcx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t656;
    *(uint8_t*)0x7fff001feece = t657;
    *(uint8_t*)0x7fff001feecd = t658;
    *(uint8_t*)0x7fff001feecc = t659;
    *(uint8_t*)0x7fff001feecb = t660;
    *(uint8_t*)0x7fff001feeca = t661;
    *(uint8_t*)0x7fff001feec9 = t662;
    *(uint64_t*)0x7fff001feec8 = v13439;

    // 0x140ada44b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t663;
    *(uint8_t*)0x7fff001fef36 = t664;
    *(uint8_t*)0x7fff001fef35 = t665;
    *(uint8_t*)0x7fff001fef34 = t666;
    *(uint8_t*)0x7fff001fef33 = t667;
    *(uint8_t*)0x7fff001fef32 = t668;
    *(uint8_t*)0x7fff001fef31 = t669;
    *(uint64_t*)0x7fff001fef30 = v13452;

    // 0x140ada452: mov qword ptr [rcx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t670;
    *(uint8_t*)0x7fff001fef3e = t671;
    *(uint8_t*)0x7fff001fef3d = t672;
    *(uint8_t*)0x7fff001fef3c = t673;
    *(uint8_t*)0x7fff001fef3b = t674;
    *(uint8_t*)0x7fff001fef3a = t675;
    *(uint8_t*)0x7fff001fef39 = t676;
    *(uint64_t*)0x7fff001fef38 = v13164;

    // 0x140ada459: mov qword ptr [rcx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t677;
    *(uint8_t*)0x7fff001fef66 = t678;
    *(uint8_t*)0x7fff001fef65 = t679;
    *(uint8_t*)0x7fff001fef64 = t680;
    *(uint8_t*)0x7fff001fef63 = t681;
    *(uint8_t*)0x7fff001fef62 = t682;
    *(uint8_t*)0x7fff001fef61 = t683;
    *(uint64_t*)0x7fff001fef60 = v13216;

    // 0x140ada460: mov qword ptr [rcx + 0x150], r12
    *(uint64_t*)0x7fff001fef90 = v13236;

    // 0x140ada4cf: mov qword ptr [r12 + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v13637;

    // 0x140ada4fb: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t684;
    *(uint8_t*)0x7fff001fefb6 = t685;
    *(uint8_t*)0x7fff001fefb5 = t686;
    *(uint8_t*)0x7fff001fefb4 = t687;
    *(uint8_t*)0x7fff001fefb3 = t688;
    *(uint8_t*)0x7fff001fefb2 = t689;
    *(uint8_t*)0x7fff001fefb1 = t690;
    *(uint64_t*)0x7fff001fefb0 = v13707;

    // 0x140ada576: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13834;

    // 0x140ada585: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13853;

    // 0x1401c2658: test rcx, rcx
    *(bytes<0>*)<sym> = v14102;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v14102;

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
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v14108;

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
    *(uint8_t*)0x7fff001fee8f = t705;
    *(uint8_t*)0x7fff001fee8e = t706;
    *(uint8_t*)0x7fff001fee8d = t707;
    *(uint8_t*)0x7fff001fee8c = t708;
    *(uint8_t*)0x7fff001fee8b = t709;
    *(uint8_t*)0x7fff001fee8a = t710;
    *(uint8_t*)0x7fff001fee89 = t711;
    *(uint64_t*)0x7fff001fee88 = v14112;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = 0xc5;
    *(uint8_t*)0x7fff001fee96 = 0x4f;
    *(uint8_t*)0x7fff001fee95 = 0xdf;
    *(uint8_t*)0x7fff001fee94 = 0xed;
    *(uint8_t*)0x7fff001fee93 = 0xec;
    *(uint8_t*)0x7fff001fee92 = 0x8d;
    *(uint8_t*)0x7fff001fee91 = 0x36;
    *(uint64_t*)0x7fff001fee90 = v14114;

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
    *(uint8_t*)0x7fff001feecf = t712;
    *(uint8_t*)0x7fff001feece = t713;
    *(uint8_t*)0x7fff001feecd = t714;
    *(uint8_t*)0x7fff001feecc = t715;
    *(uint8_t*)0x7fff001feecb = t716;
    *(uint8_t*)0x7fff001feeca = t717;
    *(uint8_t*)0x7fff001feec9 = t718;
    *(uint64_t*)0x7fff001feec8 = v14122;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14188;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v14404;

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
    *(uint64_t*)0x7fff001fee30 = v14418;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v14452;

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
    *(uint64_t*)0x7fff001fee28 = v14465;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee20 = v14152;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v14527;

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
    *(uint8_t*)0x7fff001fef2f = t719;
    *(uint8_t*)0x7fff001fef2e = t720;
    *(uint8_t*)0x7fff001fef2d = t721;
    *(uint8_t*)0x7fff001fef2c = t722;
    *(uint8_t*)0x7fff001fef2b = t723;
    *(uint8_t*)0x7fff001fef2a = t724;
    *(uint8_t*)0x7fff001fef29 = t725;
    *(uint64_t*)0x7fff001fef28 = v14132;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v14543;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t726;
    *(uint8_t*)0x7fff001fef3e = t727;
    *(uint8_t*)0x7fff001fef3d = t728;
    *(uint8_t*)0x7fff001fef3c = t729;
    *(uint8_t*)0x7fff001fef3b = t730;
    *(uint8_t*)0x7fff001fef3a = t731;
    *(uint8_t*)0x7fff001fef39 = t732;
    *(uint64_t*)0x7fff001fef38 = v14136;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef40 = v14138;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14140;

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
    *(uint8_t*)0x7fff001fef67 = t733;
    *(uint8_t*)0x7fff001fef66 = t734;
    *(uint8_t*)0x7fff001fef65 = t735;
    *(uint8_t*)0x7fff001fef64 = t736;
    *(uint8_t*)0x7fff001fef63 = t737;
    *(uint8_t*)0x7fff001fef62 = t738;
    *(uint8_t*)0x7fff001fef61 = t739;
    *(uint64_t*)0x7fff001fef60 = v14144;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14146;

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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v14540;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint64_t*)0x7fff001fef98 = v14154;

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
    *(uint8_t*)0x7fff001fefb7 = t740;
    *(uint8_t*)0x7fff001fefb6 = t741;
    *(uint8_t*)0x7fff001fefb5 = t742;
    *(uint8_t*)0x7fff001fefb4 = t743;
    *(uint8_t*)0x7fff001fefb3 = t744;
    *(uint8_t*)0x7fff001fefb2 = t745;
    *(uint8_t*)0x7fff001fefb1 = t746;
    *(uint64_t*)0x7fff001fefb0 = v14158;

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

    // 0x1403d901a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14814;

    // 0x14016d8a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14847;

    // 0x14016d8b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14866;

    // 0x14016d8c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v14881;

    // 0x1406c4f95: push rbp
    *(uint8_t*)0x7fff001fee37 = t733;
    *(uint8_t*)0x7fff001fee36 = t734;
    *(uint8_t*)0x7fff001fee35 = t735;
    *(uint8_t*)0x7fff001fee34 = t736;
    *(uint8_t*)0x7fff001fee33 = t737;
    *(uint8_t*)0x7fff001fee32 = t738;
    *(uint8_t*)0x7fff001fee31 = t739;
    *(uint64_t*)0x7fff001fee30 = v14144;

    // 0x1406c4fb0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v14944;

    // 0x1406c5064: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v15008;

    // 0x1406c508d: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v15104;

    // 0x1406c50a3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v15220;

    // 0x1406c50e9: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v15300;

    // 0x1406c5108: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x979bc2f01576a18f;

    // 0x1406c510b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1406c511b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x979bc2f01576a190;

    // 0x1406c5157: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v14970;

    // 0x1406c5161: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xf8;
    *(uint8_t*)0x7fff001fed8e = 0x7f;
    *(uint8_t*)0x7fff001fed8d = 0x45;
    *(uint8_t*)0x7fff001fed8c = 0x6f;
    *(uint8_t*)0x7fff001fed8b = 0x2d;
    *(uint8_t*)0x7fff001fed8a = 0x65;
    *(uint8_t*)0x7fff001fed89 = 0xaf;
    *(uint64_t*)0x7fff001fed88 = v15426;

    // 0x1406c516c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t747;
    *(uint8_t*)0x7fff001fed5e = t748;
    *(uint8_t*)0x7fff001fed5d = t749;
    *(uint8_t*)0x7fff001fed5c = t750;
    *(uint8_t*)0x7fff001fed5b = t751;
    *(uint8_t*)0x7fff001fed5a = t752;
    *(uint8_t*)0x7fff001fed59 = t753;
    *(uint64_t*)0x7fff001fed58 = v15439;

    // 0x1406c5177: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t754;
    *(uint8_t*)0x7fff001fedb6 = t755;
    *(uint8_t*)0x7fff001fedb5 = t756;
    *(uint8_t*)0x7fff001fedb4 = t757;
    *(uint8_t*)0x7fff001fedb3 = t758;
    *(uint8_t*)0x7fff001fedb2 = t759;
    *(uint8_t*)0x7fff001fedb1 = t760;
    *(uint64_t*)0x7fff001fedb0 = v15452;

    // 0x1406c517f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t761;
    *(uint8_t*)0x7fff001fed06 = t762;
    *(uint8_t*)0x7fff001fed05 = t763;
    *(uint8_t*)0x7fff001fed04 = t764;
    *(uint8_t*)0x7fff001fed03 = t765;
    *(uint8_t*)0x7fff001fed02 = t766;
    *(uint8_t*)0x7fff001fed01 = t767;
    *(uint64_t*)0x7fff001fed00 = v15465;

    // 0x1406c518a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v15478;

    // 0x1406c5195: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t768;
    *(uint8_t*)0x7fff001fed4e = t769;
    *(uint8_t*)0x7fff001fed4d = t770;
    *(uint8_t*)0x7fff001fed4c = t771;
    *(uint8_t*)0x7fff001fed4b = t772;
    *(uint8_t*)0x7fff001fed4a = t773;
    *(uint8_t*)0x7fff001fed49 = t774;
    *(uint64_t*)0x7fff001fed48 = v15491;

    // 0x1406c51a3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v15504;

    // 0x1406c51b1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t775;
    *(uint8_t*)0x7fff001fed36 = t776;
    *(uint8_t*)0x7fff001fed35 = t777;
    *(uint8_t*)0x7fff001fed34 = t778;
    *(uint8_t*)0x7fff001fed33 = t779;
    *(uint8_t*)0x7fff001fed32 = t780;
    *(uint8_t*)0x7fff001fed31 = t781;
    *(uint64_t*)0x7fff001fed30 = v15517;

    // 0x1406c51bf: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x84;
    *(uint8_t*)0x7fff001fed1e = 0x3e;
    *(uint8_t*)0x7fff001fed1d = 0x5;
    *(uint8_t*)0x7fff001fed1c = 0x99;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0xcd;
    *(uint8_t*)0x7fff001fed19 = 0x80;
    *(uint64_t*)0x7fff001fed18 = v15530;

    // 0x1406c51cd: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t782;
    *(uint8_t*)0x7fff001fed16 = t783;
    *(uint8_t*)0x7fff001fed15 = t784;
    *(uint8_t*)0x7fff001fed14 = t785;
    *(uint8_t*)0x7fff001fed13 = t786;
    *(uint8_t*)0x7fff001fed12 = t787;
    *(uint8_t*)0x7fff001fed11 = t788;
    *(uint64_t*)0x7fff001fed10 = v15543;

    // 0x1406c51db: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xaa;
    *(uint8_t*)0x7fff001fed0e = 0xe8;
    *(uint8_t*)0x7fff001fed0d = 0xb5;
    *(uint8_t*)0x7fff001fed0c = 0xf5;
    *(uint8_t*)0x7fff001fed0b = 0x37;
    *(uint8_t*)0x7fff001fed0a = 0x59;
    *(uint8_t*)0x7fff001fed09 = 0x95;
    *(uint64_t*)0x7fff001fed08 = v15556;

    // 0x1406c51e9: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t789;
    *(uint8_t*)0x7fff001fed96 = t790;
    *(uint8_t*)0x7fff001fed95 = t791;
    *(uint8_t*)0x7fff001fed94 = t792;
    *(uint8_t*)0x7fff001fed93 = t793;
    *(uint8_t*)0x7fff001fed92 = t794;
    *(uint8_t*)0x7fff001fed91 = t795;
    *(uint64_t*)0x7fff001fed90 = v15569;

    // 0x1406c51f7: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x2e;
    *(uint8_t*)0x7fff001fed26 = 0x25;
    *(uint8_t*)0x7fff001fed25 = 0x9c;
    *(uint8_t*)0x7fff001fed24 = 0x22;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0x71;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v15582;

    // 0x1406c51fe: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff077 = 0xff;
    *(uint8_t*)0x7fff001ff076 = 0xff;
    *(uint8_t*)0x7fff001ff075 = 0xff;
    *(uint8_t*)0x7fff001ff074 = 0xff;
    *(uint8_t*)0x7fff001ff073 = 0xff;
    *(uint8_t*)0x7fff001ff072 = 0x67;
    *(uint8_t*)0x7fff001ff071 = 0x69;
    *(uint64_t*)0x7fff001ff070 = v15379;

    // 0x1406c523d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v15671;

    // 0x1406c5299: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15333;

    // 0x1406c52aa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15366;

    // 0x1406c52c2: cmp r15, r14
    *(bytes<0>*)<sym> = 0x6ed6f15918772981;

    // 0x1406c52c9: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15837;

    // 0x1406c52dc: cmp r15, r14
    *(bytes<0>*)<sym> = 0x6ed6f15918772982;

    // 0x1406c52e3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v15867;

    // 0x1406c52eb: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15880;

    // 0x1406c52ff: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v15720;

    // 0x1406c53d7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v16159;

    // 0x1406c53f0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16201;

    // 0x1406c5404: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v15951;

    // 0x1406c543c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v16299;

    // 0x1406c5485: cmp r13, rax
    *(bytes<0>*)<sym> = 0xda0b4ebefe6ee888;

    // 0x1406c548b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16401;

    // 0x1406c549d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16418;

    // 0x1406c55f9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v16809;

    // 0x1406c5643: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe066892d8508edd1;

    // 0x1406c5673: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16957;

    // 0x1406c5735: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xf1;
    *(uint8_t*)0x7fff001fedce = 0x57;
    *(uint8_t*)0x7fff001fedcd = 0xd3;
    *(uint8_t*)0x7fff001fedcc = 0xc8;
    *(uint8_t*)0x7fff001fedcb = 0x34;
    *(uint8_t*)0x7fff001fedca = 0x68;
    *(uint8_t*)0x7fff001fedc9 = 0xd4;
    *(uint64_t*)0x7fff001fedc8 = v17180;

    // 0x1406c5778: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xa1;
    *(uint8_t*)0x7fff001fed66 = 0xe1;
    *(uint8_t*)0x7fff001fed65 = 0xbb;
    *(uint8_t*)0x7fff001fed64 = 0xb2;
    *(uint8_t*)0x7fff001fed63 = 0x4e;
    *(uint8_t*)0x7fff001fed62 = 0xa4;
    *(uint8_t*)0x7fff001fed61 = 0x78;
    *(uint64_t*)0x7fff001fed60 = v17260;

    // 0x1406c5799: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xf9;
    *(uint8_t*)0x7fff001fed6e = 0x76;
    *(uint8_t*)0x7fff001fed6d = 0x52;
    *(uint8_t*)0x7fff001fed6c = 0xb;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0xb1;
    *(uint8_t*)0x7fff001fed69 = 0x14;
    *(uint64_t*)0x7fff001fed68 = v17300;

    // 0x1406c57a0: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v16502;

    // 0x1406c57ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17335;

    // 0x1406c5803: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v16546;

    // 0x1406c580d: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17449;

    // 0x1406c585c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17557;

    // 0x1406c587b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x52;
    *(uint8_t*)0x7fff001fedc6 = 0x40;
    *(uint8_t*)0x7fff001fedc5 = 0xdd;
    *(uint8_t*)0x7fff001fedc4 = 0x76;
    *(uint8_t*)0x7fff001fedc3 = 0xa9;
    *(uint8_t*)0x7fff001fedc2 = 0xee;
    *(uint8_t*)0x7fff001fedc1 = 0x94;
    *(uint64_t*)0x7fff001fedc0 = v17593;

    // 0x1406c588b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17622;

    // 0x1406c5911: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17789;

    // 0x1406c5929: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xff8e2be7819d33a5;

    // 0x1406c596f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x199237c7189d4923;

    // 0x1406c59af: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeec30ced624a55c7;

    // 0x1406c5a47: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xb5;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x6;
    *(uint8_t*)0x7fff001fee1c = 0xca;
    *(uint8_t*)0x7fff001fee1b = 0x37;
    *(uint8_t*)0x7fff001fee1a = 0xd;
    *(uint8_t*)0x7fff001fee19 = 0xac;
    *(uint64_t*)0x7fff001fee18 = v18191;

    // 0x1406c5a66: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18226;

    // 0x1406c5a89: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18264;

    // 0x1406c5ad4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18380;

    // 0x1406c5b13: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x79;
    *(uint8_t*)0x7fff001fedb6 = 0xe3;
    *(uint8_t*)0x7fff001fedb5 = 0x48;
    *(uint8_t*)0x7fff001fedb4 = 0x21;
    *(uint8_t*)0x7fff001fedb3 = 0x91;
    *(uint8_t*)0x7fff001fedb2 = 0x28;
    *(uint8_t*)0x7fff001fedb1 = 0x7c;
    *(uint64_t*)0x7fff001fedb0 = v18467;

    // 0x1406c5be5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t796;
    *(uint8_t*)0x7fff001fedfe = t797;
    *(uint8_t*)0x7fff001fedfd = t798;
    *(uint8_t*)0x7fff001fedfc = t799;
    *(uint8_t*)0x7fff001fedfb = t800;
    *(uint8_t*)0x7fff001fedfa = t801;
    *(uint8_t*)0x7fff001fedf9 = t802;
    *(uint64_t*)0x7fff001fedf8 = v18707;

    // 0x1406c5c9c: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18007;

    // 0x1406c5ca7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v18976;

    // 0x1406c5d24: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t803;
    *(uint8_t*)0x7fff001fedf6 = t804;
    *(uint8_t*)0x7fff001fedf5 = t805;
    *(uint8_t*)0x7fff001fedf4 = t806;
    *(uint8_t*)0x7fff001fedf3 = t807;
    *(uint8_t*)0x7fff001fedf2 = t808;
    *(uint8_t*)0x7fff001fedf1 = t809;
    *(uint64_t*)0x7fff001fedf0 = v19112;

    // 0x1406c5d95: mov eax, r11d
    *(bytes<0>*)<sym> = t810;

    // 0x1406c5d98: and eax, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x1406c5d9a: add eax, eax
    *(bytes<0>*)<sym> = t812;

    // 0x1406c5d9c: lea ebx, [r11 + rcx]
    *(bytes<0>*)<sym> = t813;

    // 0x1406c5da6: and ebx, r9d
    *(bytes<0>*)<sym> = t814;

    // 0x1406c5da9: neg eax
    *(bytes<0>*)<sym> = t815;

    // 0x1406c5dab: lea r14d, [r11 + rax]
    *(bytes<0>*)<sym> = t816;

    // 0x1406c5daf: add r14d, 0x3bf8ab9
    *(bytes<0>*)<sym> = t817;

    // 0x1406c5db6: and r14d, r9d
    *(bytes<0>*)<sym> = t818;

    // 0x1406c5dc7: and edi, 0xefa296
    *(bytes<0>*)<sym> = t819;

    // 0x1406c5dcf: cmp ebx, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x1406c5dd7: cmp r14d, ebx
    *(bytes<0>*)<sym> = t821;

    // 0x1406c5ddd: add eax, esi
    *(bytes<0>*)<sym> = t822;

    // 0x1406c5de4: lea r10d, [rax + rcx]
    *(bytes<0>*)<sym> = t823;

    // 0x1406c5deb: and ebx, r9d
    *(bytes<0>*)<sym> = t824;

    // 0x1406c5dee: sub r10d, edi
    *(bytes<0>*)<sym> = t825;

    // 0x1406c5df1: sub r10d, edx
    *(bytes<0>*)<sym> = t826;

    // 0x1406c5df4: and r9d, r10d
    *(bytes<0>*)<sym> = t827;

    // 0x1406c5e17: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x48;
    *(uint8_t*)0x7fff001fee16 = 0x1b;
    *(uint8_t*)0x7fff001fee15 = 0xa8;
    *(uint8_t*)0x7fff001fee14 = 0x6b;
    *(uint8_t*)0x7fff001fee13 = 0xcb;
    *(uint8_t*)0x7fff001fee12 = 0x17;
    *(uint8_t*)0x7fff001fee11 = 0x5;
    *(uint64_t*)0x7fff001fee10 = v19427;

    // 0x1406c5e1b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t828;

    // 0x1406c5e2b: cmp ebx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1406c5e33: cmp r9d, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x1406c5e41: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = 0xb5;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x6;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v19491;

    // 0x1406c5e4b: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v19504;

    // 0x1406c5e53: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x79;
    *(uint8_t*)0x7fff001fee76 = 0xe3;
    *(uint8_t*)0x7fff001fee75 = 0x48;
    *(uint8_t*)0x7fff001fee74 = 0x21;
    *(uint8_t*)0x7fff001fee73 = 0x91;
    *(uint8_t*)0x7fff001fee72 = 0x28;
    *(uint8_t*)0x7fff001fee71 = 0x7c;
    *(uint64_t*)0x7fff001fee70 = v19517;

    // 0x1406c5e5b: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t831;
    *(uint8_t*)0x7fff001feece = t832;
    *(uint8_t*)0x7fff001feecd = t833;
    *(uint8_t*)0x7fff001feecc = t834;
    *(uint8_t*)0x7fff001feecb = t835;
    *(uint8_t*)0x7fff001feeca = t836;
    *(uint8_t*)0x7fff001feec9 = t837;
    *(uint64_t*)0x7fff001feec8 = v19530;

    // 0x1406c5e62: mov qword ptr [rax + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v18840;

    // 0x1406c5e6d: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v19554;

    // 0x1406c5e74: mov qword ptr [rax + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = 0x84;
    *(uint8_t*)0x7fff001fef46 = 0x3e;
    *(uint8_t*)0x7fff001fef45 = 0x5;
    *(uint8_t*)0x7fff001fef44 = 0x99;
    *(uint8_t*)0x7fff001fef43 = 0x25;
    *(uint8_t*)0x7fff001fef42 = 0xcd;
    *(uint8_t*)0x7fff001fef41 = 0x80;
    *(uint64_t*)0x7fff001fef40 = v19065;

    // 0x1406c5e7f: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t838;
    *(uint8_t*)0x7fff001fef66 = t839;
    *(uint8_t*)0x7fff001fef65 = t840;
    *(uint8_t*)0x7fff001fef64 = t841;
    *(uint8_t*)0x7fff001fef63 = t842;
    *(uint8_t*)0x7fff001fef62 = t843;
    *(uint8_t*)0x7fff001fef61 = t844;
    *(uint64_t*)0x7fff001fef60 = v19578;

    // 0x1406c5e86: mov qword ptr [rax + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = 0xaa;
    *(uint8_t*)0x7fff001fef9e = 0xe8;
    *(uint8_t*)0x7fff001fef9d = 0xb5;
    *(uint8_t*)0x7fff001fef9c = 0xf5;
    *(uint8_t*)0x7fff001fef9b = 0x37;
    *(uint8_t*)0x7fff001fef9a = 0x59;
    *(uint8_t*)0x7fff001fef99 = 0x95;
    *(uint64_t*)0x7fff001fef98 = v19177;

    // 0x1406c5e93: or edi, edx
    *(bytes<0>*)<sym> = t845;

    // 0x1406c5eba: movzx eax, cl
    *(bytes<0>*)<sym> = t846;
    *(bytes<0>*)<sym> = t847;

    // 0x1406c5f09: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19777;

    // 0x1406c5f37: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v19820;

    // 0x140424707: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x14042470c;

    // 0x140424714: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x140424718;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0xc5;
    *(uint8_t*)0x7fff001feff6 = 0x4f;
    *(uint8_t*)0x7fff001feff5 = 0xdf;
    *(uint8_t*)0x7fff001feff4 = 0xed;
    *(uint8_t*)0x7fff001feff3 = 0xec;
    *(uint8_t*)0x7fff001feff2 = 0x8d;
    *(uint8_t*)0x7fff001feff1 = 0x36;
    *(uint64_t*)0x7fff001feff0 = v20051;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t848;
    *(uint8_t*)0x7fff001fefee = t849;
    *(uint8_t*)0x7fff001fefed = t850;
    *(uint8_t*)0x7fff001fefec = t851;
    *(uint8_t*)0x7fff001fefeb = t852;
    *(uint8_t*)0x7fff001fefea = t853;
    *(uint8_t*)0x7fff001fefe9 = t854;
    *(uint64_t*)0x7fff001fefe8 = v20059;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0xaa;
    *(uint8_t*)0x7fff001fefe6 = 0xe8;
    *(uint8_t*)0x7fff001fefe5 = 0xb5;
    *(uint8_t*)0x7fff001fefe4 = 0xf5;
    *(uint8_t*)0x7fff001fefe3 = 0x37;
    *(uint8_t*)0x7fff001fefe2 = 0x59;
    *(uint8_t*)0x7fff001fefe1 = 0x95;
    *(uint64_t*)0x7fff001fefe0 = v20091;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v20089;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xc12dfd5b77dfc69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

# Devirtualized pseudocode — chain driver_14040bdb4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bdb4` |
| seed | `0x3a6a5b33eb839d7f` |
| insns_emulated | `3801` |
| expected_insns | `1120` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7db738f60a537953` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 6344 |
| stmts after lifting | 2373 |
| constant-only writes before fold | 1190 |
| constant-only writes after fold  | 1190 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x7db738f60a536529
   rcx = 0x7e3fbdb426976daa
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7db738f60a537955
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3063)
    t2 = (v3073 + v3411)
    t3 = zext<?>(v4200)
    t4 = concat(v4088, v4089, v4090, v4091, v4224, v4225, v4226, v4227)
    t5 = (v5062 + concat(v4088, v4089, v4090, v4091, v4224, v4225, v4226, v4227))
    t6 = (v5179 ^ v5175)
    t7 = (v5181 * v5175)
    t8 = (v5192 >> 0x3c)
    t9 = (v5201 >> 0x20)
   t10 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t11 = (v5219 ^ v5217)
   t12 = (v5221 * v5217)
   t13 = (v5232 >> 0x3c)
   t14 = (v5241 >> 0x20)
   t15 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t16 = (v5210 ^ v5188)
   t17 = (v5257 * v5175)
   t18 = (v5250 ^ v5228)
   t19 = (v5268 * v5217)
   t20 = (v5275 ^ v5264)
   t21 = (v5286 ^ v5279)
   t22 = (v5297 ^ v5295)
   t23 = (v5299 * v5295)
   t24 = (v5310 >> 0x3c)
   t25 = (v5319 >> 0x20)
   t26 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t27 = (v5328 ^ v5306)
   t28 = (v5335 * v5295)
   t29 = (v5342 ^ v5264)
   t30 = (v5353 ^ v5346)
   t31 = (v5364 ^ v5362)
   t32 = (v5366 * v5362)
   t33 = (v5377 >> 0x3c)
   t34 = (v5386 >> 0x20)
   t35 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t36 = (v5355 | v5288)
   t37 = (v5395 ^ v5373)
   t38 = (v5409 * v5362)
   t39 = (v5416 ^ v5264)
   t40 = (v5427 ^ v5420)
   t41 = (v5429 | v5402)
   t42 = concat(0x0, ((v5469 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5475)
   t44 = (v5498 ^ v5496)
   t45 = (v5500 * v5496)
   t46 = (v5511 >> 0x3c)
   t47 = (v5520 >> 0x20)
   t48 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t49 = (v5529 ^ v5507)
   t50 = (v5536 * v5496)
   t51 = (v5543 ^ v5264)
   t52 = (v5573 - v5565)
   t53 = (v5583 + v5575)
   t54 = (v5595 ^ v5593)
   t55 = (v5597 * v5593)
   t56 = (v5608 >> 0x3c)
   t57 = (v5617 >> 0x20)
   t58 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
   t59 = (v5585 * v5483)
   t60 = (v5633 + v5565)
   t61 = (v5626 ^ v5604)
   t62 = (v5645 * v5593)
   t63 = (v5656 ^ v5658)
   t64 = (v5660 * v5658)
   t65 = (v5671 >> 0x3c)
   t66 = (v5680 >> 0x20)
   t67 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t68 = (v5689 ^ v5667)
   t69 = (v5696 * v5658)
   t70 = (v5652 ^ v5703)
   t71 = (v5714 ^ v5716)
   t72 = (v5718 * v5716)
   t73 = (v5729 >> 0x3c)
   t74 = (v5738 >> 0x20)
   t75 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t76 = (v5754 ^ v5707)
   t77 = (v5747 ^ v5725)
   t78 = (v5763 * v5716)
   t79 = (v5770 ^ v5703)
   t80 = (v5781 ^ v5774)
   t81 = (v5814 - v5637)
   t82 = (v5783 | v5756)
   t83 = concat(0xa612d7, ((v5846 == 1) ? 0x1 : 0x0))
   t84 = (v5857 ^ v5870)
   t85 = (v5872 * v5870)
   t86 = (v5883 >> 0x3c)
   t87 = (v5892 >> 0x20)
   t88 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
   t89 = (v5901 ^ v5879)
   t90 = (v5908 * v5870)
   t91 = (v5915 ^ v5703)
   t92 = concat(0x0, ((v5934 == 1) ? 0x1 : 0x0))
   t93 = (v5962 ^ v5964)
   t94 = (v5966 * v5964)
   t95 = (v5977 >> 0x3c)
   t96 = (v5986 >> 0x20)
   t97 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
   t98 = (v5995 ^ v5973)
   t99 = (v6002 * v5964)
  t100 = (v6009 ^ v5703)
  t101 = (v6031 - v5637)
  t102 = (v6049 + v6041)
  t103 = (v6061 ^ v6059)
  t104 = (v6063 * v6059)
  t105 = (v6074 >> 0x3c)
  t106 = (v6083 >> 0x20)
  t107 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t108 = (v6101 ^ v6099)
  t109 = (v6103 * v6099)
  t110 = (v6114 >> 0x3c)
  t111 = (v6123 >> 0x20)
  t112 = (v6125 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
  t113 = (v6092 ^ v6070)
  t114 = (v6139 * v6059)
  t115 = (v6132 ^ v6110)
  t116 = (v6150 * v6099)
  t117 = (v6157 ^ v6146)
  t118 = (v6168 ^ v6161)
  t119 = (v6179 ^ v6177)
  t120 = (v6181 * v6177)
  t121 = (v6192 >> 0x3c)
  t122 = (v6201 >> 0x20)
  t123 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
  t124 = (v6210 ^ v6188)
  t125 = (v6217 * v6177)
  t126 = (v6224 ^ v6146)
  t127 = (v6235 ^ v6228)
  t128 = (v6246 ^ v6244)
  t129 = (v6248 * v6244)
  t130 = (v6259 >> 0x3c)
  t131 = (v6268 >> 0x20)
  t132 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
  t133 = (v6237 | v6170)
  t134 = (v6277 ^ v6255)
  t135 = (v6291 * v6244)
  t136 = (v6298 ^ v6146)
  t137 = (v6309 ^ v6302)
  t138 = (v6343 - v6335)
  t139 = (v6311 | v6284)
  t140 = concat(0x0, ((v6375 == 1) ? 0x1 : 0x0))
  t141 = (v6392 ^ v6390)
  t142 = (v6394 * v6390)
  t143 = (v6405 >> 0x3c)
  t144 = (v6414 >> 0x20)
  t145 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t146 = (v6423 ^ v6401)
  t147 = (v6430 * v6390)
  t148 = (v6437 ^ v6146)
  t149 = (v6441 - v5637)
  t150 = (v6480 + v6472)
  t151 = (v6335 + v2792)
  t152 = (v6506 + v6498)
  t153 = (v6554 - v6588)
  t154 = -(v6588)
  t155 = (v6633 >> 0x10)
  t156 = (v6644 + v6635)
  t157 = (v6660 * v6662)
  t158 = (v6652 - v6664)
  t159 = (v6606 - v6664)
  t160 = (v6712 - v6688)
  t161 = (v6704 + v6688)
  t162 = (v6832 - v6813)
  t163 = (v6834 + v6842)
  t164 = (v6844 - v6895)
  t165 = (v6897 * v6662)
  t166 = zext<?>(v6920)
  t167 = zext<?>(v6923)
  t168 = zext<?>(v6931)
  t169 = zext<?>(v6942)
  t170 = zext<?>(v6947)
  t171 = zext<?>(v6955)
  t172 = zext<?>(v6964)
  t173 = zext<?>(v6973)
  t174 = zext<?>(v6982)
  t175 = (v6990 >> 0x1d)
  t176 = (v6999 >> 0x1c)
  t177 = zext<?>(v7010)
  t178 = concat(0x0, ((v7027 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7052)
  t181 = zext<?>(v7063)
  t182 = zext<?>(v7068)
  t183 = zext<?>(v7077)
  t184 = (v7078 << 0x1d)
  t185 = (v6983 | v7088)
  t186 = zext<?>(v7102)
  t187 = zext<?>(v7110)
  t188 = (v7118 >> 0x3a)
  t189 = (v7001 >> 0x39)
  t190 = concat(extract<63:8>(v7127), (extract<7:0>(v7127) & 0x13))
  t191 = concat(extract<63:8>(v7053), ((v7146 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x1e9fcf, ((v7161 == 1) ? 0x1 : 0x0))
  t194 = concat(0x1e9fcf, (((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))))
  t195 = concat(0x0, (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7186)
  t197 = zext<?>(v7195)
  t198 = concat(extract<63:8>(v7196), ((v7209 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, ((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)))
  t200 = concat(0x0, (((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13)))
  t202 = concat(0x1e9fcf, ((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)))
  t203 = concat(0x1e9fcf, (((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)) - ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13))))
  t204 = concat(0x1e9fcf, ((((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)) - ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13))) + 0x9))
  t205 = zext<?>(v7260)
  t206 = (v7261 << 0x3a)
  t207 = (v7095 & v7270)
  t208 = (v7272 - v7279)
  t209 = (v7289 + v7263)
  t210 = (v7297 - v6891)
  t211 = (v7305 - v6916)
  t212 = (v7313 + v7321)
  t213 = (v7370 - v6916)
  t214 = (v7358 - v6916)
  t215 = (v7418 + v7408)
  t216 = (v7428 + v6916)
  t217 = (v7460 + v7452)
  t218 = (v7484 >> 0x1d)
  t219 = zext<?>(v7495)
  t220 = zext<?>(v7498)
  t221 = zext<?>(v7506)
  t222 = zext<?>(v7515)
  t223 = (v7516 << 0x1d)
  t224 = zext<?>(v7533)
  t225 = zext<?>(v7536)
  t226 = (v7537 | v7526)
  t227 = zext<?>(v7553)
  t228 = zext<?>(v7556)
  t229 = (v7568 - v7561)
  t230 = (v7570 + v7578)
  t231 = (v7588 | v5017)
  t232 = (v7608 * v7580)
  t233 = zext<?>(v7619)
  t234 = zext<?>(v7627)
  t235 = zext<?>(v7630)
  t236 = zext<?>(v7638)
  t237 = zext<?>(v7646)
  t238 = concat(0x0, (((~(v7665) & ~(v7669)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7673)
  t240 = zext<?>(v7682)
  t241 = zext<?>(v7691)
  t242 = zext<?>(v7699)
  t243 = concat(extract<63:8>(v7620), ((v7713 == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, ((((~(v7665) & ~(v7669)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0)))
  t245 = concat(extract<63:8>(v7620), (((~(v7726) & ~(v7730)) == 1) ? 0x1 : 0x0))
  t246 = concat(extract<63:8>(v7620), ((((~(v7726) & ~(v7730)) == 1) ? 0x1 : 0x0) | ((((~(v7665) & ~(v7669)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0))))
  t247 = concat(extract<63:8>(v7620), (((((~(v7726) & ~(v7730)) == 1) ? 0x1 : 0x0) | ((((~(v7665) & ~(v7669)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0))) - zext<?>(v7743)))
  t248 = (v7544 & v7796)
  t249 = (v7561 + v7615)
  t250 = (v7798 - v7805)
  t251 = (v7813 + v7821)
  t252 = concat(extract<63:8>(v7620), -((((((~(v7726) & ~(v7730)) == 1) ? 0x1 : 0x0) | ((((~(v7665) & ~(v7669)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0))) - zext<?>(v7743))))
  t253 = zext<?>(v7840)
  t254 = (v7841 << 0x3a)
  t255 = (v7823 + v7843)
  t256 = (v7580 - v7615)
  t257 = (v7868 - v7805)
  t258 = (v7919 + v7911)
  t259 = (v7945 + v7937)
  t260 = (v8020 * v8028)
  t261 = (v8010 - v8030)
  t262 = (v8042 + v8034)
  t263 = (v8064 + v8056)
  t264 = (v8086 + v8078)
  t265 = (v8130 * v7980)
  t266 = (v8139 + v8143)
  t267 = (v8164 - v5047)
  t268 = (v8174 * v8028)
  t269 = (v8180 - v8176)
  t270 = (v8166 - v8176)
  t271 = (v8228 - v8176)
  t272 = (v8272 + v8176)
  t273 = (v8333 * v5476)
  t274 = (v8327 + v8341)
  t275 = (v8353 - v8345)
  t276 = (v8363 + v8355)
  t277 = (v8341 + v8329)
  t278 = (v8385 + v8377)
  t279 = (v8416 + v5547)
  t280 = (v8457 + v8449)
  t281 = (v8479 + v8030)
  t282 = (v8527 + v8519)
  t283 = (v8529 + v6531)
  t284 = (v8727 * v8725)
  t285 = (v8733 >> 0x20)
  t286 = (v8742 >> 0x3c)
  t287 = (v8751 >> (zext<64>(extract<7:0>(v8744)) & 0x3f))
  t288 = (v8719 - v8721)
  t289 = (v8753 ^ v8729)
  t290 = (v8769 * v8725)
  t291 = (v8776 ^ v8723)
  t292 = (v8735 >> (zext<64>(extract<7:0>(v8744)) & 0x3f))
  t293 = (v8794 * v8780)
  t294 = (v8787 ^ v8729)
  t295 = (v8800 * v8725)
  t296 = (v8807 ^ v8723)
  t297 = (v8818 * v8811)
  t298 = (v8824 ^ v8723)
  t299 = (v8826 ^ v8820)
  t300 = (v8840 - v8796)
  t301 = extract<63:56>(v2048)
  t302 = extract<55:48>(v2048)
  t303 = extract<47:40>(v2048)
  t304 = extract<39:32>(v2048)
  t305 = extract<31:24>(v2048)
  t306 = extract<23:16>(v2048)
  t307 = extract<15:8>(v2048)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2054)
  t316 = extract<55:48>(v2054)
  t317 = extract<47:40>(v2054)
  t318 = extract<39:32>(v2054)
  t319 = extract<31:24>(v2054)
  t320 = extract<23:16>(v2054)
  t321 = extract<15:8>(v2054)
  t322 = extract<63:56>(v2058)
  t323 = extract<55:48>(v2058)
  t324 = extract<47:40>(v2058)
  t325 = extract<39:32>(v2058)
  t326 = extract<31:24>(v2058)
  t327 = extract<23:16>(v2058)
  t328 = extract<15:8>(v2058)
  t329 = extract<63:56>(v2056)
  t330 = extract<55:48>(v2056)
  t331 = extract<47:40>(v2056)
  t332 = extract<39:32>(v2056)
  t333 = extract<31:24>(v2056)
  t334 = extract<23:16>(v2056)
  t335 = extract<15:8>(v2056)
  t336 = extract<63:56>(v2051)
  t337 = extract<55:48>(v2051)
  t338 = extract<47:40>(v2051)
  t339 = extract<39:32>(v2051)
  t340 = extract<31:24>(v2051)
  t341 = extract<23:16>(v2051)
  t342 = extract<15:8>(v2051)
  t343 = extract<63:56>(v2053)
  t344 = extract<55:48>(v2053)
  t345 = extract<47:40>(v2053)
  t346 = extract<39:32>(v2053)
  t347 = extract<31:24>(v2053)
  t348 = extract<23:16>(v2053)
  t349 = extract<15:8>(v2053)
  t350 = extract<63:56>(v2055)
  t351 = extract<55:48>(v2055)
  t352 = extract<47:40>(v2055)
  t353 = extract<39:32>(v2055)
  t354 = extract<31:24>(v2055)
  t355 = extract<23:16>(v2055)
  t356 = extract<15:8>(v2055)
  t357 = extract<63:56>(v2057)
  t358 = extract<55:48>(v2057)
  t359 = extract<47:40>(v2057)
  t360 = extract<39:32>(v2057)
  t361 = extract<31:24>(v2057)
  t362 = extract<23:16>(v2057)
  t363 = extract<15:8>(v2057)
  t364 = extract<63:56>(v2403)
  t365 = extract<55:48>(v2403)
  t366 = extract<47:40>(v2403)
  t367 = extract<39:32>(v2403)
  t368 = extract<31:24>(v2403)
  t369 = extract<23:16>(v2403)
  t370 = extract<15:8>(v2403)
  t371 = extract<63:56>(v2059)
  t372 = extract<55:48>(v2059)
  t373 = extract<47:40>(v2059)
  t374 = extract<39:32>(v2059)
  t375 = extract<31:24>(v2059)
  t376 = extract<23:16>(v2059)
  t377 = extract<15:8>(v2059)
  t378 = extract<63:56>(v2049)
  t379 = extract<55:48>(v2049)
  t380 = extract<47:40>(v2049)
  t381 = extract<39:32>(v2049)
  t382 = extract<31:24>(v2049)
  t383 = extract<23:16>(v2049)
  t384 = extract<15:8>(v2049)
  t385 = extract<63:56>(v2918)
  t386 = extract<55:48>(v2918)
  t387 = extract<47:40>(v2918)
  t388 = extract<39:32>(v2918)
  t389 = extract<31:24>(v2918)
  t390 = extract<23:16>(v2918)
  t391 = extract<15:8>(v2918)
  t392 = extract<63:56>(v2966)
  t393 = extract<55:48>(v2966)
  t394 = extract<47:40>(v2966)
  t395 = extract<39:32>(v2966)
  t396 = extract<31:24>(v2966)
  t397 = extract<23:16>(v2966)
  t398 = extract<15:8>(v2966)
  t399 = extract<63:56>(v2995)
  t400 = extract<55:48>(v2995)
  t401 = extract<47:40>(v2995)
  t402 = extract<39:32>(v2995)
  t403 = extract<31:24>(v2995)
  t404 = extract<23:16>(v2995)
  t405 = extract<15:8>(v2995)
  t406 = extract<63:56>(v3022)
  t407 = extract<55:48>(v3022)
  t408 = extract<47:40>(v3022)
  t409 = extract<39:32>(v3022)
  t410 = extract<31:24>(v3022)
  t411 = extract<23:16>(v3022)
  t412 = extract<15:8>(v3022)
  t413 = extract<63:56>(v3050)
  t414 = extract<55:48>(v3050)
  t415 = extract<47:40>(v3050)
  t416 = extract<39:32>(v3050)
  t417 = extract<31:24>(v3050)
  t418 = extract<23:16>(v3050)
  t419 = extract<15:8>(v3050)
  t420 = extract<31:0>(v2059)
  t421 = extract<63:56>(v3048)
  t422 = extract<55:48>(v3048)
  t423 = extract<47:40>(v3048)
  t424 = extract<39:32>(v3048)
  t425 = extract<31:24>(v3048)
  t426 = extract<23:16>(v3048)
  t427 = extract<15:8>(v3048)
  t428 = extract<63:56>(v3430)
  t429 = extract<55:48>(v3430)
  t430 = extract<47:40>(v3430)
  t431 = extract<39:32>(v3430)
  t432 = extract<31:24>(v3430)
  t433 = extract<23:16>(v3430)
  t434 = extract<15:8>(v3430)
  t435 = -(v3063)
  t436 = extract<63:56>(v5072)
  t437 = extract<55:48>(v5072)
  t438 = extract<47:40>(v5072)
  t439 = extract<39:32>(v5072)
  t440 = extract<31:24>(v5072)
  t441 = extract<23:16>(v5072)
  t442 = extract<15:8>(v5072)
  t443 = (extract<31:0>(v5473) & 0x1)
  t444 = extract<63:56>(v5476)
  t445 = extract<55:48>(v5476)
  t446 = extract<47:40>(v5476)
  t447 = extract<39:32>(v5476)
  t448 = extract<31:24>(v5475)
  t449 = extract<23:16>(v5475)
  t450 = extract<15:8>(v5475)
  t451 = extract<63:56>(v5547)
  t452 = extract<55:48>(v5547)
  t453 = extract<47:40>(v5547)
  t454 = extract<39:32>(v5547)
  t455 = extract<31:24>(v5547)
  t456 = extract<23:16>(v5547)
  t457 = extract<15:8>(v5547)
  t458 = (v5919 - v5926)
  t459 = extract<63:56>(v6013)
  t460 = extract<55:48>(v6013)
  t461 = extract<47:40>(v6013)
  t462 = extract<39:32>(v6013)
  t463 = extract<31:24>(v6013)
  t464 = extract<23:16>(v6013)
  t465 = extract<15:8>(v6013)
  t466 = extract<63:56>(v6531)
  t467 = extract<55:48>(v6531)
  t468 = extract<47:40>(v6531)
  t469 = extract<39:32>(v6531)
  t470 = extract<31:24>(v6531)
  t471 = extract<23:16>(v6531)
  t472 = extract<15:8>(v6531)
  t473 = extract<63:56>(v6772)
  t474 = extract<55:48>(v6772)
  t475 = extract<47:40>(v6772)
  t476 = extract<39:32>(v6772)
  t477 = extract<31:24>(v6772)
  t478 = extract<23:16>(v6772)
  t479 = extract<15:8>(v6772)
  t480 = extract<63:56>(v6897)
  t481 = extract<55:48>(v6897)
  t482 = extract<47:40>(v6897)
  t483 = extract<39:32>(v6897)
  t484 = extract<31:24>(v6897)
  t485 = extract<23:16>(v6897)
  t486 = extract<15:8>(v6897)
  t487 = extract<31:0>(v5177)
  t488 = (v6920 & 0x4550c04)
  t489 = (v6923 + v6923)
  t490 = extract<31:0>((v5177 + v6940))
  t491 = (v6942 & 0x1fffffff)
  t492 = -(v6931)
  t493 = (v6955 + extract<31:0>(v5177))
  t494 = (v6964 + 0x14550c04)
  t495 = (v6973 & 0x1fffffff)
  t496 = (extract<31:0>(v7003) & 0x1d3f9fe9)
  t497 = (v6947 - 0x14550c04)
  t498 = (v6982 - v6947)
  t499 = (extract<31:0>(v6992) + extract<31:0>(v7033))
  t500 = extract<31:0>((v7053 + v7061))
  t501 = (v7063 - v7010)
  t502 = (v7068 - extract<31:0>(v7050))
  t503 = (v7063 & 0x1fffffff)
  t504 = (v7077 & 0x1fffffff)
  t505 = (v7052 & 0x1fffffff)
  t506 = (v7102 - 0x1e9fcff4)
  t507 = (v7110 - v7102)
  t508 = (v7010 + extract<31:0>(v7050))
  t509 = -(v7186)
  t510 = (v7195 & 0x1fffffff)
  t511 = ((((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)) - ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13))) + 0x9)
  t512 = zext<?>(v7259)
  t513 = extract<31:0>(v7486)
  t514 = (v7495 | 0x7ffff)
  t515 = (0x7ffff + extract<31:0>(v7486))
  t516 = (v7506 - v7498)
  t517 = extract<31:0>(v7482)
  t518 = (v7533 & 0x1fffffff)
  t519 = extract<31:0>(v7551)
  t520 = extract<31:0>((0xffffffffffffffff + v7482))
  t521 = extract<63:56>(v7590)
  t522 = extract<55:48>(v7590)
  t523 = extract<47:40>(v7590)
  t524 = extract<39:32>(v7590)
  t525 = extract<31:24>(v7590)
  t526 = extract<23:16>(v7590)
  t527 = extract<15:8>(v7590)
  t528 = (v7553 & 0x1fffffff)
  t529 = (v7627 & 0x1fffffff)
  t530 = (v7515 & 0x1fffffff)
  t531 = (v7556 & 0x1fffffff)
  t532 = (v7619 - v7646)
  t533 = (extract<31:0>(v7486) + extract<31:0>(v7671))
  t534 = (v7673 + 0x7ffff)
  t535 = (v7682 & 0x1fffffff)
  t536 = (v7498 + extract<31:0>(v7671))
  t537 = (v7699 & 0x1fffffff)
  t538 = (v7638 - v7691)
  t539 = (v7691 - v7630)
  t540 = extract<63:56>(v7751)
  t541 = extract<55:48>(v7751)
  t542 = extract<47:40>(v7751)
  t543 = extract<39:32>(v7751)
  t544 = extract<31:24>(v7751)
  t545 = extract<23:16>(v7751)
  t546 = extract<15:8>(v7751)
  t547 = extract<63:56>(v7764)
  t548 = extract<55:48>(v7764)
  t549 = extract<47:40>(v7764)
  t550 = extract<39:32>(v7764)
  t551 = extract<31:24>(v7764)
  t552 = extract<23:16>(v7764)
  t553 = extract<15:8>(v7764)
  t554 = extract<63:56>(v7474)
  t555 = extract<55:48>(v7474)
  t556 = extract<47:40>(v7474)
  t557 = extract<39:32>(v7474)
  t558 = extract<31:24>(v7474)
  t559 = extract<23:16>(v7474)
  t560 = extract<15:8>(v7474)
  t561 = -((((((~(v7726) & ~(v7730)) == 1) ? 0x1 : 0x0) | ((((~(v7665) & ~(v7669)) == 1) ? 0x1 : 0x0) & ((v7713 == 1) ? 0x1 : 0x0))) - zext<?>(v7743)))
  t562 = zext<?>(v7839)
  t563 = extract<63:56>(v7959)
  t564 = extract<55:48>(v7959)
  t565 = extract<47:40>(v7959)
  t566 = extract<39:32>(v7959)
  t567 = extract<31:24>(v7959)
  t568 = extract<23:16>(v7959)
  t569 = extract<15:8>(v7959)
  t570 = extract<63:56>(v8145)
  t571 = extract<55:48>(v8145)
  t572 = extract<47:40>(v8145)
  t573 = extract<39:32>(v8145)
  t574 = extract<31:24>(v8145)
  t575 = extract<23:16>(v8145)
  t576 = extract<15:8>(v8145)
  t577 = extract<63:56>(v8304)
  t578 = extract<55:48>(v8304)
  t579 = extract<47:40>(v8304)
  t580 = extract<39:32>(v8304)
  t581 = extract<31:24>(v8304)
  t582 = extract<23:16>(v8304)
  t583 = extract<15:8>(v8304)
  t584 = extract<63:56>(v8395)
  t585 = extract<55:48>(v8395)
  t586 = extract<47:40>(v8395)
  t587 = extract<39:32>(v8395)
  t588 = extract<31:24>(v8395)
  t589 = extract<23:16>(v8395)
  t590 = extract<15:8>(v8395)
  t591 = extract<63:56>(v8424)
  t592 = extract<55:48>(v8424)
  t593 = extract<47:40>(v8424)
  t594 = extract<39:32>(v8424)
  t595 = extract<31:24>(v8424)
  t596 = extract<23:16>(v8424)
  t597 = extract<15:8>(v8424)
  t598 = extract<63:56>(v8609)
  t599 = extract<55:48>(v8609)
  t600 = extract<47:40>(v8609)
  t601 = extract<39:32>(v8609)
  t602 = extract<31:24>(v8609)
  t603 = extract<23:16>(v8609)
  t604 = extract<15:8>(v8609)
  t605 = extract<63:56>(v8585)
  t606 = extract<55:48>(v8585)
  t607 = extract<47:40>(v8585)
  t608 = extract<39:32>(v8585)
  t609 = extract<31:24>(v8585)
  t610 = extract<23:16>(v8585)
  t611 = extract<15:8>(v8585)
  t612 = extract<63:56>(v8593)
  t613 = extract<55:48>(v8593)
  t614 = extract<47:40>(v8593)
  t615 = extract<39:32>(v8593)
  t616 = extract<31:24>(v8593)
  t617 = extract<23:16>(v8593)
  t618 = extract<15:8>(v8593)
  t619 = extract<63:56>(v8625)
  t620 = extract<55:48>(v8625)
  t621 = extract<47:40>(v8625)
  t622 = extract<39:32>(v8625)
  t623 = extract<31:24>(v8625)
  t624 = extract<23:16>(v8625)
  t625 = extract<15:8>(v8625)
  t626 = extract<63:56>(v8623)
  t627 = extract<55:48>(v8623)
  t628 = extract<47:40>(v8623)
  t629 = extract<39:32>(v8623)
  t630 = extract<31:24>(v8623)
  t631 = extract<23:16>(v8623)
  t632 = extract<15:8>(v8623)
  t633 = extract<7:0>(v8842)
  t634 = (0x2 * extract<7:0>(v8842))
  t635 = (0x3 * extract<7:0>(v8842))
  t636 = (0x4 * extract<7:0>(v8842))
  t637 = (0x5 * extract<7:0>(v8842))
  t638 = (0x6 * extract<7:0>(v8842))
  t639 = (0x7 * extract<7:0>(v8842))
  t640 = (0x8 * extract<7:0>(v8842))
  t641 = (0x9 * extract<7:0>(v8842))
  t642 = (0xa * extract<7:0>(v8842))
  t643 = (0xb * extract<7:0>(v8842))
  t644 = (0xc * extract<7:0>(v8842))
  t645 = (0xd * extract<7:0>(v8842))
  t646 = (0xe * extract<7:0>(v8842))
  t647 = (0xf * extract<7:0>(v8842))
  t648 = (0x10 * extract<7:0>(v8842))
  t649 = (0x11 * extract<7:0>(v8842))
  t650 = (0x12 * extract<7:0>(v8842))
  t651 = (0x13 * extract<7:0>(v8842))
  t652 = (0x14 * extract<7:0>(v8842))
  t653 = (0x15 * extract<7:0>(v8842))
  t654 = (0x16 * extract<7:0>(v8842))
  t655 = (0x17 * extract<7:0>(v8842))
  t656 = (0x18 * extract<7:0>(v8842))
  t657 = (0x19 * extract<7:0>(v8842))
  t658 = (0x1a * extract<7:0>(v8842))
  t659 = (0x1b * extract<7:0>(v8842))
  t660 = (0x1c * extract<7:0>(v8842))
  t661 = (0x1d * extract<7:0>(v8842))
  t662 = (0x1e * extract<7:0>(v8842))
  t663 = (0x1f * extract<7:0>(v8842))
  t664 = (0x20 * extract<7:0>(v8842))
  t665 = (0x21 * extract<7:0>(v8842))
  t666 = (0x22 * extract<7:0>(v8842))
  t667 = (0x23 * extract<7:0>(v8842))
  t668 = (0x24 * extract<7:0>(v8842))
  t669 = (0x25 * extract<7:0>(v8842))
  t670 = (0x26 * extract<7:0>(v8842))
  t671 = (0x27 * extract<7:0>(v8842))
  t672 = (0x28 * extract<7:0>(v8842))
  t673 = (0x29 * extract<7:0>(v8842))
  t674 = (0x2a * extract<7:0>(v8842))
  t675 = (0x2b * extract<7:0>(v8842))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14167aa69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141daa753: mov rbp, rsp
    rbp = v2770;

    // 0x141daa75d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141daa768: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141daa770: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141daa797: mov rsi, rdx
    rsi = v2835;

    // 0x141daa7a1: mov rdx, r11
    rdx = v2839;

    // 0x141daa7bf: imul rcx, rsi
    rcx = v2883;

    // 0x141daa7c3: mov r9, rsi
    r9 = v2837;

    // 0x141daa7d9: mov rbx, rsi
    rbx = v2914;

    // 0x141daa7dc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141daa805: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141daa814: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141daa827: add rax, rsi
    rax = v2987;

    // 0x141daa82a: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141daa832: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141daa841: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141daa84d: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141daa855: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x141daa86c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141daa896: mov rdx, r11
    rdx = v3099;

    // 0x141daa8a9: imul rsi, r9
    rsi = v3119;

    // 0x141daa8db: add rax, rdi
    rax = v3185;

    // 0x141daa8f9: mov rax, r11
    rax = v3099;

    // 0x141daa910: mov rsi, r9
    rsi = v2895;

    // 0x141daa917: imul rcx, r9
    rcx = v3250;

    // 0x141daa941: mov rdi, rbx
    rdi = v2916;

    // 0x141daa94c: add r15, rdx
    r15 = v3318;

    // 0x141daa998: add r8, rax
    r8 = t2;

    // 0x141daa9ba: add rbx, rax
    rbx = v3455;

    // 0x141daa9e1: imul r11, rsi
    r11 = v3512;

    // 0x141daaa20: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x141daaa39: mov rax, r8
    rax = v3597;

    // 0x141daaa3c: xor rax, r10
    rax = v3599;

    // 0x141daaa43: mov rcx, rax
    rcx = v3610;

    // 0x141daaa4a: mov rdx, rax
    rdx = v3610;

    // 0x141daaa72: mov rdi, r8
    rdi = v3597;

    // 0x141daaa75: xor rdi, rax
    rdi = v3660;

    // 0x141daaa7c: mov rcx, rdi
    rcx = v3671;

    // 0x141daaa83: mov r10, rdi
    r10 = v3671;

    // 0x141daaaae: mov rsi, r8
    rsi = v3597;

    // 0x141daaab1: xor rsi, rdi
    rsi = v3727;

    // 0x141daaab8: mov rcx, rsi
    rcx = v3738;

    // 0x141daaabf: mov r10, rsi
    r10 = v3738;

    // 0x141daaae2: or rcx, rax
    rcx = v3720;

    // 0x141daaaf3: xor r8, rax
    r8 = v3810;

    // 0x141daaafa: mov rcx, r8
    rcx = v3819;

    // 0x141daab01: mov rsi, r8
    rsi = v3819;

    // 0x141daab37: imul rcx, r12
    rcx = v3641;

    // 0x141daab45: mov r15, qword ptr [rbp - 0x40]
    r15 = v3020;

    // 0x141daab55: mov r10, qword ptr [rbp - 0x18]
    r10 = v3555;

    // 0x141daab6d: sub rax, r9
    rax = v3968;

    // 0x141daab80: add r11, r9
    r11 = v3994;

    // 0x141daab83: mov r12, qword ptr [rbp - 0x10]
    r12 = v2916;

    // 0x141daab8b: add r11, rcx
    r11 = v4002;

    // 0x141daabb0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3390;

    // 0x141daabb7: sub rax, rcx
    rax = v4055;

    // 0x141daabbe: add rcx, qword ptr [rbp - 0x98]
    rcx = v3455;

    // 0x141daabc5: add rcx, rax
    rcx = v4069;

    // 0x141daabe3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3099;

    // 0x141daabf7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2895;

    // 0x141daabfb: imul rcx, rbx
    rcx = v4119;

    // 0x141daac29: add rax, rsi
    rax = v4176;

    // 0x141daac2c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3035;

    // 0x141daac30: mov edx, dword ptr [rbp - 0x30]
    rdx = t1;

    // 0x141daac33: sub ecx, edx
    rcx = t3;

    // 0x141daac39: add ecx, edx
    rcx = t1;

    // 0x141daac55: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x141daac59: mov rax, r8
    rax = v4239;

    // 0x141daac72: mov rsi, r12
    rsi = v4010;

    // 0x141daac78: imul rcx, rax
    rcx = v4253;

    // 0x141daac7c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141daaca3: imul rcx, rax
    rcx = v4315;

    // 0x141daacaa: mov r8, rdx
    r8 = v4278;

    // 0x141daacda: mov r12, rbx
    r12 = v4127;

    // 0x141daacdd: imul r9, rbx
    r9 = v4373;

    // 0x141daad01: mov rbx, r10
    rbx = v3953;

    // 0x141daad18: sub rax, rcx
    rax = v4437;

    // 0x141daad2b: add r9, rcx
    r9 = v4463;

    // 0x141daad32: mov r10, rsi
    r10 = v4270;

    // 0x141daad35: add r9, rdx
    r9 = v4471;

    // 0x141daad52: mov r13, r14
    r13 = v2807;

    // 0x141daad65: imul rcx, r12
    rcx = v4523;

    // 0x141daad9d: sub rax, rdx
    rax = v4583;

    // 0x141daadb0: add rcx, rdx
    rcx = v4609;

    // 0x141daadc4: add rax, rsi
    rax = v4627;

    // 0x141daadd1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3035;

    // 0x141daadd5: mov r8, r14
    r8 = v4649;

    // 0x141daadd8: xor r8, rsi
    r8 = v4647;

    // 0x141daaddf: mov rcx, r8
    rcx = v4660;

    // 0x141daade6: mov rdx, r8
    rdx = v4660;

    // 0x141daadfa: mov rbx, r14
    rbx = v4649;

    // 0x141daadfd: mov r15, r14
    r15 = v4649;

    // 0x141daae00: xor rbx, r10
    rbx = v4689;

    // 0x141daae07: mov rcx, rbx
    rcx = v4702;

    // 0x141daae0e: mov r14, rbx
    r14 = v4702;

    // 0x141daae40: mov r10, r15
    r10 = v4693;

    // 0x141daae43: xor r10, rsi
    r10 = v4769;

    // 0x141daae4a: mov rcx, r10
    rcx = v4780;

    // 0x141daae51: mov rbx, r10
    rbx = v4780;

    // 0x141daae85: mov r10, r15
    r10 = v4693;

    // 0x141daae88: mov r14, r15
    r14 = v4693;

    // 0x141daae8b: xor r10, r8
    r10 = v4852;

    // 0x141daae92: mov rcx, r10
    rcx = v4865;

    // 0x141daae99: mov rbx, r10
    rbx = v4865;

    // 0x141daaec4: mov r11, qword ptr [rcx + r11]
    r11 = t4;

    // 0x141daaed2: mov rsi, rcx
    rsi = v4930;

    // 0x141daaed5: mov rbx, rcx
    rbx = v4930;

    // 0x141daaef1: mov r10, qword ptr [rbp - 8]
    r10 = v3353;

    // 0x141daaef5: add r10, rsi
    r10 = v4965;

    // 0x141daaef8: mov r8, rsi
    r8 = v4952;

    // 0x141daaf18: mov r15, r13
    r15 = v4511;

    // 0x141daaf1e: imul rsi, rcx
    rsi = v4998;

    // 0x141daaf22: mov r13, rcx
    r13 = v5017;

    // 0x141daaf30: lea rcx, [r8 + rsi]
    rcx = v5019;

    // 0x141daaf3b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3411;

    // 0x141daaf4f: add rsi, qword ptr [rcx + rdi]
    rsi = t5;

    // 0x141daaf64: mov rdi, r14
    rdi = v4856;

    // 0x141daaf67: xor rdi, rsi
    rdi = v5091;

    // 0x141daaf6e: mov rcx, rdi
    rcx = v5102;

    // 0x141daaf75: mov r8, rdi
    r8 = v5102;

    // 0x141daaf97: mov r10, r8
    r10 = v5155;

    // 0x141daafab: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2995;

    // 0x141daafb2: mov rsi, r14
    rsi = v5177;

    // 0x141daafb5: xor rsi, rdx
    rsi = t6;

    // 0x141daafb8: imul rsi, rdx
    rsi = t7;

    // 0x141daafbc: mov rcx, rsi
    rcx = v5188;

    // 0x141daafbf: shr rcx, 0x3c
    rcx = t8;

    // 0x141daafc3: mov rax, rsi
    rax = v5188;

    // 0x141daafc6: shr rax, 0x20
    rax = t9;

    // 0x141daafca: shr rax, cl
    rax = t10;

    // 0x141daafd7: mov r8, r14
    r8 = v5177;

    // 0x141daafda: xor r8, rdi
    r8 = t11;

    // 0x141daafdd: imul r8, rdi
    r8 = t12;

    // 0x141daafe1: mov rcx, r8
    rcx = v5228;

    // 0x141daafe4: shr rcx, 0x3c
    rcx = t13;

    // 0x141daafe8: mov r9, r8
    r9 = v5228;

    // 0x141daafeb: shr r9, 0x20
    r9 = t14;

    // 0x141daafef: shr r9, cl
    r9 = t15;

    // 0x141daaff2: xor rax, rsi
    rax = t16;

    // 0x141daaff5: imul rax, rdx
    rax = t17;

    // 0x141daaff9: xor r9, r8
    r9 = t18;

    // 0x141daaffc: imul r9, rdi
    r9 = t19;

    // 0x141dab000: xor r9, rax
    r9 = t20;

    // 0x141dab00d: xor rdx, r9
    rdx = t21;

    // 0x141dab01a: mov rdi, r14
    rdi = v5177;

    // 0x141dab01d: xor rdi, rsi
    rdi = t22;

    // 0x141dab020: imul rdi, rsi
    rdi = t23;

    // 0x141dab024: mov rcx, rdi
    rcx = v5306;

    // 0x141dab027: shr rcx, 0x3c
    rcx = t24;

    // 0x141dab02b: mov r8, rdi
    r8 = v5306;

    // 0x141dab02e: shr r8, 0x20
    r8 = t25;

    // 0x141dab032: shr r8, cl
    r8 = t26;

    // 0x141dab035: xor r8, rdi
    r8 = t27;

    // 0x141dab038: imul r8, rsi
    r8 = t28;

    // 0x141dab03c: xor r8, rax
    r8 = t29;

    // 0x141dab049: xor rsi, r8
    rsi = t30;

    // 0x141dab056: mov r8, r14
    r8 = v5177;

    // 0x141dab059: xor r8, rdi
    r8 = t31;

    // 0x141dab05c: imul r8, rdi
    r8 = t32;

    // 0x141dab060: mov rcx, r8
    rcx = v5373;

    // 0x141dab063: shr rcx, 0x3c
    rcx = t33;

    // 0x141dab067: mov r9, r8
    r9 = v5373;

    // 0x141dab06a: shr r9, 0x20
    r9 = t34;

    // 0x141dab06e: shr r9, cl
    r9 = t35;

    // 0x141dab071: or rsi, rdx
    rsi = t36;

    // 0x141dab074: xor r9, r8
    r9 = t37;

    // 0x141dab077: imul r9, rdi
    r9 = t38;

    // 0x141dab07b: xor r9, rax
    r9 = t39;

    // 0x141dab088: xor rcx, r9
    rcx = t40;

    // 0x141dab0a6: sub rdx, rdi
    rdx = v5450;

    // 0x141dab0a9: imul rdx, r13
    rdx = v5452;

    // 0x141dab0ad: or rcx, rsi
    rcx = t41;

    // 0x141dab0b5: sete cl
    rcx = t42;

    // 0x141dab0b8: and ecx, r12d
    rcx = t43;

    // 0x141dab0bb: mov r10, rcx
    r10 = v5476;

    // 0x141dab0cc: mov r8, r14
    r8 = v5177;

    // 0x141dab0cf: xor r8, rsi
    r8 = t44;

    // 0x141dab0d2: imul r8, rsi
    r8 = t45;

    // 0x141dab0d6: mov rcx, r8
    rcx = v5507;

    // 0x141dab0d9: shr rcx, 0x3c
    rcx = t46;

    // 0x141dab0dd: mov r9, r8
    r9 = v5507;

    // 0x141dab0e0: shr r9, 0x20
    r9 = t47;

    // 0x141dab0e4: shr r9, cl
    r9 = t48;

    // 0x141dab0e7: xor r9, r8
    r9 = t49;

    // 0x141dab0ea: imul r9, rsi
    r9 = t50;

    // 0x141dab0ee: xor r9, rax
    r9 = t51;

    // 0x141dab0f8: add rdx, rdi
    rdx = v5460;

    // 0x141dab0fb: mov rcx, r9
    rcx = v5547;

    // 0x141dab0fe: sub rcx, rdx
    rcx = t52;

    // 0x141dab10b: add rax, rcx
    rax = t53;

    // 0x141dab118: mov r8, r11
    r8 = v4924;

    // 0x141dab11b: xor r8, rsi
    r8 = t54;

    // 0x141dab11e: imul r8, rsi
    r8 = t55;

    // 0x141dab122: mov rcx, r8
    rcx = v5604;

    // 0x141dab125: shr rcx, 0x3c
    rcx = t56;

    // 0x141dab129: mov rdi, r8
    rdi = v5604;

    // 0x141dab12c: shr rdi, 0x20
    rdi = t57;

    // 0x141dab130: shr rdi, cl
    rdi = t58;

    // 0x141dab133: imul rax, r10
    rax = t59;

    // 0x141dab137: add rax, rdx
    rax = t60;

    // 0x141dab13a: xor rdi, r8
    rdi = t61;

    // 0x141dab13d: imul rdi, rsi
    rdi = t62;

    // 0x141dab141: mov rdx, r11
    rdx = v4924;

    // 0x141dab14e: xor rdx, r8
    rdx = t63;

    // 0x141dab151: imul rdx, r8
    rdx = t64;

    // 0x141dab155: mov rcx, rdx
    rcx = v5667;

    // 0x141dab158: shr rcx, 0x3c
    rcx = t65;

    // 0x141dab15c: mov rsi, rdx
    rsi = v5667;

    // 0x141dab15f: shr rsi, 0x20
    rsi = t66;

    // 0x141dab163: shr rsi, cl
    rsi = t67;

    // 0x141dab166: xor rsi, rdx
    rsi = t68;

    // 0x141dab169: imul rsi, r8
    rsi = t69;

    // 0x141dab16d: xor rdi, rsi
    rdi = t70;

    // 0x141dab170: mov rdx, r11
    rdx = v4924;

    // 0x141dab17d: xor rdx, r8
    rdx = t71;

    // 0x141dab180: imul rdx, r8
    rdx = t72;

    // 0x141dab184: mov rcx, rdx
    rcx = v5725;

    // 0x141dab187: shr rcx, 0x3c
    rcx = t73;

    // 0x141dab18b: mov r9, rdx
    r9 = v5725;

    // 0x141dab18e: shr r9, 0x20
    r9 = t74;

    // 0x141dab192: shr r9, cl
    r9 = t75;

    // 0x141dab19f: xor rcx, rdi
    rcx = t76;

    // 0x141dab1a2: xor r9, rdx
    r9 = t77;

    // 0x141dab1a5: imul r9, r8
    r9 = t78;

    // 0x141dab1a9: xor r9, rsi
    r9 = t79;

    // 0x141dab1b6: xor rdi, r9
    rdi = t80;

    // 0x141dab1bc: mov r12, r15
    r12 = v5015;

    // 0x141dab1c3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3555;

    // 0x141dab1d4: sub rdx, rax
    rdx = t81;

    // 0x141dab1e3: or rdi, rcx
    rdi = t82;

    // 0x141dab1e6: sete bl
    rbx = t83;

    // 0x141dab1ec: mov rdi, r11
    rdi = v4924;

    // 0x141dab1fd: xor rdi, r8
    rdi = t84;

    // 0x141dab200: imul rdi, r8
    rdi = t85;

    // 0x141dab204: mov rcx, rdi
    rcx = v5879;

    // 0x141dab207: shr rcx, 0x3c
    rcx = t86;

    // 0x141dab20b: mov r9, rdi
    r9 = v5879;

    // 0x141dab20e: shr r9, 0x20
    r9 = t87;

    // 0x141dab212: shr r9, cl
    r9 = t88;

    // 0x141dab215: xor r9, rdi
    r9 = t89;

    // 0x141dab218: imul r9, r8
    r9 = t90;

    // 0x141dab21c: xor r9, rsi
    r9 = t91;

    // 0x141dab231: sete dil
    rdi = t92;

    // 0x141dab23a: mov r15, rdi
    r15 = v5942;

    // 0x141dab241: mov rdi, r11
    rdi = v4924;

    // 0x141dab24e: xor rdi, r8
    rdi = t93;

    // 0x141dab251: imul rdi, r8
    rdi = t94;

    // 0x141dab255: mov rcx, rdi
    rcx = v5973;

    // 0x141dab258: shr rcx, 0x3c
    rcx = t95;

    // 0x141dab25c: mov r9, rdi
    r9 = v5973;

    // 0x141dab25f: shr r9, 0x20
    r9 = t96;

    // 0x141dab263: shr r9, cl
    r9 = t97;

    // 0x141dab266: xor r9, rdi
    r9 = t98;

    // 0x141dab269: imul r9, r8
    r9 = t99;

    // 0x141dab26d: xor r9, rsi
    r9 = t100;

    // 0x141dab277: mov rcx, r9
    rcx = v6013;

    // 0x141dab27a: sub rcx, rax
    rcx = t101;

    // 0x141dab27d: sub rcx, rdx
    rcx = v6033;

    // 0x141dab28a: add rsi, rcx
    rsi = t102;

    // 0x141dab297: mov r9, r14
    r9 = v5177;

    // 0x141dab29a: xor r9, r8
    r9 = t103;

    // 0x141dab29d: imul r9, r8
    r9 = t104;

    // 0x141dab2a1: mov rcx, r9
    rcx = v6070;

    // 0x141dab2a4: shr rcx, 0x3c
    rcx = t105;

    // 0x141dab2a8: mov rdi, r9
    rdi = v6070;

    // 0x141dab2ab: shr rdi, 0x20
    rdi = t106;

    // 0x141dab2af: shr rdi, cl
    rdi = t107;

    // 0x141dab2bc: mov r11, r14
    r11 = v5177;

    // 0x141dab2bf: xor r11, r10
    r11 = t108;

    // 0x141dab2c2: imul r11, r10
    r11 = t109;

    // 0x141dab2c6: mov rcx, r11
    rcx = v6110;

    // 0x141dab2c9: shr rcx, 0x3c
    rcx = t110;

    // 0x141dab2cd: mov rbx, r11
    rbx = v6110;

    // 0x141dab2d0: shr rbx, 0x20
    rbx = t111;

    // 0x141dab2d4: shr rbx, cl
    rbx = t112;

    // 0x141dab2d7: xor rdi, r9
    rdi = t113;

    // 0x141dab2da: imul rdi, r8
    rdi = t114;

    // 0x141dab2de: xor rbx, r11
    rbx = t115;

    // 0x141dab2e1: imul rbx, r10
    rbx = t116;

    // 0x141dab2e5: xor rbx, rdi
    rbx = t117;

    // 0x141dab2f2: xor r8, rbx
    r8 = t118;

    // 0x141dab2ff: mov r10, r14
    r10 = v5177;

    // 0x141dab302: xor r10, r9
    r10 = t119;

    // 0x141dab305: imul r10, r9
    r10 = t120;

    // 0x141dab309: mov rcx, r10
    rcx = v6188;

    // 0x141dab30c: shr rcx, 0x3c
    rcx = t121;

    // 0x141dab310: mov r11, r10
    r11 = v6188;

    // 0x141dab313: shr r11, 0x20
    r11 = t122;

    // 0x141dab317: shr r11, cl
    r11 = t123;

    // 0x141dab31a: xor r11, r10
    r11 = t124;

    // 0x141dab31d: imul r11, r9
    r11 = t125;

    // 0x141dab321: xor r11, rdi
    r11 = t126;

    // 0x141dab32e: xor r9, r11
    r9 = t127;

    // 0x141dab33b: mov r11, r14
    r11 = v5177;

    // 0x141dab33e: xor r11, r10
    r11 = t128;

    // 0x141dab341: imul r11, r10
    r11 = t129;

    // 0x141dab345: mov rcx, r11
    rcx = v6255;

    // 0x141dab348: shr rcx, 0x3c
    rcx = t130;

    // 0x141dab34c: mov rbx, r11
    rbx = v6255;

    // 0x141dab34f: shr rbx, 0x20
    rbx = t131;

    // 0x141dab353: shr rbx, cl
    rbx = t132;

    // 0x141dab356: or r9, r8
    r9 = t133;

    // 0x141dab359: xor rbx, r11
    rbx = t134;

    // 0x141dab35c: imul rbx, r10
    rbx = t135;

    // 0x141dab360: xor rbx, rdi
    rbx = t136;

    // 0x141dab36d: xor rcx, rbx
    rcx = t137;

    // 0x141dab377: mov r11, qword ptr [rbp - 0x10]
    r11 = v2916;

    // 0x141dab382: add r8, rax
    r8 = v5637;

    // 0x141dab38f: sub r10, r8
    r10 = t138;

    // 0x141dab3a1: or rcx, r9
    rcx = t139;

    // 0x141dab3a9: sete cl
    rcx = t140;

    // 0x141dab3af: mov r12, rcx
    r12 = v6381;

    // 0x141dab3bc: mov r11, r14
    r11 = v5177;

    // 0x141dab3bf: xor r11, r9
    r11 = t141;

    // 0x141dab3c2: imul r11, r9
    r11 = t142;

    // 0x141dab3c6: mov rcx, r11
    rcx = v6401;

    // 0x141dab3c9: shr rcx, 0x3c
    rcx = t143;

    // 0x141dab3cd: mov rbx, r11
    rbx = v6401;

    // 0x141dab3d0: shr rbx, 0x20
    rbx = t144;

    // 0x141dab3d4: shr rbx, cl
    rbx = t145;

    // 0x141dab3d7: xor rbx, r11
    rbx = t146;

    // 0x141dab3da: imul rbx, r9
    rbx = t147;

    // 0x141dab3de: xor rbx, rdi
    rbx = t148;

    // 0x141dab3e1: sub rbx, rax
    rbx = t149;

    // 0x141dab3e4: sub rbx, rdx
    rbx = v6448;

    // 0x141dab3e7: sub rbx, rsi
    rbx = v6456;

    // 0x141dab3ea: sub rbx, r10
    rbx = v6464;

    // 0x141dab3f7: add rax, rbx
    rax = t150;

    // 0x141dab3fa: add r8, qword ptr [rbp - 0xb0]
    r8 = t151;

    // 0x141dab401: add r8, r10
    r8 = v6490;

    // 0x141dab40e: add rcx, r8
    rcx = t152;

    // 0x141dab419: add rcx, rax
    rcx = v6508;

    // 0x141dab420: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2918;

    // 0x141dab424: mov r8, qword ptr [rbp - 0x68]
    r8 = v3077;

    // 0x141dab428: sub rdi, r8
    rdi = v6550;

    // 0x141dab42b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4930;

    // 0x141dab42f: mov rax, r11
    rax = v6562;

    // 0x141dab43a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3050;

    // 0x141dab43e: sub rcx, rdx
    rcx = v6572;

    // 0x141dab441: mov r13, qword ptr [rbp - 0x30]
    r13 = v5017;

    // 0x141dab445: imul rcx, r13
    rcx = v6574;

    // 0x141dab449: add rax, rcx
    rax = v6584;

    // 0x141dab44c: mov r9, rcx
    r9 = v6584;

    // 0x141dab44f: sub rdi, rax
    rdi = t153;

    // 0x141dab452: neg rax
    rax = t154;

    // 0x141dab455: mov r10, qword ptr [rbp - 0x80]
    r10 = v5015;

    // 0x141dab462: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4924;

    // 0x141dab466: shr rsi, cl
    rsi = t155;

    // 0x141dab469: mov rcx, rax
    rcx = v6606;

    // 0x141dab46c: sub rcx, r8
    rcx = v6642;

    // 0x141dab46f: add rcx, rsi
    rcx = t156;

    // 0x141dab472: mov rsi, rdi
    rsi = v6598;

    // 0x141dab475: mov r8, qword ptr [rbp - 8]
    r8 = v5476;

    // 0x141dab479: imul rsi, r8
    rsi = t157;

    // 0x141dab47d: sub rcx, rsi
    rcx = t158;

    // 0x141dab485: sub rax, rsi
    rax = t159;

    // 0x141dab488: add rsi, rcx
    rsi = v6664;

    // 0x141dab48b: sub rax, rcx
    rax = v6680;

    // 0x141dab48e: add r9, rdx
    r9 = v6596;

    // 0x141dab491: mov rcx, rdi
    rcx = v6598;

    // 0x141dab494: sub rcx, rsi
    rcx = t160;

    // 0x141dab497: add r9, rsi
    r9 = t161;

    // 0x141dab49f: sub rax, rcx
    rax = v6696;

    // 0x141dab4a2: add r9, rcx
    r9 = v6722;

    // 0x141dab4a5: or r12, r15
    r12 = v6353;

    // 0x141dab4b0: add r9, rax
    r9 = v6742;

    // 0x141dab4c8: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x141dab4d3: mov r15, qword ptr [rbp - 0x38]
    r15 = v2966;

    // 0x141dab4d7: sub r15, rdx
    r15 = t162;

    // 0x141dab4e4: add r15, rax
    r15 = t163;

    // 0x141dab4fb: sub rax, r11
    rax = v6865;

    // 0x141dab50b: imul rbx, r13
    rbx = v6883;

    // 0x141dab50f: lea r10, [r11 + rbx]
    r10 = v6891;

    // 0x141dab513: sub r15, r10
    r15 = t164;

    // 0x141dab51a: imul r15, r8
    r15 = t165;

    // 0x141dab51e: mov eax, r14d
    rax = t166;

    // 0x141dab521: and eax, 0x4550c04
    rax = t167;

    // 0x141dab526: add eax, eax
    rax = t168;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    r8 = t169;

    // 0x141dab537: and r8d, r12d
    r8 = t170;

    // 0x141dab53a: neg eax
    rax = t171;

    // 0x141dab53c: add eax, r14d
    rax = t172;

    // 0x141dab53f: add eax, 0x14550c04
    rax = t173;

    // 0x141dab544: and eax, r12d
    rax = t174;

    // 0x141dab547: mov rdx, r14
    rdx = v5177;

    // 0x141dab54a: shr rdx, 0x1d
    rdx = t175;

    // 0x141dab54e: mov rcx, r14
    rcx = v5177;

    // 0x141dab551: mov r9, r14
    r9 = v5177;

    // 0x141dab554: shr rcx, 0x1c
    rcx = t176;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    rcx = t177;

    // 0x141dab563: setb sil
    rsi = t178;

    // 0x141dab56d: seta r13b
    r13 = t179;

    // 0x141dab571: add edx, esi
    rdx = t180;

    // 0x141dab578: lea r8d, [rdx + rdi]
    r8 = t181;

    // 0x141dab57c: mov edi, r8d
    rdi = t181;

    // 0x141dab57f: sub r8d, ecx
    r8 = t182;

    // 0x141dab582: sub r8d, r13d
    r8 = t183;

    // 0x141dab585: mov r14d, r8d
    r14 = t183;

    // 0x141dab588: shl r8, 0x1d
    r8 = t184;

    // 0x141dab58c: or rax, r8
    rax = t185;

    // 0x141dab58f: and edi, r12d
    rdi = t186;

    // 0x141dab592: and r14d, r12d
    r14 = t187;

    // 0x141dab595: mov r8, r9
    r8 = v7001;

    // 0x141dab598: shr r8, 0x3a
    r8 = t188;

    // 0x141dab59c: shr r9, 0x39
    r9 = t189;

    // 0x141dab5a0: and r9b, 0x13
    r9 = t190;

    // 0x141dab5aa: sete dl
    rdx = t191;

    // 0x141dab5ad: and sil, dl
    rsi = t192;

    // 0x141dab5b7: setb dl
    rdx = t193;

    // 0x141dab5ba: or dl, sil
    rdx = t194;

    // 0x141dab5c0: seta sil
    rsi = t195;

    // 0x141dab5c4: add ecx, r13d
    rcx = t196;

    // 0x141dab5c7: neg ecx
    rcx = t197;

    // 0x141dab5cf: sete cl
    rcx = t198;

    // 0x141dab5d2: and r13b, cl
    r13 = t199;

    // 0x141dab5d5: or r13b, sil
    r13 = t200;

    // 0x141dab5d8: add r13b, r9b
    r13 = t201;

    // 0x141dab5db: add dl, r8b
    rdx = t202;

    // 0x141dab5de: sub dl, r13b
    rdx = t203;

    // 0x141dab5e1: add dl, 9
    rdx = t204;

    // 0x141dab5e4: movzx ecx, dl
    rcx = t205;

    // 0x141dab5e7: shl rcx, 0x3a
    rcx = t206;

    // 0x141dab5f5: and rax, rdx
    rax = t207;

    // 0x141dab5f8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6813;

    // 0x141dab5fc: sub rax, rdi
    rax = t208;

    // 0x141dab5ff: sub rax, r11
    rax = v7281;

    // 0x141dab602: add rax, rcx
    rax = t209;

    // 0x141dab605: sub rax, rbx
    rax = t210;

    // 0x141dab608: sub rax, r15
    rax = t211;

    // 0x141dab615: add rax, rcx
    rax = t212;

    // 0x141dab618: add r11, qword ptr [rbp - 0x70]
    r11 = v6793;

    // 0x141dab626: mov r13, qword ptr [rbp - 0x80]
    r13 = v5015;

    // 0x141dab638: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6897;

    // 0x141dab63c: sub rdx, r15
    rdx = t213;

    // 0x141dab63f: sub rdx, rax
    rdx = v7372;

    // 0x141dab647: sub rcx, r15
    rcx = t214;

    // 0x141dab64a: sub rcx, rax
    rcx = v7392;

    // 0x141dab64d: sub rcx, rdx
    rcx = v7400;

    // 0x141dab650: mov rsi, rdx
    rsi = v7388;

    // 0x141dab65d: add rdx, rcx
    rdx = t215;

    // 0x141dab663: add r10, r15
    r10 = t216;

    // 0x141dab666: add r10, rax
    r10 = v7436;

    // 0x141dab669: add r10, rsi
    r10 = v7444;

    // 0x141dab676: add r11, r10
    r11 = t217;

    // 0x141dab67e: add r11, rdx
    r11 = v7462;

    // 0x141dab681: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4924;

    // 0x141dab685: mov rsi, rdx
    rsi = v7482;

    // 0x141dab688: shr rsi, 0x1d
    rsi = t218;

    // 0x141dab691: mov r9d, esi
    r9 = t219;

    // 0x141dab694: or r9d, ecx
    r9 = t220;

    // 0x141dab697: add ecx, esi
    rcx = t221;

    // 0x141dab699: sub ecx, r9d
    rcx = t222;

    // 0x141dab69c: mov r10d, ecx
    r10 = t222;

    // 0x141dab69f: shl rcx, 0x1d
    rcx = t223;

    // 0x141dab6a3: mov eax, edx
    rax = t224;

    // 0x141dab6a5: and eax, 0x1fffffff
    rax = t225;

    // 0x141dab6aa: or rax, rcx
    rax = t226;

    // 0x141dab6ad: mov rcx, rdx
    rcx = v7482;

    // 0x141dab6b0: mov ebx, ecx
    rbx = t227;

    // 0x141dab6b2: lea r14d, [rdx - 1]
    r14 = t228;

    // 0x141dab6c3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3022;

    // 0x141dab6ca: sub rcx, rdi
    rcx = t229;

    // 0x141dab6d7: add rcx, rdx
    rcx = t230;

    // 0x141dab6da: mov rdx, qword ptr [rbp - 8]
    rdx = v5476;

    // 0x141dab6de: or rdx, qword ptr [rbp - 0x30]
    rdx = t231;

    // 0x141dab6e6: or rdx, qword ptr [rbp - 0x20]
    rdx = v7590;

    // 0x141dab6ea: imul rdx, rcx
    rdx = t232;

    // 0x141dab6ee: and ebx, r12d
    rbx = t233;

    // 0x141dab6f1: mov r15d, esi
    r15 = t234;

    // 0x141dab6f4: and r15d, r12d
    r15 = t235;

    // 0x141dab6f7: and r10d, r12d
    r10 = t236;

    // 0x141dab6fa: and r14d, r12d
    r14 = t237;

    // 0x141dab709: seta r12b
    r12 = t238;

    // 0x141dab70d: add esi, r12d
    rsi = t239;

    // 0x141dab710: add esi, 0x7ffff
    rsi = t240;

    // 0x141dab716: and esi, r8d
    rsi = t241;

    // 0x141dab719: add r9d, r12d
    r9 = t242;

    // 0x141dab723: sete bl
    rbx = t243;

    // 0x141dab726: and r12b, bl
    r12 = t244;

    // 0x141dab72c: seta bl
    rbx = t245;

    // 0x141dab72f: or bl, r12b
    rbx = t246;

    // 0x141dab735: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x141dab73c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6531;

    // 0x141dab743: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6772;

    // 0x141dab74f: sbb bl, 0
    rbx = t247;

    // 0x141dab75c: and rax, rsi
    rax = t248;

    // 0x141dab75f: add rdi, rdx
    rdi = t249;

    // 0x141dab762: sub rax, rdi
    rax = t250;

    // 0x141dab76f: add rax, rsi
    rax = t251;

    // 0x141dab772: neg bl
    rbx = t252;

    // 0x141dab774: movzx esi, bl
    rsi = t253;

    // 0x141dab777: shl rsi, 0x3a
    rsi = t254;

    // 0x141dab77b: add rax, rsi
    rax = t255;

    // 0x141dab77e: sub rcx, rdx
    rcx = t256;

    // 0x141dab78e: mov r15, qword ptr [rbp - 0x28]
    r15 = v5824;

    // 0x141dab796: sub rcx, rax
    rcx = v7858;

    // 0x141dab799: mov r13, qword ptr [rbp - 0x18]
    r13 = v5942;

    // 0x141dab7a1: sub rdx, rdi
    rdx = t257;

    // 0x141dab7a4: sub rdx, rax
    rdx = v7895;

    // 0x141dab7a7: sub rdx, rcx
    rdx = v7903;

    // 0x141dab7b4: add rsi, rdx
    rsi = t258;

    // 0x141dab7b7: add rax, rdi
    rax = v7805;

    // 0x141dab7ba: add rax, rcx
    rax = v7929;

    // 0x141dab7c7: add rcx, rax
    rcx = t259;

    // 0x141dab7cf: add rcx, rsi
    rcx = v7947;

    // 0x141dab7d9: mov r11, qword ptr [rbp - 0x90]
    r11 = v3411;

    // 0x141dab7e0: add r11, qword ptr [rbp - 0x58]
    r11 = v7978;

    // 0x141dab7ee: mov r14, qword ptr [rbp - 0x20]
    r14 = v4930;

    // 0x141dab800: add r12, rcx
    r12 = v7996;

    // 0x141dab803: imul r12, qword ptr [rbp - 0x30]
    r12 = v7998;

    // 0x141dab818: mov rax, qword ptr [rbp - 8]
    rax = v5476;

    // 0x141dab81c: imul rdx, rax
    rdx = t260;

    // 0x141dab820: sub rcx, rdx
    rcx = t261;

    // 0x141dab82d: add rsi, rcx
    rsi = t262;

    // 0x141dab834: sub rcx, rsi
    rcx = v8034;

    // 0x141dab841: add rdi, rcx
    rdi = t263;

    // 0x141dab848: sub rcx, rdi
    rcx = v8056;

    // 0x141dab855: add r10, rcx
    r10 = t264;

    // 0x141dab858: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6353;

    // 0x141dab863: or r9, r15
    r9 = v7875;

    // 0x141dab866: or r9, qword ptr [rbp - 0x48]
    r9 = v6388;

    // 0x141dab86a: or r9, qword ptr [rbp - 0x38]
    r9 = v7590;

    // 0x141dab86e: or r9, r14
    r9 = v8116;

    // 0x141dab871: or r9, r13
    r9 = v8123;

    // 0x141dab874: mov r14, r13
    r14 = v7889;

    // 0x141dab877: imul r9, r11
    r9 = t265;

    // 0x141dab87b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3455;

    // 0x141dab882: add r9, rbx
    r9 = t266;

    // 0x141dab88c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3430;

    // 0x141dab893: sub r9, qword ptr [rbp - 0xe8]
    r9 = t267;

    // 0x141dab89a: mov r8, r9
    r8 = v8166;

    // 0x141dab89d: imul r8, rax
    r8 = t268;

    // 0x141dab8a1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5072;

    // 0x141dab8a8: sub r13, r8
    r13 = t269;

    // 0x141dab8af: sub r9, r8
    r9 = t270;

    // 0x141dab8b2: sub r9, r13
    r9 = v8194;

    // 0x141dab8b9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3390;

    // 0x141dab8c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v5019;

    // 0x141dab8ca: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4952;

    // 0x141dab8d1: sub r11, r15
    r11 = v8218;

    // 0x141dab8d4: sub r11, r8
    r11 = t271;

    // 0x141dab8d7: sub r11, r13
    r11 = v8236;

    // 0x141dab8da: sub r11, r9
    r11 = v8244;

    // 0x141dab8e2: add r15, rbx
    r15 = v8143;

    // 0x141dab8e8: add r15, r8
    r15 = t272;

    // 0x141dab8eb: add r15, r13
    r15 = v8280;

    // 0x141dab8ee: add r15, r9
    r15 = v8288;

    // 0x141dab8f1: add r15, r11
    r15 = v8296;

    // 0x141dab8f4: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141dab902: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x141dab909: mov rax, qword ptr [rbp - 0xd8]
    rax = v5155;

    // 0x141dab921: imul r9, qword ptr [rbp - 8]
    r9 = t273;

    // 0x141dab926: add rax, r9
    rax = t274;

    // 0x141dab929: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6013;

    // 0x141dab930: sub r15, rax
    r15 = t275;

    // 0x141dab93d: add r11, r15
    r11 = t276;

    // 0x141dab944: add r9, r8
    r9 = t277;

    // 0x141dab951: add r8, r9
    r8 = t278;

    // 0x141dab954: add r8, r11
    r8 = v8387;

    // 0x141dab96b: add r8, qword ptr [rbp - 0xd0]
    r8 = t279;

    // 0x141dab988: sub rcx, r10
    rcx = v8078;

    // 0x141dab995: add r9, rcx
    r9 = t280;

    // 0x141dab99d: add r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x141dab9a4: add r8, rdx
    r8 = t281;

    // 0x141dab9a7: add r8, rsi
    r8 = v8487;

    // 0x141dab9aa: add r8, rdi
    r8 = v8495;

    // 0x141dab9ad: add r8, r10
    r8 = v8503;

    // 0x141dab9b0: add r8, r9
    r8 = v8511;

    // 0x141dab9bd: add rax, r8
    rax = t282;

    // 0x141dab9c0: add rax, qword ptr [rbp - 0x50]
    rax = t283;

    // 0x141dab9c4: mov r12, r13
    r12 = v8312;

    // 0x141dab9ce: pop rbp
    rbp = v2057;

    // 0x1403bb66f: mov rsp, r12
    rsp = v8545;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7764;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7474;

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
    r9 = v7959;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8145;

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
    rdx = v8304;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v8579;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v8629;

    // 0x1400ccdc3: mov rax, rcx
    rax = v8573;

    // 0x1400ccdc6: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v8573;

    // 0x1400ccdd3: imul r9, r8
    r9 = t284;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v8729;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t285;

    // 0x1400ccdde: mov rcx, r9
    rcx = v8729;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t286;

    // 0x1400ccde5: mov r10, rdx
    r10 = v8735;

    // 0x1400ccde8: shr r10, cl
    r10 = t287;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = t288;

    // 0x1400ccdf4: xor r10, r9
    r10 = t289;

    // 0x1400ccdf7: imul r10, r8
    r10 = t290;

    // 0x1400ccdfb: xor r10, rax
    r10 = t291;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t292;

    // 0x1400cce0b: imul r15, r10
    r15 = t293;

    // 0x1400cce0f: xor rdx, r9
    rdx = t294;

    // 0x1400cce12: imul rdx, r8
    rdx = t295;

    // 0x1400cce16: xor rdx, rax
    rdx = t296;

    // 0x1400cce23: imul rcx, rdx
    rcx = t297;

    // 0x1400cce31: xor rbx, rax
    rbx = t298;

    // 0x1400cce34: xor rbx, rcx
    rbx = t299;

    // 0x1400cce3e: sub rax, r15
    rax = t300;

    // 0x1400cce41: mov rcx, rbx
    rcx = v8833;

    // 0x1400cce44: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee77 = t308;
    *(uint8_t*)0x7fff001fee76 = t309;
    *(uint8_t*)0x7fff001fee75 = t310;
    *(uint8_t*)0x7fff001fee74 = t311;
    *(uint8_t*)0x7fff001fee73 = t312;
    *(uint8_t*)0x7fff001fee72 = t313;
    *(uint8_t*)0x7fff001fee71 = t314;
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
    *(uint8_t*)0x7fff001fee97 = t315;
    *(uint8_t*)0x7fff001fee96 = t316;
    *(uint8_t*)0x7fff001fee95 = t317;
    *(uint8_t*)0x7fff001fee94 = t318;
    *(uint8_t*)0x7fff001fee93 = t319;
    *(uint8_t*)0x7fff001fee92 = t320;
    *(uint8_t*)0x7fff001fee91 = t321;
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
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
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
    *(uint8_t*)0x7fff001fee27 = t329;
    *(uint8_t*)0x7fff001fee26 = t330;
    *(uint8_t*)0x7fff001fee25 = t331;
    *(uint8_t*)0x7fff001fee24 = t332;
    *(uint8_t*)0x7fff001fee23 = t333;
    *(uint8_t*)0x7fff001fee22 = t334;
    *(uint8_t*)0x7fff001fee21 = t335;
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
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t350;
    *(uint8_t*)0x7fff001fef46 = t351;
    *(uint8_t*)0x7fff001fef45 = t352;
    *(uint8_t*)0x7fff001fef44 = t353;
    *(uint8_t*)0x7fff001fef43 = t354;
    *(uint8_t*)0x7fff001fef42 = t355;
    *(uint8_t*)0x7fff001fef41 = t356;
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
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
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
    *(uint8_t*)0x7fff001fef97 = t364;
    *(uint8_t*)0x7fff001fef96 = t365;
    *(uint8_t*)0x7fff001fef95 = t366;
    *(uint8_t*)0x7fff001fef94 = t367;
    *(uint8_t*)0x7fff001fef93 = t368;
    *(uint8_t*)0x7fff001fef92 = t369;
    *(uint8_t*)0x7fff001fef91 = t370;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t371;
    *(uint8_t*)0x7fff001fef9e = t372;
    *(uint8_t*)0x7fff001fef9d = t373;
    *(uint8_t*)0x7fff001fef9c = t374;
    *(uint8_t*)0x7fff001fef9b = t375;
    *(uint8_t*)0x7fff001fef9a = t376;
    *(uint8_t*)0x7fff001fef99 = t377;
    *(uint64_t*)0x7fff001fef98 = v2059;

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
    *(uint8_t*)0x7fff001fefb7 = t378;
    *(uint8_t*)0x7fff001fefb6 = t379;
    *(uint8_t*)0x7fff001fefb5 = t380;
    *(uint8_t*)0x7fff001fefb4 = t381;
    *(uint8_t*)0x7fff001fefb3 = t382;
    *(uint8_t*)0x7fff001fefb2 = t383;
    *(uint8_t*)0x7fff001fefb1 = t384;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040bdcb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14167aa7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14167aa8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141daa752: push rbp
    *(uint8_t*)0x7fff001fee37 = t357;
    *(uint8_t*)0x7fff001fee36 = t358;
    *(uint8_t*)0x7fff001fee35 = t359;
    *(uint8_t*)0x7fff001fee34 = t360;
    *(uint8_t*)0x7fff001fee33 = t361;
    *(uint8_t*)0x7fff001fee32 = t362;
    *(uint8_t*)0x7fff001fee31 = t363;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141daa761: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x61;
    *(uint8_t*)0x7fff001fed86 = 0x48;
    *(uint8_t*)0x7fff001fed85 = 0xc2;
    *(uint8_t*)0x7fff001fed84 = 0x55;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0x95;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141daa791: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x211a8b26d0feff64;

    // 0x141daa7a7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x141daa7ab: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141daa7d2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xbdb494fbb975fac8;

    // 0x141daa7e1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t385;
    *(uint8_t*)0x7fff001fedc6 = t386;
    *(uint8_t*)0x7fff001fedc5 = t387;
    *(uint8_t*)0x7fff001fedc4 = t388;
    *(uint8_t*)0x7fff001fedc3 = t389;
    *(uint8_t*)0x7fff001fedc2 = t390;
    *(uint8_t*)0x7fff001fedc1 = t391;
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x141daa80a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v2966;

    // 0x141daa81c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t399;
    *(uint8_t*)0x7fff001fed76 = t400;
    *(uint8_t*)0x7fff001fed75 = t401;
    *(uint8_t*)0x7fff001fed74 = t402;
    *(uint8_t*)0x7fff001fed73 = t403;
    *(uint8_t*)0x7fff001fed72 = t404;
    *(uint8_t*)0x7fff001fed71 = t405;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x141daa83a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t406;
    *(uint8_t*)0x7fff001fed36 = t407;
    *(uint8_t*)0x7fff001fed35 = t408;
    *(uint8_t*)0x7fff001fed34 = t409;
    *(uint8_t*)0x7fff001fed33 = t410;
    *(uint8_t*)0x7fff001fed32 = t411;
    *(uint8_t*)0x7fff001fed31 = t412;
    *(uint64_t*)0x7fff001fed30 = v3022;

    // 0x141daa849: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x141daa85d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint8_t*)0x7fff001fedbb = t417;
    *(uint8_t*)0x7fff001fedba = t418;
    *(uint8_t*)0x7fff001fedb9 = t419;
    *(uint64_t*)0x7fff001fedb8 = v3050;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t420;

    // 0x141daa869: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t375;
    *(uint8_t*)0x7fff001fee02 = t376;
    *(uint8_t*)0x7fff001fee01 = t377;
    *(uint32_t*)0x7fff001fee00 = v3063;

    // 0x141daa882: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x141daa8d0: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3020;

    // 0x141daa8e8: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v3048;

    // 0x141daa8fc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3099;

    // 0x141daa913: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2895;

    // 0x141daa944: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x141daa95c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3353;

    // 0x141daa97d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0x1e;
    *(uint8_t*)0x7fff001fed8d = 0xc9;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0x2c;
    *(uint8_t*)0x7fff001fed8a = 0x40;
    *(uint8_t*)0x7fff001fed89 = 0xaa;
    *(uint64_t*)0x7fff001fed88 = v3390;

    // 0x141daa991: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x64;
    *(uint8_t*)0x7fff001feda6 = 0xc1;
    *(uint8_t*)0x7fff001feda5 = 0xc8;
    *(uint8_t*)0x7fff001feda4 = 0x3;
    *(uint8_t*)0x7fff001feda3 = 0xd5;
    *(uint8_t*)0x7fff001feda2 = 0xde;
    *(uint8_t*)0x7fff001feda1 = 0x36;
    *(uint64_t*)0x7fff001feda0 = v3411;

    // 0x141daa99b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t432;
    *(uint8_t*)0x7fff001fed92 = t433;
    *(uint8_t*)0x7fff001fed91 = t434;
    *(uint64_t*)0x7fff001fed90 = v3430;

    // 0x141daa9b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x9b;
    *(uint8_t*)0x7fff001fed9e = 0x3e;
    *(uint8_t*)0x7fff001fed9d = 0x37;
    *(uint8_t*)0x7fff001fed9c = 0xfc;
    *(uint8_t*)0x7fff001fed9b = 0x2a;
    *(uint8_t*)0x7fff001fed9a = 0x21;
    *(uint8_t*)0x7fff001fed99 = 0xc9;
    *(uint64_t*)0x7fff001fed98 = v3455;

    // 0x141daa9bd: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141daa9ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdd98417384e5bd7d;

    // 0x141daaa02: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdd98417384e5bd7e;

    // 0x141daaa08: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3555;

    // 0x141daab15: mov qword ptr [rcx + r15], rbx
    *(uint64_t*)0x7fff001fed20 = v3474;

    // 0x141daab2f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141daabd2: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fed27 = 0x9b;
    *(uint8_t*)0x7fff001fed26 = 0x3e;
    *(uint8_t*)0x7fff001fed25 = 0x37;
    *(uint8_t*)0x7fff001fed24 = 0xfc;
    *(uint64_t*)0x7fff001fed20 = v4077;

    // 0x141daac33: sub ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x141daac45: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed23 = t375;
    *(uint8_t*)0x7fff001fed22 = t376;
    *(uint8_t*)0x7fff001fed21 = t377;
    *(uint32_t*)0x7fff001fed20 = v3063;

    // 0x141daaeb7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6ebd1e540214679f;

    // 0x141daaed8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4930;

    // 0x141daaefb: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4952;

    // 0x141daaf25: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5017;

    // 0x141daaf29: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x64;
    *(uint8_t*)0x7fff001fed46 = 0xc1;
    *(uint8_t*)0x7fff001fed45 = 0xc8;
    *(uint8_t*)0x7fff001fed44 = 0x3;
    *(uint8_t*)0x7fff001fed43 = 0xd5;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0x5e;
    *(uint64_t*)0x7fff001fed40 = v5019;

    // 0x141daaf34: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x64;
    *(uint8_t*)0x7fff001fed4e = 0xc1;
    *(uint8_t*)0x7fff001fed4d = 0xc8;
    *(uint8_t*)0x7fff001fed4c = 0x3;
    *(uint8_t*)0x7fff001fed4b = 0xd5;
    *(uint8_t*)0x7fff001fed4a = 0xe7;
    *(uint8_t*)0x7fff001fed49 = 0x5e;
    *(uint64_t*)0x7fff001fed48 = v5047;

    // 0x141daaf53: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v5072;

    // 0x141daaf89: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v4639;

    // 0x141daaf9a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x34;
    *(uint8_t*)0x7fff001fed5e = 0x88;
    *(uint8_t*)0x7fff001fed5d = 0x8e;
    *(uint8_t*)0x7fff001fed5c = 0x98;
    *(uint8_t*)0x7fff001fed5b = 0x63;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v5155;

    // 0x141dab0b8: and ecx, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x141dab0be: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t444;
    *(uint8_t*)0x7fff001fee2e = t445;
    *(uint8_t*)0x7fff001fee2d = t446;
    *(uint8_t*)0x7fff001fee2c = t447;
    *(uint8_t*)0x7fff001fee2b = t448;
    *(uint8_t*)0x7fff001fee2a = t449;
    *(uint8_t*)0x7fff001fee29 = t450;
    *(uint64_t*)0x7fff001fee28 = v5476;

    // 0x141dab0f1: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t451;
    *(uint8_t*)0x7fff001fed66 = t452;
    *(uint8_t*)0x7fff001fed65 = t453;
    *(uint8_t*)0x7fff001fed64 = t454;
    *(uint8_t*)0x7fff001fed63 = t455;
    *(uint8_t*)0x7fff001fed62 = t456;
    *(uint8_t*)0x7fff001fed61 = t457;
    *(uint64_t*)0x7fff001fed60 = v5547;

    // 0x141dab1bf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9e;
    *(uint8_t*)0x7fff001fedb6 = 0xa;
    *(uint8_t*)0x7fff001fedb5 = 0xd5;
    *(uint8_t*)0x7fff001fedb4 = 0xcc;
    *(uint8_t*)0x7fff001fedb3 = 0xa6;
    *(uint8_t*)0x7fff001fedb2 = 0x12;
    *(uint8_t*)0x7fff001fedb1 = 0xd7;
    *(uint64_t*)0x7fff001fedb0 = v5015;

    // 0x141dab1db: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5824;

    // 0x141dab1ef: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = v4088;
    *(uint8_t*)0x7fff001fedf6 = v4089;
    *(uint8_t*)0x7fff001fedf5 = v4090;
    *(uint8_t*)0x7fff001fedf4 = v4091;
    *(uint8_t*)0x7fff001fedf3 = v4224;
    *(uint8_t*)0x7fff001fedf2 = v4225;
    *(uint8_t*)0x7fff001fedf1 = v4226;
    *(uint64_t*)0x7fff001fedf0 = v4924;

    // 0x141dab229: cmp r9, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x141dab23d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5942;

    // 0x141dab270: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t459;
    *(uint8_t*)0x7fff001fed6e = t460;
    *(uint8_t*)0x7fff001fed6d = t461;
    *(uint8_t*)0x7fff001fed6c = t462;
    *(uint8_t*)0x7fff001fed6b = t463;
    *(uint8_t*)0x7fff001fed6a = t464;
    *(uint8_t*)0x7fff001fed69 = t465;
    *(uint64_t*)0x7fff001fed68 = v6013;

    // 0x141dab39a: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6353;

    // 0x141dab415: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6388;

    // 0x141dab41c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t466;
    *(uint8_t*)0x7fff001fede6 = t467;
    *(uint8_t*)0x7fff001fede5 = t468;
    *(uint8_t*)0x7fff001fede4 = t469;
    *(uint8_t*)0x7fff001fede3 = t470;
    *(uint8_t*)0x7fff001fede2 = t471;
    *(uint8_t*)0x7fff001fede1 = t472;
    *(uint64_t*)0x7fff001fede0 = v6531;

    // 0x141dab4a8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6750;

    // 0x141dab4b3: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t473;
    *(uint8_t*)0x7fff001fedbe = t474;
    *(uint8_t*)0x7fff001fedbd = t475;
    *(uint8_t*)0x7fff001fedbc = t476;
    *(uint8_t*)0x7fff001fedbb = t477;
    *(uint8_t*)0x7fff001fedba = t478;
    *(uint8_t*)0x7fff001fedb9 = t479;
    *(uint64_t*)0x7fff001fedb8 = v6772;

    // 0x141dab4c4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x80;
    *(uint8_t*)0x7fff001fedc6 = 0x52;
    *(uint8_t*)0x7fff001fedc5 = 0x53;
    *(uint8_t*)0x7fff001fedc4 = 0x79;
    *(uint8_t*)0x7fff001fedc3 = 0xae;
    *(uint8_t*)0x7fff001fedc2 = 0xd5;
    *(uint8_t*)0x7fff001fedc1 = 0x7f;
    *(uint64_t*)0x7fff001fedc0 = v6793;

    // 0x141dab4cf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x80;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0x53;
    *(uint8_t*)0x7fff001fedcc = 0x7a;
    *(uint8_t*)0x7fff001fedcb = 0xee;
    *(uint8_t*)0x7fff001fedca = 0xd5;
    *(uint8_t*)0x7fff001fedc9 = 0xbd;
    *(uint64_t*)0x7fff001fedc8 = v6813;

    // 0x141dab516: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t480;
    *(uint8_t*)0x7fff001fedfe = t481;
    *(uint8_t*)0x7fff001fedfd = t482;
    *(uint8_t*)0x7fff001fedfc = t483;
    *(uint8_t*)0x7fff001fedfb = t484;
    *(uint8_t*)0x7fff001fedfa = t485;
    *(uint8_t*)0x7fff001fedf9 = t486;
    *(uint64_t*)0x7fff001fedf8 = v6897;

    // 0x141dab51e: mov eax, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x141dab521: and eax, 0x4550c04
    *(bytes<0>*)<sym> = t488;

    // 0x141dab526: add eax, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    *(bytes<0>*)<sym> = t490;

    // 0x141dab537: and r8d, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x141dab53a: neg eax
    *(bytes<0>*)<sym> = t492;

    // 0x141dab53c: add eax, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x141dab53f: add eax, 0x14550c04
    *(bytes<0>*)<sym> = t494;

    // 0x141dab544: and eax, r12d
    *(bytes<0>*)<sym> = t495;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    *(bytes<0>*)<sym> = t496;

    // 0x141dab560: cmp r8d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x141dab56a: cmp eax, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x141dab571: add edx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x141dab578: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t500;

    // 0x141dab57f: sub r8d, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x141dab582: sub r8d, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x141dab58f: and edi, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x141dab592: and r14d, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x141dab5a4: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t505;

    // 0x141dab5b5: cmp edi, edx
    *(bytes<0>*)<sym> = t506;

    // 0x141dab5bd: cmp r14d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141dab5c4: add ecx, r13d
    *(bytes<0>*)<sym> = t508;

    // 0x141dab5c7: neg ecx
    *(bytes<0>*)<sym> = t509;

    // 0x141dab5c9: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t510;

    // 0x141dab5e4: movzx ecx, dl
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x141dab691: mov r9d, esi
    *(bytes<0>*)<sym> = t513;

    // 0x141dab694: or r9d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x141dab697: add ecx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x141dab699: sub ecx, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x141dab6a3: mov eax, edx
    *(bytes<0>*)<sym> = t517;

    // 0x141dab6a5: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t518;

    // 0x141dab6b0: mov ebx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x141dab6b2: lea r14d, [rdx - 1]
    *(bytes<0>*)<sym> = t520;

    // 0x141dab6e2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t521;
    *(uint8_t*)0x7fff001fedfe = t522;
    *(uint8_t*)0x7fff001fedfd = t523;
    *(uint8_t*)0x7fff001fedfc = t524;
    *(uint8_t*)0x7fff001fedfb = t525;
    *(uint8_t*)0x7fff001fedfa = t526;
    *(uint8_t*)0x7fff001fedf9 = t527;
    *(uint64_t*)0x7fff001fedf8 = v7590;

    // 0x141dab6ee: and ebx, r12d
    *(bytes<0>*)<sym> = t528;

    // 0x141dab6f1: mov r15d, esi
    *(bytes<0>*)<sym> = t513;

    // 0x141dab6f4: and r15d, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x141dab6f7: and r10d, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x141dab6fa: and r14d, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x141dab706: cmp ebx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x141dab70d: add esi, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x141dab710: add esi, 0x7ffff
    *(bytes<0>*)<sym> = t534;

    // 0x141dab716: and esi, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x141dab719: add r9d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x141dab71c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t537;

    // 0x141dab729: cmp r10d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x141dab732: cmp esi, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x141dab740: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v7751;

    // 0x141dab747: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v7764;

    // 0x141dab74b: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v7474;

    // 0x141dab774: movzx esi, bl
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x141dab7d2: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v7959;

    // 0x141dab885: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t570;
    *(uint8_t*)0x7fff001fef36 = t571;
    *(uint8_t*)0x7fff001fef35 = t572;
    *(uint8_t*)0x7fff001fef34 = t573;
    *(uint8_t*)0x7fff001fef33 = t574;
    *(uint8_t*)0x7fff001fef32 = t575;
    *(uint8_t*)0x7fff001fef31 = t576;
    *(uint64_t*)0x7fff001fef30 = v8145;

    // 0x141dab8fb: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
    *(uint64_t*)0x7fff001fefb0 = v8304;

    // 0x141dab957: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t584;
    *(uint8_t*)0x7fff001fefde = t585;
    *(uint8_t*)0x7fff001fefdd = t586;
    *(uint8_t*)0x7fff001fefdc = t587;
    *(uint8_t*)0x7fff001fefdb = t588;
    *(uint8_t*)0x7fff001fefda = t589;
    *(uint8_t*)0x7fff001fefd9 = t590;
    *(uint64_t*)0x7fff001fefd8 = v8395;

    // 0x141dab972: mov qword ptr [r13 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v8424;

    // 0x1403bb672: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb677;

    // 0x1403bb67f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb683;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feff7 = t598;
    *(uint8_t*)0x7fff001feff6 = t599;
    *(uint8_t*)0x7fff001feff5 = t600;
    *(uint8_t*)0x7fff001feff4 = t601;
    *(uint8_t*)0x7fff001feff3 = t602;
    *(uint8_t*)0x7fff001feff2 = t603;
    *(uint8_t*)0x7fff001feff1 = t604;
    *(uint64_t*)0x7fff001feff0 = v8609;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fefef = t605;
    *(uint8_t*)0x7fff001fefee = t606;
    *(uint8_t*)0x7fff001fefed = t607;
    *(uint8_t*)0x7fff001fefec = t608;
    *(uint8_t*)0x7fff001fefeb = t609;
    *(uint8_t*)0x7fff001fefea = t610;
    *(uint8_t*)0x7fff001fefe9 = t611;
    *(uint64_t*)0x7fff001fefe8 = v8585;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t612;
    *(uint8_t*)0x7fff001fefe6 = t613;
    *(uint8_t*)0x7fff001fefe5 = t614;
    *(uint8_t*)0x7fff001fefe4 = t615;
    *(uint8_t*)0x7fff001fefe3 = t616;
    *(uint8_t*)0x7fff001fefe2 = t617;
    *(uint8_t*)0x7fff001fefe1 = t618;
    *(uint64_t*)0x7fff001fefe0 = v8593;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v8625;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t626;
    *(uint8_t*)0x7fff001fefd6 = t627;
    *(uint8_t*)0x7fff001fefd5 = t628;
    *(uint8_t*)0x7fff001fefd4 = t629;
    *(uint8_t*)0x7fff001fefd3 = t630;
    *(uint8_t*)0x7fff001fefd2 = t631;
    *(uint8_t*)0x7fff001fefd1 = t632;
    *(uint64_t*)0x7fff001fefd0 = v8623;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0xc;
    *(uint8_t*)0x7fff001fefa9 = 0xce;
    *(uint64_t*)0x7fff001fefa8 = 0x1400cce46;

    // 0x7db738f60a536529: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t633;
    *(uint8_t*)0x7db738f60a536529 = t633;

    // 0x7db738f60a53652b: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t634;
    *(uint8_t*)0x7db738f60a536529 = t634;

    // 0x7db738f60a53652d: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t635;
    *(uint8_t*)0x7db738f60a536529 = t635;

    // 0x7db738f60a53652f: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t636;
    *(uint8_t*)0x7db738f60a536529 = t636;

    // 0x7db738f60a536531: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t637;
    *(uint8_t*)0x7db738f60a536529 = t637;

    // 0x7db738f60a536533: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t638;
    *(uint8_t*)0x7db738f60a536529 = t638;

    // 0x7db738f60a536535: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t639;
    *(uint8_t*)0x7db738f60a536529 = t639;

    // 0x7db738f60a536537: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t640;
    *(uint8_t*)0x7db738f60a536529 = t640;

    // 0x7db738f60a536539: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t641;
    *(uint8_t*)0x7db738f60a536529 = t641;

    // 0x7db738f60a53653b: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t642;
    *(uint8_t*)0x7db738f60a536529 = t642;

    // 0x7db738f60a53653d: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t643;
    *(uint8_t*)0x7db738f60a536529 = t643;

    // 0x7db738f60a53653f: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t644;
    *(uint8_t*)0x7db738f60a536529 = t644;

    // 0x7db738f60a536541: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t645;
    *(uint8_t*)0x7db738f60a536529 = t645;

    // 0x7db738f60a536543: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t646;
    *(uint8_t*)0x7db738f60a536529 = t646;

    // 0x7db738f60a536545: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t647;
    *(uint8_t*)0x7db738f60a536529 = t647;

    // 0x7db738f60a536547: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t648;
    *(uint8_t*)0x7db738f60a536529 = t648;

    // 0x7db738f60a536549: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t649;
    *(uint8_t*)0x7db738f60a536529 = t649;

    // 0x7db738f60a53654b: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t650;
    *(uint8_t*)0x7db738f60a536529 = t650;

    // 0x7db738f60a53654d: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t651;
    *(uint8_t*)0x7db738f60a536529 = t651;

    // 0x7db738f60a53654f: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t652;
    *(uint8_t*)0x7db738f60a536529 = t652;

    // 0x7db738f60a536551: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t653;
    *(uint8_t*)0x7db738f60a536529 = t653;

    // 0x7db738f60a536553: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t654;
    *(uint8_t*)0x7db738f60a536529 = t654;

    // 0x7db738f60a536555: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t655;
    *(uint8_t*)0x7db738f60a536529 = t655;

    // 0x7db738f60a536557: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t656;
    *(uint8_t*)0x7db738f60a536529 = t656;

    // 0x7db738f60a536559: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t657;
    *(uint8_t*)0x7db738f60a536529 = t657;

    // 0x7db738f60a53655b: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t658;
    *(uint8_t*)0x7db738f60a536529 = t658;

    // 0x7db738f60a53655d: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t659;
    *(uint8_t*)0x7db738f60a536529 = t659;

    // 0x7db738f60a53655f: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t660;
    *(uint8_t*)0x7db738f60a536529 = t660;

    // 0x7db738f60a536561: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t661;
    *(uint8_t*)0x7db738f60a536529 = t661;

    // 0x7db738f60a536563: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t662;
    *(uint8_t*)0x7db738f60a536529 = t662;

    // 0x7db738f60a536565: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t663;
    *(uint8_t*)0x7db738f60a536529 = t663;

    // 0x7db738f60a536567: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t664;
    *(uint8_t*)0x7db738f60a536529 = t664;

    // 0x7db738f60a536569: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t665;
    *(uint8_t*)0x7db738f60a536529 = t665;

    // 0x7db738f60a53656b: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t666;
    *(uint8_t*)0x7db738f60a536529 = t666;

    // 0x7db738f60a53656d: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t667;
    *(uint8_t*)0x7db738f60a536529 = t667;

    // 0x7db738f60a53656f: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t668;
    *(uint8_t*)0x7db738f60a536529 = t668;

    // 0x7db738f60a536571: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t669;
    *(uint8_t*)0x7db738f60a536529 = t669;

    // 0x7db738f60a536573: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t670;
    *(uint8_t*)0x7db738f60a536529 = t670;

    // 0x7db738f60a536575: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t671;
    *(uint8_t*)0x7db738f60a536529 = t671;

    // 0x7db738f60a536577: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t672;
    *(uint8_t*)0x7db738f60a536529 = t672;

    // 0x7db738f60a536579: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t673;
    *(uint8_t*)0x7db738f60a536529 = t673;

    // 0x7db738f60a53657b: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t674;
    *(uint8_t*)0x7db738f60a536529 = t674;

    // 0x7db738f60a53657d: add byte ptr [rax], al
    *(uint8_t*)0x7db738f60a536529 = t675;
    *(uint8_t*)0x7db738f60a536529 = t675;
```

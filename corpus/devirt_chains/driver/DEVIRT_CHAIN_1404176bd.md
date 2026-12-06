# Devirtualized pseudocode — chain driver_1404176bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404176bd` |
| seed | `0x2cd67d3dbf870e12` |
| insns_emulated | `3719` |
| expected_insns | `1499` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd6d01ffc670adae4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1364 |
| raw mem_writes | 5884 |
| stmts after lifting | 3012 |
| constant-only writes before fold | 1547 |
| constant-only writes after fold  | 1547 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 954 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.98 |

## Final register state (meta.final_regs)

```
   rax = 0xd6d01ffc670aca08
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd6d01ffc670adae6
```

## CSE common sub-expressions

```
    t1 = (v3061 ^ v3059)
    t2 = (v3063 * v3059)
    t3 = (v3074 >> 0x3c)
    t4 = (v3083 >> 0x20)
    t5 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
    t6 = (v3092 ^ v3070)
    t7 = (v3110 ^ v3108)
    t8 = (v3112 * v3108)
    t9 = (v3123 >> 0x3c)
   t10 = (v3132 >> 0x20)
   t11 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t12 = (v3106 * v3059)
   t13 = (v3141 ^ v3119)
   t14 = (v3152 * v3108)
   t15 = (v3159 ^ v3148)
   t16 = (v3170 ^ v3163)
   t17 = concat(0x0, ((v3184 == 0) ? 0x1 : 0x0))
   t18 = (v3212 ^ v3199)
   t19 = (v3214 * v3199)
   t20 = (v3225 >> 0x3c)
   t21 = (v3234 >> 0x20)
   t22 = (v3236 >> (zext<64>(extract<7:0>(v3227)) & 0x3f))
   t23 = (v3243 ^ v3221)
   t24 = (v3250 * v3199)
   t25 = (v3257 ^ v3148)
   t26 = (v3279 ^ v3261)
   t27 = concat(0x0, ((v3293 == 0) ? 0x1 : 0x0))
   t28 = (v3310 ^ v3308)
   t29 = (v3312 * v3308)
   t30 = (v3323 >> 0x3c)
   t31 = (v3332 >> 0x20)
   t32 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t33 = (v3341 ^ v3319)
   t34 = (v3348 * v3308)
   t35 = (v3355 ^ v3148)
   t36 = (v3366 ^ v3359)
   t37 = concat(0x0, ((v3380 == 0) ? 0x1 : 0x0))
   t38 = (v3306 | v3393)
   t39 = (v3197 | v3748)
   t40 = (v3820 * v3802)
   t41 = (v3826 + v3822)
   t42 = (v3828 * 0x600000000400)
   t43 = (v3866 * v3864)
   t44 = (v3924 * v3864)
   t45 = (v3926 + v2867)
   t46 = (v3930 - v3857)
   t47 = (v3946 + v3938)
   t48 = (v4745 ^ v4741)
   t49 = (v4747 * v4741)
   t50 = (v4758 >> 0x3c)
   t51 = (v4767 >> 0x20)
   t52 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
   t53 = (v4776 ^ v4754)
   t54 = (v4792 ^ v4790)
   t55 = (v4794 * v4790)
   t56 = (v4805 >> 0x3c)
   t57 = (v4814 >> 0x20)
   t58 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t59 = (v4783 * v4741)
   t60 = (v4823 ^ v4801)
   t61 = (v4834 * v4790)
   t62 = (v4841 ^ v4830)
   t63 = (v4854 ^ v4845)
   t64 = concat(0x0, ((v4868 == 0) ? 0x1 : 0x0))
   t65 = (v4885 ^ v4883)
   t66 = (v4887 * v4883)
   t67 = (v4898 >> 0x3c)
   t68 = (v4907 >> 0x20)
   t69 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t70 = (v4916 ^ v4894)
   t71 = (v4923 * v4883)
   t72 = (v4930 ^ v4852)
   t73 = (v4952 ^ v4934)
   t74 = concat(0x0, ((v4966 == 0) ? 0x1 : 0x0))
   t75 = (v4961 | v4863)
   t76 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t77 = (v5111 ^ v5107)
   t78 = (v5113 * v5107)
   t79 = (v5124 >> 0x3c)
   t80 = (v5133 >> 0x20)
   t81 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
   t82 = (v5149 + v4743)
   t83 = (v5142 ^ v5120)
   t84 = (v5165 * v5107)
   t85 = (v5172 ^ v4852)
   t86 = concat(0x0, ((v5198 == 0) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v5198 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5217)
   t89 = (v4681 * v5218)
   t90 = (v5244 - v5236)
   t91 = (v5281 ^ v5277)
   t92 = (v5283 * v5277)
   t93 = (v5294 >> 0x3c)
   t94 = (v5303 >> 0x20)
   t95 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
   t96 = (v5279 ^ v5319)
   t97 = (v5321 * v5319)
   t98 = (v5332 >> 0x3c)
   t99 = (v5341 >> 0x20)
  t100 = (v5343 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t101 = (v5312 ^ v5290)
  t102 = (v5357 * v5277)
  t103 = (v5350 ^ v5328)
  t104 = (v5368 * v5319)
  t105 = zext<?>(v5379)
  t106 = zext<?>(v5382)
  t107 = (v5375 ^ v5364)
  t108 = (v5397 ^ v5390)
  t109 = (v5406 + v5399)
  t110 = (v5236 + v5242)
  t111 = zext<?>(v5435)
  t112 = zext<?>(v5445)
  t113 = zext<?>(v5455)
  t114 = zext<?>(v5506)
  t115 = zext<?>(v5546)
  t116 = zext<?>(v5557)
  t117 = zext<?>(v5560)
  t118 = zext<?>(v5568)
  t119 = zext<?>(v5579)
  t120 = zext<?>(v5588)
  t121 = zext<?>(v5608)
  t122 = zext<?>(v5634)
  t123 = zext<?>(v5649)
  t124 = zext<?>(v5657)
  t125 = zext<?>(v5674)
  t126 = zext<?>(v5697)
  t127 = concat(0x0, (((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0))
  t128 = (v5408 >> 0x1a)
  t129 = zext<?>(v5895)
  t130 = zext<?>(v5908)
  t131 = concat(0x0, (((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5944)
  t133 = zext<?>(v5971)
  t134 = zext<?>(v5985)
  t135 = zext<?>(v5993)
  t136 = zext<?>(v6002)
  t137 = zext<?>(v6011)
  t138 = zext<?>(v6026)
  t139 = zext<?>(v6034)
  t140 = zext<?>(v6053)
  t141 = zext<?>(v6068)
  t142 = concat(extract<63:8>(v5650), ((v6082 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v6069), (((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v6069), ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0))))
  t146 = concat(extract<63:8>(v5650), 0x0)
  t147 = concat(0x0, extract<7:0>(v6053))
  t148 = zext<?>(v6159)
  t149 = zext<?>(v6167)
  t150 = zext<?>(v6181)
  t151 = concat(extract<63:8>(v6160), (extract<7:0>(v6159) | extract<7:0>(v6181)))
  t152 = concat(extract<63:8>(v6160), 0x0)
  t153 = concat(extract<63:8>(v6182), (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5994), ((v6226 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)) | (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, (extract<7:0>(v6053) + ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))))
  t158 = concat(0x0, ((extract<7:0>(v6053) + ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))) - (((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)) | (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0))))
  t159 = zext<?>(v6285)
  t160 = zext<?>(v6288)
  t161 = zext<?>(v6298)
  t162 = zext<?>(v6306)
  t163 = (v6342 * v5218)
  t164 = (v6385 + v6359)
  t165 = (v6416 - v6403)
  t166 = (v6432 + v6424)
  t167 = (v6442 - v6458)
  t168 = (v6462 - v6403)
  t169 = (v6450 + v6403)
  t170 = (v6478 + v6458)
  t171 = (v8169 ^ v8167)
  t172 = (v8171 * v8167)
  t173 = (v8182 >> 0x3c)
  t174 = (v8191 >> 0x20)
  t175 = (v8193 >> (zext<64>(extract<7:0>(v8184)) & 0x3f))
  t176 = (v8200 ^ v8178)
  t177 = (v8238 * v8167)
  t178 = (v8245 ^ v4852)
  t179 = (v8249 - v8298)
  t180 = (v8314 + v8306)
  t181 = zext<?>(v8326)
  t182 = (v8316 * v8327)
  t183 = (v8334 + v8298)
  t184 = (v8357 | v3179)
  t185 = (v8377 - v8349)
  t186 = (v8359 | v3375)
  t187 = concat(0x0, ((v8411 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v8417)
  t189 = (v8429 ^ v8427)
  t190 = (v8431 * v8427)
  t191 = (v8442 >> 0x3c)
  t192 = (v8451 >> 0x20)
  t193 = (v8453 >> (zext<64>(extract<7:0>(v8444)) & 0x3f))
  t194 = (v8460 ^ v8438)
  t195 = (v8467 * v8427)
  t196 = (v8474 ^ v3148)
  t197 = (v8496 - v8349)
  t198 = (v8498 - v8389)
  t199 = (v8514 + v8506)
  t200 = (v8516 * v8425)
  t201 = (v8389 + v8524)
  t202 = (v8541 + v8349)
  t203 = (v8591 - v8543)
  t204 = (v8634 - v8349)
  t205 = (v8636 - v8389)
  t206 = (v8644 - v8524)
  t207 = (v8668 + v8660)
  t208 = (v8543 + v4997)
  t209 = (v8686 + v8698)
  t210 = (v8727 * v8729)
  t211 = (v8759 - v8749)
  t212 = (v8774 + v8766)
  t213 = (v8776 * v8327)
  t214 = (v8788 - v8749)
  t215 = (v8731 - v8749)
  t216 = (v8749 + v8784)
  t217 = (v8790 - v8784)
  t218 = (v8798 - v8784)
  t219 = (v8784 + v8745)
  t220 = (v8806 + v8834)
  t221 = (v8816 - v8834)
  t222 = (v8824 + v8834)
  t223 = (v8846 * v8528)
  t224 = (v8838 + v8862)
  t225 = (v8854 + v8862)
  t226 = -(v8874)
  t227 = zext<?>(v8906)
  t228 = zext<?>(v8911)
  t229 = zext<?>(v8919)
  t230 = zext<?>(v8922)
  t231 = zext<?>(v8930)
  t232 = zext<?>(v8939)
  t233 = zext<?>(v8942)
  t234 = zext<?>(v8950)
  t235 = zext<?>(v8959)
  t236 = zext<?>(v8962)
  t237 = zext<?>(v8971)
  t238 = (v8979 >> 0x1a)
  t239 = zext<?>(v8988)
  t240 = zext<?>(v8991)
  t241 = (v9001 >> 0x19)
  t242 = zext<?>(v9010)
  t243 = concat(0x0, (((~(v9027) & ~(v9031)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v9060)
  t245 = zext<?>(v9071)
  t246 = zext<?>(v9080)
  t247 = (v9081 << 0x1a)
  t248 = (v8972 | v9091)
  t249 = zext<?>(v9105)
  t250 = zext<?>(v9113)
  t251 = (v9121 >> 0x34)
  t252 = (v8904 >> 0x33)
  t253 = zext<?>(v9137)
  t254 = zext<?>(v9145)
  t255 = zext<?>(v9154)
  t256 = concat(0x0, ((v9175 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v9179)
  t258 = concat(0x0, (((~(v9196) & ~(v9200)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v9204)
  t260 = zext<?>(v9212)
  t261 = concat(extract<63:16>(v9123), (extract<15:0>(v9123) + zext<?>(v9222)))
  t262 = zext<?>(v9262)
  t263 = (v9098 & v9271)
  t264 = zext<?>(v9280)
  t265 = (v9281 << 0x34)
  t266 = (v9273 | v9289)
  t267 = (v9314 | v4968)
  t268 = (v9387 * v9389)
  t269 = (v9389 - v9367)
  t270 = (v9395 + v9403)
  t271 = (v9361 | v4870)
  t272 = (v9424 | v9316)
  t273 = (v9431 * v9405)
  t274 = (v9391 - v9438)
  t275 = (v9453 - v9374)
  t276 = (v9461 + v9403)
  t277 = zext<?>(v9496)
  t278 = zext<?>(v9504)
  t279 = zext<?>(v9515)
  t280 = zext<?>(v9523)
  t281 = zext<?>(v9526)
  t282 = zext<?>(v9534)
  t283 = (v9535 + v9604)
  t284 = (v9612 * v9620)
  t285 = (v9604 - v9622)
  t286 = (v9637 + v7753)
  t287 = (v9675 + v8478)
  t288 = (v9795 - v9793)
  t289 = (v9797 + v9789)
  t290 = (v9805 * v9620)
  t291 = (v9877 * v9620)
  t292 = (v9789 - v9813)
  t293 = (v9867 - v9885)
  t294 = (v9930 + v9922)
  t295 = (v9957 * v9955)
  t296 = (v9988 - v9904)
  t297 = (v9996 - v9622)
  t298 = (v10004 * v9955)
  t299 = (v10016 * v9793)
  t300 = (v10018 + v9908)
  t301 = (v10022 - v9918)
  t302 = (v10030 * v9955)
  t303 = zext<?>(v10042)
  t304 = zext<?>(v10045)
  t305 = zext<?>(v10054)
  t306 = (v9683 >> 0x20)
  t307 = zext<?>(v10066)
  t308 = zext<?>(v10075)
  t309 = (v9922 - v9940)
  t310 = (v10101 + v10093)
  t311 = (v10103 * v10091)
  t312 = (v10091 | v4870)
  t313 = (v10115 | v9343)
  t314 = (v10122 | v9316)
  t315 = (v10136 - v10138)
  t316 = (v10140 * v10129)
  t317 = (v10148 + v10138)
  t318 = (v10186 * v3802)
  t319 = (v10192 + v10188)
  t320 = (v10194 * v5036)
  t321 = (v10217 - v10219)
  t322 = (v10221 - v10229)
  t323 = (v10229 + v9367)
  t324 = (v10239 + v10219)
  t325 = (v10257 + v10255)
  t326 = (v10324 - v9904)
  t327 = (v10332 - v10340)
  t328 = (v10340 + v10316)
  t329 = (v10350 + v9904)
  t330 = (v10342 - v10012)
  t331 = (v10358 + v10012)
  t332 = (v10409 + v3864)
  t333 = (v10413 + v9813)
  t334 = (v10421 + v9918)
  t335 = (v9908 - v9918)
  t336 = (v10429 + v10038)
  t337 = (v10437 - v10038)
  t338 = zext<?>(v10549)
  t339 = zext<?>(v10574)
  t340 = zext<?>(v10651)
  t341 = zext<?>(v10660)
  t342 = zext<?>(v10669)
  t343 = zext<?>(v10697)
  t344 = (v10093 - v10111)
  t345 = (v10752 + v10744)
  t346 = (v10774 + v9885)
  t347 = (v10782 + v9940)
  t348 = (v10790 + v10111)
  t349 = (v10814 + v10806)
  t350 = (v10816 + v8708)
  t351 = extract<63:56>(v2048)
  t352 = extract<55:48>(v2048)
  t353 = extract<47:40>(v2048)
  t354 = extract<39:32>(v2048)
  t355 = extract<31:24>(v2048)
  t356 = extract<23:16>(v2048)
  t357 = extract<15:8>(v2048)
  t358 = extract<63:56>(v2050)
  t359 = extract<55:48>(v2050)
  t360 = extract<47:40>(v2050)
  t361 = extract<39:32>(v2050)
  t362 = extract<31:24>(v2050)
  t363 = extract<23:16>(v2050)
  t364 = extract<15:8>(v2050)
  t365 = extract<63:56>(v2054)
  t366 = extract<55:48>(v2054)
  t367 = extract<47:40>(v2054)
  t368 = extract<39:32>(v2054)
  t369 = extract<31:24>(v2054)
  t370 = extract<23:16>(v2054)
  t371 = extract<15:8>(v2054)
  t372 = extract<63:56>(v2058)
  t373 = extract<55:48>(v2058)
  t374 = extract<47:40>(v2058)
  t375 = extract<39:32>(v2058)
  t376 = extract<31:24>(v2058)
  t377 = extract<23:16>(v2058)
  t378 = extract<15:8>(v2058)
  t379 = extract<63:56>(v2056)
  t380 = extract<55:48>(v2056)
  t381 = extract<47:40>(v2056)
  t382 = extract<39:32>(v2056)
  t383 = extract<31:24>(v2056)
  t384 = extract<23:16>(v2056)
  t385 = extract<15:8>(v2056)
  t386 = extract<63:56>(v2051)
  t387 = extract<55:48>(v2051)
  t388 = extract<47:40>(v2051)
  t389 = extract<39:32>(v2051)
  t390 = extract<31:24>(v2051)
  t391 = extract<23:16>(v2051)
  t392 = extract<15:8>(v2051)
  t393 = extract<63:56>(v2053)
  t394 = extract<55:48>(v2053)
  t395 = extract<47:40>(v2053)
  t396 = extract<39:32>(v2053)
  t397 = extract<31:24>(v2053)
  t398 = extract<23:16>(v2053)
  t399 = extract<15:8>(v2053)
  t400 = extract<63:56>(v2055)
  t401 = extract<55:48>(v2055)
  t402 = extract<47:40>(v2055)
  t403 = extract<39:32>(v2055)
  t404 = extract<31:24>(v2055)
  t405 = extract<23:16>(v2055)
  t406 = extract<15:8>(v2055)
  t407 = extract<63:56>(v2057)
  t408 = extract<55:48>(v2057)
  t409 = extract<47:40>(v2057)
  t410 = extract<39:32>(v2057)
  t411 = extract<31:24>(v2057)
  t412 = extract<23:16>(v2057)
  t413 = extract<15:8>(v2057)
  t414 = extract<63:56>(v2403)
  t415 = extract<55:48>(v2403)
  t416 = extract<47:40>(v2403)
  t417 = extract<39:32>(v2403)
  t418 = extract<31:24>(v2403)
  t419 = extract<23:16>(v2403)
  t420 = extract<15:8>(v2403)
  t421 = extract<63:56>(v2059)
  t422 = extract<55:48>(v2059)
  t423 = extract<47:40>(v2059)
  t424 = extract<39:32>(v2059)
  t425 = extract<31:24>(v2059)
  t426 = extract<23:16>(v2059)
  t427 = extract<15:8>(v2059)
  t428 = extract<63:56>(v2049)
  t429 = extract<55:48>(v2049)
  t430 = extract<47:40>(v2049)
  t431 = extract<39:32>(v2049)
  t432 = extract<31:24>(v2049)
  t433 = extract<23:16>(v2049)
  t434 = extract<15:8>(v2049)
  t435 = extract<63:56>(v3179)
  t436 = extract<55:48>(v3179)
  t437 = extract<47:40>(v3179)
  t438 = extract<39:32>(v3179)
  t439 = extract<31:24>(v3179)
  t440 = extract<23:16>(v3179)
  t441 = extract<15:8>(v3179)
  t442 = extract<63:56>(v2940)
  t443 = extract<55:48>(v2940)
  t444 = extract<47:40>(v2940)
  t445 = extract<39:32>(v2940)
  t446 = extract<31:24>(v2940)
  t447 = extract<23:16>(v2940)
  t448 = extract<15:8>(v2940)
  t449 = extract<63:56>(v3148)
  t450 = extract<55:48>(v3148)
  t451 = extract<47:40>(v3148)
  t452 = extract<39:32>(v3148)
  t453 = extract<31:24>(v3148)
  t454 = extract<23:16>(v3148)
  t455 = extract<15:8>(v3148)
  t456 = extract<63:56>(v3288)
  t457 = extract<55:48>(v3288)
  t458 = extract<47:40>(v3288)
  t459 = extract<39:32>(v3288)
  t460 = extract<31:24>(v3288)
  t461 = extract<23:16>(v3288)
  t462 = extract<15:8>(v3288)
  t463 = extract<63:56>(v3375)
  t464 = extract<55:48>(v3375)
  t465 = extract<47:40>(v3375)
  t466 = extract<39:32>(v3375)
  t467 = extract<31:24>(v3375)
  t468 = extract<23:16>(v3375)
  t469 = extract<15:8>(v3375)
  t470 = extract<63:56>(v3802)
  t471 = extract<55:48>(v3802)
  t472 = extract<47:40>(v3802)
  t473 = extract<39:32>(v3802)
  t474 = extract<31:24>(v3802)
  t475 = extract<23:16>(v3802)
  t476 = extract<15:8>(v3802)
  t477 = extract<63:56>(v3838)
  t478 = extract<55:48>(v3838)
  t479 = extract<47:40>(v3838)
  t480 = extract<39:32>(v3838)
  t481 = extract<31:24>(v3838)
  t482 = extract<23:16>(v3838)
  t483 = extract<15:8>(v3838)
  t484 = extract<63:56>(v3868)
  t485 = extract<55:48>(v3868)
  t486 = extract<47:40>(v3868)
  t487 = extract<39:32>(v3868)
  t488 = extract<31:24>(v3868)
  t489 = extract<23:16>(v3868)
  t490 = extract<15:8>(v3868)
  t491 = extract<63:56>(v3864)
  t492 = extract<55:48>(v3864)
  t493 = extract<47:40>(v3864)
  t494 = extract<39:32>(v3864)
  t495 = extract<31:24>(v3864)
  t496 = extract<23:16>(v3864)
  t497 = extract<15:8>(v3864)
  t498 = extract<63:56>(v4108)
  t499 = extract<55:48>(v4108)
  t500 = extract<47:40>(v4108)
  t501 = extract<39:32>(v4108)
  t502 = extract<31:24>(v4108)
  t503 = extract<23:16>(v4108)
  t504 = extract<15:8>(v4108)
  t505 = extract<63:56>(v4852)
  t506 = extract<55:48>(v4852)
  t507 = extract<47:40>(v4852)
  t508 = extract<39:32>(v4852)
  t509 = extract<31:24>(v4852)
  t510 = extract<23:16>(v4852)
  t511 = extract<15:8>(v4852)
  t512 = extract<63:56>(v5010)
  t513 = extract<55:48>(v5010)
  t514 = extract<47:40>(v5010)
  t515 = extract<39:32>(v5010)
  t516 = extract<31:24>(v5010)
  t517 = extract<23:16>(v5010)
  t518 = extract<15:8>(v5010)
  t519 = extract<63:56>(v5023)
  t520 = extract<55:48>(v5023)
  t521 = extract<47:40>(v5023)
  t522 = extract<39:32>(v5023)
  t523 = extract<31:24>(v5023)
  t524 = extract<23:16>(v5023)
  t525 = extract<15:8>(v5023)
  t526 = extract<63:56>(v5036)
  t527 = extract<55:48>(v5036)
  t528 = extract<47:40>(v5036)
  t529 = extract<39:32>(v5036)
  t530 = extract<31:24>(v5036)
  t531 = extract<23:16>(v5036)
  t532 = extract<15:8>(v5036)
  t533 = extract<63:56>(v5062)
  t534 = extract<55:48>(v5062)
  t535 = extract<47:40>(v5062)
  t536 = extract<39:32>(v5062)
  t537 = extract<31:24>(v5062)
  t538 = extract<23:16>(v5062)
  t539 = extract<15:8>(v5062)
  t540 = extract<63:56>(v5075)
  t541 = extract<55:48>(v5075)
  t542 = extract<47:40>(v5075)
  t543 = extract<39:32>(v5075)
  t544 = extract<31:24>(v5075)
  t545 = extract<23:16>(v5075)
  t546 = extract<15:8>(v5075)
  t547 = (v5176 - v5183)
  t548 = (extract<31:0>(v5215) & extract<31:0>(v5105))
  t549 = extract<63:56>(v5218)
  t550 = extract<55:48>(v5218)
  t551 = extract<47:40>(v5218)
  t552 = extract<39:32>(v5218)
  t553 = extract<31:24>(v5217)
  t554 = extract<23:16>(v5217)
  t555 = extract<15:8>(v5217)
  t556 = extract<63:56>(v5260)
  t557 = extract<55:48>(v5260)
  t558 = extract<47:40>(v5260)
  t559 = extract<39:32>(v5260)
  t560 = extract<31:24>(v5260)
  t561 = extract<23:16>(v5260)
  t562 = extract<15:8>(v5260)
  t563 = extract<31:0>(v5375)
  t564 = (v5379 ^ extract<31:0>(v5364))
  t565 = extract<63:56>(v5416)
  t566 = extract<55:48>(v5416)
  t567 = extract<47:40>(v5416)
  t568 = extract<39:32>(v5416)
  t569 = extract<31:24>(v5416)
  t570 = extract<23:16>(v5416)
  t571 = extract<15:8>(v5416)
  t572 = (v5382 ^ 0xa8572c38)
  t573 = (0x3ffe000 & extract<31:0>(v5408))
  t574 = (0x1fff & extract<31:0>(v5408))
  t575 = extract<31:24>(v5455)
  t576 = extract<23:16>(v5455)
  t577 = extract<15:8>(v5455)
  t578 = extract<7:0>(v5455)
  t579 = (v5445 >> 0xd)
  t580 = extract<31:24>(v5506)
  t581 = extract<23:16>(v5506)
  t582 = extract<15:8>(v5506)
  t583 = extract<7:0>(v5506)
  t584 = (v5435 + 0xe5028c1d)
  t585 = extract<31:0>((v5547 + v5542))
  t586 = (v5546 & 0x91)
  t587 = (v5560 + v5560)
  t588 = (v5557 - v5568)
  t589 = extract<31:24>(v5588)
  t590 = extract<23:16>(v5588)
  t591 = extract<15:8>(v5588)
  t592 = (v5588 & 0x7fff)
  t593 = (v5546 & 0x7fff)
  t594 = extract<31:24>(v5634)
  t595 = extract<23:16>(v5634)
  t596 = extract<15:8>(v5634)
  t597 = (v5557 & 0x7fff)
  t598 = (v5579 & 0x7fff)
  t599 = (v5588 >> 0xf)
  t600 = extract<63:56>(v5675)
  t601 = extract<55:48>(v5675)
  t602 = extract<47:40>(v5675)
  t603 = extract<39:32>(v5675)
  t604 = extract<31:24>(v5674)
  t605 = extract<23:16>(v5674)
  t606 = extract<15:8>(v5674)
  t607 = (v5674 & 0x7fff)
  t608 = extract<31:24>(v5697)
  t609 = extract<23:16>(v5697)
  t610 = extract<15:8>(v5697)
  t611 = (extract<15:0>(v5634) - extract<15:0>(v5649))
  t612 = (v5674 + extract<31:0>(v5744))
  t613 = (v5895 & 0x7fff)
  t614 = (extract<15:0>(v5657) - extract<15:0>(v5649))
  t615 = (v5634 >> 0xe)
  t616 = extract<63:56>(v5952)
  t617 = extract<55:48>(v5952)
  t618 = extract<47:40>(v5952)
  t619 = extract<39:32>(v5952)
  t620 = extract<31:0>((v5945 + (v5952 * 0x2)))
  t621 = extract<31:0>(v5931)
  t622 = (v5895 - v5993)
  t623 = (0x7fff & v6002)
  t624 = extract<31:24>(v6011)
  t625 = extract<23:16>(v6011)
  t626 = extract<15:8>(v6011)
  t627 = (v6002 << 0xf)
  t628 = (v6026 | v5657)
  t629 = (v5588 >> 0x1e)
  t630 = extract<31:0>(v5744)
  t631 = (v6068 & 0x7fff)
  t632 = (extract<15:0>(v5985) - extract<15:0>(v5908))
  t633 = (v5985 >> 0xe)
  t634 = extract<31:0>(v6137)
  t635 = extract<63:56>(v6168)
  t636 = extract<55:48>(v6168)
  t637 = extract<47:40>(v6168)
  t638 = extract<39:32>(v6168)
  t639 = (v6167 + v6167)
  t640 = (extract<15:0>(v6011) - extract<15:0>(v5908))
  t641 = (v5993 & 0x7fff)
  t642 = ((extract<7:0>(v6053) + ((((~(v6095) & ~(v6099)) == 1) ? 0x1 : 0x0) | ((((~(v5738) & ~(v5742)) == 1) ? 0x1 : 0x0) & ((v6082 == 1) ? 0x1 : 0x0)))) - (((((~(v5925) & ~(v5929)) == 1) ? 0x1 : 0x0) & ((v6226 == 1) ? 0x1 : 0x0)) | (((~(v6213) & ~(v6217)) == 1) ? 0x1 : 0x0)))
  t643 = zext<?>(v6284)
  t644 = (v6285 << 0x1e)
  t645 = (v6034 & 0x3fffffff)
  t646 = (v6298 | v6288)
  t647 = extract<31:24>(v6306)
  t648 = extract<23:16>(v6306)
  t649 = extract<15:8>(v6306)
  t650 = extract<63:56>(v6498)
  t651 = extract<55:48>(v6498)
  t652 = extract<47:40>(v6498)
  t653 = extract<39:32>(v6498)
  t654 = extract<31:24>(v6498)
  t655 = extract<23:16>(v6498)
  t656 = extract<15:8>(v6498)
  t657 = extract<7:0>(v6306)
  t658 = (v5217 & 0x1)
  t659 = extract<63:56>(v8327)
  t660 = extract<55:48>(v8327)
  t661 = extract<47:40>(v8327)
  t662 = extract<39:32>(v8327)
  t663 = extract<31:24>(v8326)
  t664 = extract<23:16>(v8326)
  t665 = extract<15:8>(v8326)
  t666 = (extract<31:0>(v8415) & 0x1)
  t667 = extract<63:56>(v8478)
  t668 = extract<55:48>(v8478)
  t669 = extract<47:40>(v8478)
  t670 = extract<39:32>(v8478)
  t671 = extract<31:24>(v8478)
  t672 = extract<23:16>(v8478)
  t673 = extract<15:8>(v8478)
  t674 = extract<63:56>(v8425)
  t675 = extract<55:48>(v8425)
  t676 = extract<47:40>(v8425)
  t677 = extract<39:32>(v8425)
  t678 = extract<31:24>(v8417)
  t679 = extract<23:16>(v8417)
  t680 = extract<15:8>(v8417)
  t681 = extract<63:56>(v8708)
  t682 = extract<55:48>(v8708)
  t683 = extract<47:40>(v8708)
  t684 = extract<39:32>(v8708)
  t685 = extract<31:24>(v8708)
  t686 = extract<23:16>(v8708)
  t687 = extract<15:8>(v8708)
  t688 = extract<31:0>(v8904)
  t689 = (v8906 & 0x3ffffff)
  t690 = (v8919 & 0xa30d61)
  t691 = (v8922 + v8922)
  t692 = extract<31:0>((0x2a30d61 + v8904))
  t693 = (v8939 & 0x3ffffff)
  t694 = -(v8930)
  t695 = extract<31:0>((v8904 + v8951))
  t696 = (v8959 + 0x2a30d61)
  t697 = (v8962 & 0x3ffffff)
  t698 = extract<31:0>(v8981)
  t699 = (v8988 & 0x3ffffff)
  t700 = (extract<31:0>(v9003) & 0x1704eb7)
  t701 = (v8971 - v8942)
  t702 = (v8942 - v8911)
  t703 = ((extract<31:0>(v8981) + 0xb8275b) + zext<?>(v9054))
  t704 = (v9060 - v9010)
  t705 = (v9071 - extract<31:0>(v9033))
  t706 = (v9080 & 0x3ffffff)
  t707 = (v9060 & 0x3ffffff)
  t708 = (extract<31:0>(v9130) & 0xcac)
  t709 = (v9010 + extract<31:0>(v9033))
  t710 = -(v9145)
  t711 = (v9154 & 0x3ffffff)
  t712 = (extract<31:0>(v9177) & extract<31:0>(v9033))
  t713 = (v9105 - v9113)
  t714 = (extract<31:0>(v9202) | v9179)
  t715 = (v9204 | v9137)
  t716 = (v9113 - v8991)
  t717 = extract<63:56>(v9230)
  t718 = extract<55:48>(v9230)
  t719 = extract<47:40>(v9230)
  t720 = extract<39:32>(v9230)
  t721 = extract<31:24>(v9230)
  t722 = extract<23:16>(v9230)
  t723 = extract<15:8>(v9230)
  t724 = extract<63:56>(v8896)
  t725 = extract<55:48>(v8896)
  t726 = extract<47:40>(v8896)
  t727 = extract<39:32>(v8896)
  t728 = extract<31:24>(v8896)
  t729 = extract<23:16>(v8896)
  t730 = extract<15:8>(v8896)
  t731 = (extract<31:0>(v9254) - v9212)
  t732 = (v9262 + 0x656)
  t733 = extract<63:56>(v9296)
  t734 = extract<55:48>(v9296)
  t735 = extract<47:40>(v9296)
  t736 = extract<39:32>(v9296)
  t737 = extract<31:24>(v9296)
  t738 = extract<23:16>(v9296)
  t739 = extract<15:8>(v9296)
  t740 = extract<63:56>(v9316)
  t741 = extract<55:48>(v9316)
  t742 = extract<47:40>(v9316)
  t743 = extract<39:32>(v9316)
  t744 = extract<31:24>(v9316)
  t745 = extract<23:16>(v9316)
  t746 = extract<15:8>(v9316)
  t747 = extract<63:56>(v9405)
  t748 = extract<55:48>(v9405)
  t749 = extract<47:40>(v9405)
  t750 = extract<39:32>(v9405)
  t751 = extract<31:24>(v9405)
  t752 = extract<23:16>(v9405)
  t753 = extract<15:8>(v9405)
  t754 = extract<63:56>(v9438)
  t755 = extract<55:48>(v9438)
  t756 = extract<47:40>(v9438)
  t757 = extract<39:32>(v9438)
  t758 = extract<31:24>(v9438)
  t759 = extract<23:16>(v9438)
  t760 = extract<15:8>(v9438)
  t761 = extract<63:56>(v9469)
  t762 = extract<55:48>(v9469)
  t763 = extract<47:40>(v9469)
  t764 = extract<39:32>(v9469)
  t765 = extract<31:24>(v9469)
  t766 = extract<23:16>(v9469)
  t767 = extract<15:8>(v9469)
  t768 = (v5674 << 0xf)
  t769 = (v9496 + v5634)
  t770 = (v9504 & 0x3fffffff)
  t771 = zext<?>(v6178)
  t772 = (v9523 << 0x1e)
  t773 = (v9515 | v9526)
  t774 = extract<63:56>(v9622)
  t775 = extract<55:48>(v9622)
  t776 = extract<47:40>(v9622)
  t777 = extract<39:32>(v9622)
  t778 = extract<31:24>(v9622)
  t779 = extract<23:16>(v9622)
  t780 = extract<15:8>(v9622)
  t781 = extract<63:56>(v9813)
  t782 = extract<55:48>(v9813)
  t783 = extract<47:40>(v9813)
  t784 = extract<39:32>(v9813)
  t785 = extract<31:24>(v9813)
  t786 = extract<23:16>(v9813)
  t787 = extract<15:8>(v9813)
  t788 = extract<63:56>(v9885)
  t789 = extract<55:48>(v9885)
  t790 = extract<47:40>(v9885)
  t791 = extract<39:32>(v9885)
  t792 = extract<31:24>(v9885)
  t793 = extract<23:16>(v9885)
  t794 = extract<15:8>(v9885)
  t795 = extract<63:56>(v9940)
  t796 = extract<55:48>(v9940)
  t797 = extract<47:40>(v9940)
  t798 = extract<39:32>(v9940)
  t799 = extract<31:24>(v9940)
  t800 = extract<23:16>(v9940)
  t801 = extract<15:8>(v9940)
  t802 = extract<63:56>(v9959)
  t803 = extract<55:48>(v9959)
  t804 = extract<47:40>(v9959)
  t805 = extract<39:32>(v9959)
  t806 = extract<31:24>(v9959)
  t807 = extract<23:16>(v9959)
  t808 = extract<15:8>(v9959)
  t809 = extract<31:0>(v9683)
  t810 = (v10042 - 0xaa9af71f)
  t811 = (v10045 * v8417)
  t812 = (extract<31:0>(v10059) - 0x45297327)
  t813 = (v10066 * v8417)
  t814 = extract<63:56>(v10076)
  t815 = extract<55:48>(v10076)
  t816 = extract<47:40>(v10076)
  t817 = extract<39:32>(v10076)
  t818 = extract<31:24>(v10075)
  t819 = extract<23:16>(v10075)
  t820 = extract<15:8>(v10075)
  t821 = extract<63:56>(v10152)
  t822 = extract<55:48>(v10152)
  t823 = extract<47:40>(v10152)
  t824 = extract<39:32>(v10152)
  t825 = extract<31:24>(v10152)
  t826 = extract<23:16>(v10152)
  t827 = extract<15:8>(v10152)
  t828 = extract<63:56>(v10173)
  t829 = extract<55:48>(v10173)
  t830 = extract<47:40>(v10173)
  t831 = extract<39:32>(v10173)
  t832 = extract<31:24>(v10173)
  t833 = extract<23:16>(v10173)
  t834 = extract<15:8>(v10173)
  t835 = extract<63:56>(v10202)
  t836 = extract<55:48>(v10202)
  t837 = extract<47:40>(v10202)
  t838 = extract<39:32>(v10202)
  t839 = extract<31:24>(v10202)
  t840 = extract<23:16>(v10202)
  t841 = extract<15:8>(v10202)
  t842 = extract<63:56>(v10273)
  t843 = extract<55:48>(v10273)
  t844 = extract<47:40>(v10273)
  t845 = extract<39:32>(v10273)
  t846 = extract<31:24>(v10273)
  t847 = extract<23:16>(v10273)
  t848 = extract<15:8>(v10273)
  t849 = extract<63:56>(v10388)
  t850 = extract<55:48>(v10388)
  t851 = extract<47:40>(v10388)
  t852 = extract<39:32>(v10388)
  t853 = extract<31:24>(v10388)
  t854 = extract<23:16>(v10388)
  t855 = extract<15:8>(v10388)
  t856 = extract<63:56>(v10465)
  t857 = extract<55:48>(v10465)
  t858 = extract<47:40>(v10465)
  t859 = extract<39:32>(v10465)
  t860 = extract<31:24>(v10465)
  t861 = extract<23:16>(v10465)
  t862 = extract<15:8>(v10465)
  t863 = (0xfb1cdcd8 - v10075)
  t864 = (0x85908ea5 - v10075)
  t865 = (0xaa9af71f + v10054)
  t866 = (0x457a072f - v10054)
  t867 = (v10660 + 0xd0504704)
  t868 = extract<31:24>(v10651)
  t869 = extract<23:16>(v10651)
  t870 = extract<15:8>(v10651)
  t871 = extract<31:0>((v9779 + v10583))
  t872 = extract<31:24>((v9779 + v10583))
  t873 = extract<23:16>((v9779 + v10583))
  t874 = extract<15:8>((v9779 + v10583))
  t875 = extract<7:0>((v9779 + v10583))
  t876 = extract<7:0>(v10890)
  t877 = (0x2 * extract<7:0>(v10890))
  t878 = (0x3 * extract<7:0>(v10890))
  t879 = (0x4 * extract<7:0>(v10890))
  t880 = (0x5 * extract<7:0>(v10890))
  t881 = (0x6 * extract<7:0>(v10890))
  t882 = (0x7 * extract<7:0>(v10890))
  t883 = (0x8 * extract<7:0>(v10890))
  t884 = (0x9 * extract<7:0>(v10890))
  t885 = (0xa * extract<7:0>(v10890))
  t886 = (0xb * extract<7:0>(v10890))
  t887 = (0xc * extract<7:0>(v10890))
  t888 = (0xd * extract<7:0>(v10890))
  t889 = (0xe * extract<7:0>(v10890))
  t890 = (0xf * extract<7:0>(v10890))
  t891 = (0x10 * extract<7:0>(v10890))
  t892 = (0x11 * extract<7:0>(v10890))
  t893 = (0x12 * extract<7:0>(v10890))
  t894 = (0x13 * extract<7:0>(v10890))
  t895 = (0x14 * extract<7:0>(v10890))
  t896 = (0x15 * extract<7:0>(v10890))
  t897 = (0x16 * extract<7:0>(v10890))
  t898 = (0x17 * extract<7:0>(v10890))
  t899 = (0x18 * extract<7:0>(v10890))
  t900 = (0x19 * extract<7:0>(v10890))
  t901 = (0x1a * extract<7:0>(v10890))
  t902 = (0x1b * extract<7:0>(v10890))
  t903 = (0x1c * extract<7:0>(v10890))
  t904 = (0x1d * extract<7:0>(v10890))
  t905 = (0x1e * extract<7:0>(v10890))
  t906 = (0x1f * extract<7:0>(v10890))
  t907 = (0x20 * extract<7:0>(v10890))
  t908 = (0x21 * extract<7:0>(v10890))
  t909 = (0x22 * extract<7:0>(v10890))
  t910 = (0x23 * extract<7:0>(v10890))
  t911 = (0x24 * extract<7:0>(v10890))
  t912 = (0x25 * extract<7:0>(v10890))
  t913 = (0x26 * extract<7:0>(v10890))
  t914 = (0x27 * extract<7:0>(v10890))
  t915 = (0x28 * extract<7:0>(v10890))
  t916 = (0x29 * extract<7:0>(v10890))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140228965: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a50933: mov rbp, rsp
    rbp = v2770;

    // 0x141a5093d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141a50945: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a509ac: imul rdx, rax
    rdx = v2907;

    // 0x141a509c3: mov rdi, rsi
    rdi = v2936;

    // 0x141a509c6: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x141a509f6: mov r15, rdi
    r15 = v2938;

    // 0x141a509ff: add r9, rsi
    r9 = v3002;

    // 0x141a50a26: mov rdi, r10
    rdi = v2940;

    // 0x141a50a29: xor rdi, rsi
    rdi = t1;

    // 0x141a50a2c: imul rdi, rsi
    rdi = t2;

    // 0x141a50a30: mov rcx, rdi
    rcx = v3070;

    // 0x141a50a33: shr rcx, 0x3c
    rcx = t3;

    // 0x141a50a37: mov r8, rdi
    r8 = v3070;

    // 0x141a50a3a: shr r8, 0x20
    r8 = t4;

    // 0x141a50a3e: shr r8, cl
    r8 = t5;

    // 0x141a50a41: xor r8, rdi
    r8 = t6;

    // 0x141a50a44: mov rax, r8
    rax = v3099;

    // 0x141a50a51: mov r8, r10
    r8 = v2940;

    // 0x141a50a54: xor r8, rdi
    r8 = t7;

    // 0x141a50a57: imul r8, rdi
    r8 = t8;

    // 0x141a50a5b: mov rcx, r8
    rcx = v3119;

    // 0x141a50a5e: shr rcx, 0x3c
    rcx = t9;

    // 0x141a50a62: mov r9, r8
    r9 = v3119;

    // 0x141a50a65: shr r9, 0x20
    r9 = t10;

    // 0x141a50a69: shr r9, cl
    r9 = t11;

    // 0x141a50a6c: imul rax, rsi
    rax = t12;

    // 0x141a50a70: xor r9, r8
    r9 = t13;

    // 0x141a50a73: imul r9, rdi
    r9 = t14;

    // 0x141a50a77: xor r9, rax
    r9 = t15;

    // 0x141a50a87: xor rcx, r9
    rcx = t16;

    // 0x141a50a91: setne r13b
    r13 = t17;

    // 0x141a50aa3: mov rdi, r10
    rdi = v2940;

    // 0x141a50aa6: xor rdi, rsi
    rdi = t18;

    // 0x141a50aa9: imul rdi, rsi
    rdi = t19;

    // 0x141a50aad: mov rcx, rdi
    rcx = v3221;

    // 0x141a50ab0: shr rcx, 0x3c
    rcx = t20;

    // 0x141a50ab4: mov r8, rdi
    r8 = v3221;

    // 0x141a50ab7: shr r8, 0x20
    r8 = t21;

    // 0x141a50abb: shr r8, cl
    r8 = t22;

    // 0x141a50abe: xor r8, rdi
    r8 = t23;

    // 0x141a50ac1: imul r8, rsi
    r8 = t24;

    // 0x141a50ac5: xor r8, rax
    r8 = t25;

    // 0x141a50adb: xor rcx, r8
    rcx = t26;

    // 0x141a50ae5: setne sil
    rsi = t27;

    // 0x141a50af3: mov r8, r10
    r8 = v2940;

    // 0x141a50af6: xor r8, rdi
    r8 = t28;

    // 0x141a50af9: imul r8, rdi
    r8 = t29;

    // 0x141a50afd: mov rcx, r8
    rcx = v3319;

    // 0x141a50b00: shr rcx, 0x3c
    rcx = t30;

    // 0x141a50b04: mov r9, r8
    r9 = v3319;

    // 0x141a50b07: shr r9, 0x20
    r9 = t31;

    // 0x141a50b0b: shr r9, cl
    r9 = t32;

    // 0x141a50b0e: xor r9, r8
    r9 = t33;

    // 0x141a50b11: imul r9, rdi
    r9 = t34;

    // 0x141a50b15: xor r9, rax
    r9 = t35;

    // 0x141a50b24: xor rax, r9
    rax = t36;

    // 0x141a50b2e: setne dil
    rdi = t37;

    // 0x141a50b32: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141a50b44: mov r10, r12
    r10 = v3395;

    // 0x141a50b47: xor r10, r8
    r10 = v3397;

    // 0x141a50b4e: mov rcx, r10
    rcx = v3408;

    // 0x141a50b55: mov r9, r10
    r9 = v3408;

    // 0x141a50b70: mov r10, r12
    r10 = v3395;

    // 0x141a50b73: xor r10, r8
    r10 = v3448;

    // 0x141a50b7a: mov rcx, r10
    rcx = v3459;

    // 0x141a50b81: mov rax, r10
    rax = v3459;

    // 0x141a50bc0: mov r10, r12
    r10 = v3395;

    // 0x141a50bc3: xor r10, r9
    r10 = v3545;

    // 0x141a50bca: mov rcx, r10
    rcx = v3556;

    // 0x141a50bd1: mov r11, r10
    r11 = v3556;

    // 0x141a50c0a: mov r11, r12
    r11 = v3395;

    // 0x141a50c11: xor r11, r10
    r11 = v3633;

    // 0x141a50c18: mov rcx, r11
    rcx = v3655;

    // 0x141a50c1f: mov r14, r11
    r14 = v3655;

    // 0x141a50c58: or rsi, rdi
    rsi = t38;

    // 0x141a50c5b: or r13, rsi
    r13 = t39;

    // 0x141a50c5e: or r13, rdx
    r13 = v3755;

    // 0x141a50c6b: mov rax, rcx
    rax = v3730;

    // 0x141a50c6e: or rax, rdx
    rax = v3769;

    // 0x141a50c78: or r13, rax
    r13 = v3762;

    // 0x141a50c8c: imul rcx, r13
    rcx = t40;

    // 0x141a50c9a: add rdx, rcx
    rdx = t41;

    // 0x141a50c9d: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x141a50ca4: imul rdx, qword ptr [rax + 0x48]
    rdx = t42;

    // 0x141a50cba: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141a50cc1: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x141a50cd2: imul rax, rsi
    rax = t43;

    // 0x141a50d01: imul rdx, rsi
    rdx = t44;

    // 0x141a50d05: add rdx, qword ptr [rbp - 0x68]
    rdx = t45;

    // 0x141a50d09: sub rdx, rcx
    rdx = t46;

    // 0x141a50d16: add rsi, rdx
    rsi = t47;

    // 0x141a50d19: mov r11, rsi
    r11 = v3948;

    // 0x141a50d26: mov r13, qword ptr [rbp - 0x38]
    r13 = v2792;

    // 0x141a50d88: mov r9, qword ptr [rbp - 0x98]
    r9 = v2822;

    // 0x141a50d8f: or r9, rax
    r9 = v3911;

    // 0x141a50d96: imul r11, r9
    r11 = v3956;

    // 0x141a50f3b: mov r9, qword ptr [rbp - 0x60]
    r9 = v3868;

    // 0x141a50f3f: mov r8, r9
    r8 = v4743;

    // 0x141a50f42: xor r8, rsi
    r8 = t48;

    // 0x141a50f45: imul r8, rsi
    r8 = t49;

    // 0x141a50f49: mov rcx, r8
    rcx = v4754;

    // 0x141a50f4c: shr rcx, 0x3c
    rcx = t50;

    // 0x141a50f50: mov rax, r8
    rax = v4754;

    // 0x141a50f53: shr rax, 0x20
    rax = t51;

    // 0x141a50f57: shr rax, cl
    rax = t52;

    // 0x141a50f5a: xor rax, r8
    rax = t53;

    // 0x141a50f67: mov r10, r9
    r10 = v4743;

    // 0x141a50f6a: xor r10, r8
    r10 = t54;

    // 0x141a50f6d: imul r10, r8
    r10 = t55;

    // 0x141a50f71: mov rcx, r10
    rcx = v4801;

    // 0x141a50f74: shr rcx, 0x3c
    rcx = t56;

    // 0x141a50f78: mov rbx, r10
    rbx = v4801;

    // 0x141a50f7b: shr rbx, 0x20
    rbx = t57;

    // 0x141a50f7f: shr rbx, cl
    rbx = t58;

    // 0x141a50f82: imul rax, rsi
    rax = t59;

    // 0x141a50f86: xor rbx, r10
    rbx = t60;

    // 0x141a50f89: imul rbx, r8
    rbx = t61;

    // 0x141a50f8d: xor rbx, rax
    rbx = t62;

    // 0x141a50f90: mov r14, rax
    r14 = v4830;

    // 0x141a50f9f: xor r8, rbx
    r8 = t63;

    // 0x141a50fa2: setne al
    rax = t64;

    // 0x141a50fb6: mov r10, r9
    r10 = v4743;

    // 0x141a50fb9: xor r10, rsi
    r10 = t65;

    // 0x141a50fbc: imul r10, rsi
    r10 = t66;

    // 0x141a50fc0: mov rcx, r10
    rcx = v4894;

    // 0x141a50fc3: shr rcx, 0x3c
    rcx = t67;

    // 0x141a50fc7: mov rbx, r10
    rbx = v4894;

    // 0x141a50fca: shr rbx, 0x20
    rbx = t68;

    // 0x141a50fce: shr rbx, cl
    rbx = t69;

    // 0x141a50fd1: xor rbx, r10
    rbx = t70;

    // 0x141a50fd4: imul rbx, rsi
    rbx = t71;

    // 0x141a50fd8: xor rbx, r14
    rbx = t72;

    // 0x141a50fee: xor rcx, rbx
    rcx = t73;

    // 0x141a50ff1: setne al
    rax = t74;

    // 0x141a50ffd: or rcx, r8
    rcx = t75;

    // 0x141a51000: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141a51007: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141a51012: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141a5101d: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141a51028: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141a51036: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141a51044: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x141a51052: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x141a5106a: mov rax, qword ptr [rbp - 0x18]
    rax = v3010;

    // 0x141a51076: sete sil
    rsi = t76;

    // 0x141a51084: mov rbx, r9
    rbx = v4743;

    // 0x141a51087: mov r8, r9
    r8 = v4743;

    // 0x141a5108a: xor r8, rax
    r8 = t77;

    // 0x141a5108d: imul r8, rax
    r8 = t78;

    // 0x141a51091: mov rcx, r8
    rcx = v5120;

    // 0x141a51094: shr rcx, 0x3c
    rcx = t79;

    // 0x141a51098: mov r10, r8
    r10 = v5120;

    // 0x141a5109b: shr r10, 0x20
    r10 = t80;

    // 0x141a5109f: shr r10, cl
    r10 = t81;

    // 0x141a510a2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3970;

    // 0x141a510a9: add rcx, r9
    rcx = t82;

    // 0x141a510ac: mov r9, qword ptr [rbp - 0x10]
    r9 = v4108;

    // 0x141a510b4: xor r10, r8
    r10 = t83;

    // 0x141a510b7: imul r10, rax
    r10 = t84;

    // 0x141a510bb: xor r10, r14
    r10 = t85;

    // 0x141a510cd: setne cl
    rcx = t86;

    // 0x141a510dc: sete al
    rax = t87;

    // 0x141a510df: and eax, esi
    rax = t88;

    // 0x141a510e5: imul rdx, rax
    rdx = t89;

    // 0x141a510f0: mov r14, rdi
    r14 = v4641;

    // 0x141a510f6: sub rax, rdx
    rax = t90;

    // 0x141a510f9: imul rax, qword ptr [rbp - 0x40]
    rax = v5252;

    // 0x141a510fe: mov r10, rax
    r10 = v5260;

    // 0x141a51112: mov r8, rbx
    r8 = v5109;

    // 0x141a51115: mov rdi, rbx
    rdi = v5109;

    // 0x141a51118: xor rdi, rsi
    rdi = t91;

    // 0x141a5111b: imul rdi, rsi
    rdi = t92;

    // 0x141a5111f: mov rcx, rdi
    rcx = v5290;

    // 0x141a51122: shr rcx, 0x3c
    rcx = t93;

    // 0x141a51126: mov rax, rdi
    rax = v5290;

    // 0x141a51129: shr rax, 0x20
    rax = t94;

    // 0x141a5112d: shr rax, cl
    rax = t95;

    // 0x141a5113a: xor r8, r11
    r8 = t96;

    // 0x141a5113d: imul r8, r11
    r8 = t97;

    // 0x141a51141: mov rcx, r8
    rcx = v5328;

    // 0x141a51144: shr rcx, 0x3c
    rcx = t98;

    // 0x141a51148: mov r9, r8
    r9 = v5328;

    // 0x141a5114b: shr r9, 0x20
    r9 = t99;

    // 0x141a5114f: shr r9, cl
    r9 = t100;

    // 0x141a51152: xor rax, rdi
    rax = t101;

    // 0x141a51155: imul rax, rsi
    rax = t102;

    // 0x141a51159: xor r9, r8
    r9 = t103;

    // 0x141a5115c: imul r9, r11
    r9 = t104;

    // 0x141a51160: mov edi, r9d
    rdi = t105;

    // 0x141a51163: xor edi, eax
    rdi = t106;

    // 0x141a51165: xor r9, rax
    r9 = t107;

    // 0x141a51172: xor rcx, r9
    rcx = t108;

    // 0x141a5117f: add rax, rcx
    rax = t109;

    // 0x141a51182: add rdx, r14
    rdx = t110;

    // 0x141a5118c: xor edi, 0xa8572c38
    rdi = t111;

    // 0x141a51197: and esi, eax
    rsi = t112;

    // 0x141a5119e: and ecx, eax
    rcx = t113;

    // 0x141a511a6: mov ebx, ecx
    rbx = t113;

    // 0x141a511c4: shr esi, 0xd
    rsi = t114;

    // 0x141a511df: lea r11d, [rdi + r8]
    r11 = t111;

    // 0x141a511e3: add r11d, 0xe5028c1d
    r11 = t115;

    // 0x141a511ea: mov edx, r11d
    rdx = t115;

    // 0x141a511ed: lea r13d, [r11 + r12]
    r13 = t116;

    // 0x141a511f1: and r11d, r12d
    r11 = t117;

    // 0x141a511f4: add r11d, r11d
    r11 = t118;

    // 0x141a511f7: mov r10d, r13d
    r10 = t116;

    // 0x141a511fa: sub r13d, r11d
    r13 = t119;

    // 0x141a511fd: add edi, 0xe5028c1d
    rdi = t120;

    // 0x141a51203: mov r15d, edi
    r15 = t120;

    // 0x141a5120f: and r15d, r14d
    r15 = t121;

    // 0x141a51221: and edx, r14d
    rdx = t122;

    // 0x141a51227: and r10d, r14d
    r10 = t123;

    // 0x141a5122a: and r13d, r14d
    r13 = t124;

    // 0x141a51234: shr edi, 0xf
    rdi = t125;

    // 0x141a5123b: mov r14d, edi
    r14 = t125;

    // 0x141a51243: and r14d, edi
    r14 = t126;

    // 0x141a5125c: seta r15b
    r15 = t127;

    // 0x141a51260: mov edi, dword ptr [rbp - 0x10c]
    rdi = t114;

    // 0x141a5126a: mov edx, dword ptr [rbp - 0x110]
    rdx = t113;

    // 0x141a51277: shr rax, 0x1a
    rax = t128;

    // 0x141a512aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5675;

    // 0x141a512ae: add ecx, r8d
    rcx = t125;

    // 0x141a512b1: lea r9d, [rcx + r11]
    r9 = t125;

    // 0x141a512b5: mov rdi, rcx
    rdi = v5875;

    // 0x141a512b8: add r9d, eax
    r9 = t125;

    // 0x141a512bb: add r9d, r15d
    r9 = t129;

    // 0x141a512be: mov r14d, r9d
    r14 = t129;

    // 0x141a512c6: and r14d, ecx
    r14 = t130;

    // 0x141a512cf: seta bl
    rbx = t131;

    // 0x141a512d8: mov esi, dword ptr [rbp - 0x40]
    rsi = t122;

    // 0x141a512db: shr esi, 0xe
    rsi = t132;

    // 0x141a512de: add edi, eax
    rdi = t125;

    // 0x141a512e4: lea esi, [rsi + rdi*2]
    rsi = t133;

    // 0x141a512e9: mov ecx, edi
    rcx = t125;

    // 0x141a512f0: and ecx, edi
    rcx = t134;

    // 0x141a512f2: add esi, ebx
    rsi = t135;

    // 0x141a512f4: sub r9d, esi
    r9 = t136;

    // 0x141a512f7: and edi, r9d
    rdi = t137;

    // 0x141a512fd: shl r9d, 0xf
    r9 = t138;

    // 0x141a51301: or r9d, r13d
    r9 = t139;

    // 0x141a5130a: mov r13d, dword ptr [rbp - 0x50]
    r13 = t120;

    // 0x141a5130e: shr r13d, 0x1e
    r13 = t140;

    // 0x141a51315: add r11d, r15d
    r11 = t141;

    // 0x141a5131f: sete r10b
    r10 = t142;

    // 0x141a51323: and r15b, r10b
    r15 = t143;

    // 0x141a5132a: seta r11b
    r11 = t144;

    // 0x141a5132e: or r11b, r15b
    r11 = t145;

    // 0x141a51335: seta r10b
    r10 = t146;

    // 0x141a51344: add dl, r13b
    rdx = t147;

    // 0x141a5134d: shr ecx, 0xe
    rcx = t148;

    // 0x141a51350: lea eax, [rdx + r8]
    rax = t149;

    // 0x141a5135b: add eax, eax
    rax = t150;

    // 0x141a5135d: or cl, al
    rcx = t151;

    // 0x141a51363: and cl, r12b
    rcx = t152;

    // 0x141a5136b: seta al
    rax = t153;

    // 0x141a51374: sete sil
    rsi = t154;

    // 0x141a51378: and bl, sil
    rbx = t155;

    // 0x141a5137b: or bl, al
    rbx = t156;

    // 0x141a5137d: add bl, cl
    rbx = t156;

    // 0x141a5137f: add dl, dil
    rdx = t147;

    // 0x141a51382: add dl, r8b
    rdx = t147;

    // 0x141a51385: add dl, r11b
    rdx = t157;

    // 0x141a51388: sub dl, bl
    rdx = t158;

    // 0x141a5138a: movzx eax, dl
    rax = t159;

    // 0x141a5138d: shl eax, 0x1e
    rax = t160;

    // 0x141a51395: and r9d, ecx
    r9 = t161;

    // 0x141a51398: or r9d, eax
    r9 = t162;

    // 0x141a513a9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2794;

    // 0x141a513d1: imul rcx, qword ptr [rbp - 0x10]
    rcx = t163;

    // 0x141a513ed: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x141a513f4: add r8, rcx
    r8 = t164;

    // 0x141a513f7: mov r13, qword ptr [rbp - 0x70]
    r13 = v2852;

    // 0x141a513fb: imul r8, r13
    r8 = v6393;

    // 0x141a5140f: sub rcx, r8
    rcx = t165;

    // 0x141a5141c: add rdx, rcx
    rdx = t166;

    // 0x141a51426: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6434;

    // 0x141a5142b: sub rax, rdx
    rax = t167;

    // 0x141a5142e: sub rax, r8
    rax = t168;

    // 0x141a51431: add rdi, r8
    rdi = t169;

    // 0x141a51434: add rdi, rdx
    rdi = t170;

    // 0x141a5143f: add rdi, rax
    rdi = v6486;

    // 0x141a5144e: mov r12, qword ptr [rbp - 0x78]
    r12 = v3395;

    // 0x141a51452: mov rcx, r12
    rcx = v6519;

    // 0x141a51458: mov r11, r12
    r11 = v6519;

    // 0x141a51470: mov rcx, r9
    rcx = v6550;

    // 0x141a5147e: mov rax, rdx
    rax = v6563;

    // 0x141a51485: add rax, rsi
    rax = v6546;

    // 0x141a51488: mov rdi, rax
    rdi = v6576;

    // 0x141a5148b: add rax, rcx
    rax = v6556;

    // 0x141a51498: mov r10, rax
    r10 = v6586;

    // 0x141a5149e: add r10, r10
    r10 = v6598;

    // 0x141a514a1: add rcx, rax
    rcx = v6594;

    // 0x141a514a4: mov r8, rcx
    r8 = v6613;

    // 0x141a514a7: sub rcx, r10
    rcx = v6613;

    // 0x141a514b4: mov r10, rax
    r10 = v6586;

    // 0x141a514ed: mov r11, r12
    r11 = v6519;

    // 0x141a51508: mov r11, r14
    r11 = v6665;

    // 0x141a51573: mov rax, r12
    rax = v6519;

    // 0x141a51576: mov rsi, r12
    rsi = v6519;

    // 0x141a5158a: mov rcx, r8
    rcx = v6945;

    // 0x141a51598: mov r9, rdx
    r9 = v6958;

    // 0x141a515aa: add r9, r10
    r9 = v6971;

    // 0x141a515ad: mov r12, r9
    r12 = v6986;

    // 0x141a515b0: add r9, rcx
    r9 = v6951;

    // 0x141a515b3: imul rdi, r13
    rdi = v6910;

    // 0x141a515cb: mov r11, r9
    r11 = v6996;

    // 0x141a515fb: mov r15, r11
    r15 = v7038;

    // 0x141a5168d: mov rax, qword ptr [rbp - 0x78]
    rax = v3395;

    // 0x141a516a3: mov rdx, r11
    rdx = v7038;

    // 0x141a51789: mov rdi, rsi
    rdi = v7578;

    // 0x141a5178c: btr rdi, 0x3f
    rdi = v7748;

    // 0x141a51798: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7008;

    // 0x141a5179f: mov r14, qword ptr [rbp - 0x48]
    r14 = v3911;

    // 0x141a517a3: imul rdi, r14
    rdi = v7773;

    // 0x141a517b1: mov r15, qword ptr [rbp - 0x80]
    r15 = v5092;

    // 0x141a517b5: mov r8, r15
    r8 = v7789;

    // 0x141a517b8: xor r8, rdx
    r8 = v7787;

    // 0x141a517bf: mov rcx, r8
    rcx = v7800;

    // 0x141a517c6: mov rax, r8
    rax = v7800;

    // 0x141a517eb: mov r8, r15
    r8 = v7789;

    // 0x141a517ee: xor r8, rdx
    r8 = v7859;

    // 0x141a517f5: mov rcx, r8
    rcx = v7870;

    // 0x141a517fc: mov rsi, r8
    rsi = v7870;

    // 0x141a51809: mov rdi, rsi
    rdi = v7899;

    // 0x141a51816: mov r11, r15
    r11 = v7789;

    // 0x141a51819: xor r11, r9
    r11 = v7908;

    // 0x141a51820: mov rcx, r11
    rcx = v7919;

    // 0x141a51827: mov r8, r11
    r8 = v7919;

    // 0x141a5183f: mov rdx, r15
    rdx = v7789;

    // 0x141a5184c: xor rdx, rsi
    rdx = v7972;

    // 0x141a51853: mov rcx, rdx
    rcx = v7981;

    // 0x141a5185a: mov r9, rdx
    r9 = v7981;

    // 0x141a518ae: mov r9, r15
    r9 = v7789;

    // 0x141a518b1: xor r9, r8
    r9 = v8090;

    // 0x141a518b8: mov rcx, r9
    rcx = v8101;

    // 0x141a518bf: mov r11, r9
    r11 = v8101;

    // 0x141a518f0: mov r9, qword ptr [rbp - 0x60]
    r9 = v3868;

    // 0x141a518f4: xor r9, rax
    r9 = t171;

    // 0x141a518f7: imul r9, rax
    r9 = t172;

    // 0x141a518fb: mov rcx, r9
    rcx = v8178;

    // 0x141a518fe: shr rcx, 0x3c
    rcx = t173;

    // 0x141a51902: mov r8, r9
    r8 = v8178;

    // 0x141a51905: shr r8, 0x20
    r8 = t174;

    // 0x141a51909: shr r8, cl
    r8 = t175;

    // 0x141a5190c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5260;

    // 0x141a51913: mov r11, qword ptr [rbp - 0x148]
    r11 = v5416;

    // 0x141a5191a: mov edi, dword ptr [rbp - 8]
    rdi = t162;

    // 0x141a51927: xor r8, r9
    r8 = t176;

    // 0x141a5192a: imul r8, rax
    r8 = t177;

    // 0x141a5192e: xor r8, qword ptr [rbp - 0x158]
    r8 = t178;

    // 0x141a51939: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141a51940: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2852;

    // 0x141a51951: sub rcx, rdx
    rcx = v8273;

    // 0x141a51954: imul rcx, r15
    rcx = v8275;

    // 0x141a5195c: add rcx, rdx
    rcx = v8283;

    // 0x141a5195f: sub r8, rcx
    r8 = t179;

    // 0x141a5196c: add rax, r8
    rax = t180;

    // 0x141a5196f: mov r10, qword ptr [rbp - 0x10]
    r10 = v5218;

    // 0x141a51973: and r10d, esi
    r10 = t181;

    // 0x141a51976: imul rax, r10
    rax = t182;

    // 0x141a5197e: add rax, rcx
    rax = t183;

    // 0x141a51981: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3288;

    // 0x141a51988: or r8, qword ptr [rbp - 0xf0]
    r8 = t184;

    // 0x141a5198f: mov r11, r14
    r11 = v7781;

    // 0x141a519a2: sub rdx, rax
    rdx = t185;

    // 0x141a519a8: imul rdx, rcx
    rdx = v8379;

    // 0x141a519ac: mov r13, rcx
    r13 = v8387;

    // 0x141a519b3: or r8, qword ptr [rbp - 0xd8]
    r8 = t186;

    // 0x141a519bf: sete cl
    rcx = t187;

    // 0x141a519c2: and ecx, r11d
    rcx = t188;

    // 0x141a519c5: mov rbx, rcx
    rbx = v8418;

    // 0x141a519d2: mov r11, qword ptr [rbp - 0x58]
    r11 = v2940;

    // 0x141a519d6: xor r11, r9
    r11 = t189;

    // 0x141a519d9: imul r11, r9
    r11 = t190;

    // 0x141a519dd: mov rcx, r11
    rcx = v8438;

    // 0x141a519e0: shr rcx, 0x3c
    rcx = t191;

    // 0x141a519e4: mov rsi, r11
    rsi = v8438;

    // 0x141a519e7: shr rsi, 0x20
    rsi = t192;

    // 0x141a519eb: shr rsi, cl
    rsi = t193;

    // 0x141a519ee: xor rsi, r11
    rsi = t194;

    // 0x141a519f1: imul rsi, r9
    rsi = t195;

    // 0x141a519f5: xor rsi, qword ptr [rbp - 0xe8]
    rsi = t196;

    // 0x141a51a00: mov rcx, rsi
    rcx = v8478;

    // 0x141a51a03: sub rcx, rax
    rcx = t197;

    // 0x141a51a06: sub rcx, rdx
    rcx = t198;

    // 0x141a51a13: add r9, rcx
    r9 = t199;

    // 0x141a51a16: imul r9, rbx
    r9 = t200;

    // 0x141a51a1a: mov rsi, rbx
    rsi = v8425;

    // 0x141a51a24: lea r14, [rdx + r9]
    r14 = t201;

    // 0x141a51a28: add r14, rax
    r14 = t202;

    // 0x141a51a35: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3395;

    // 0x141a51a39: xor rbx, r11
    rbx = v8551;

    // 0x141a51a40: mov rcx, rbx
    rcx = v8562;

    // 0x141a51a47: mov r12, rbx
    r12 = v8562;

    // 0x141a51a5b: sub rcx, r14
    rcx = t203;

    // 0x141a51a7b: mov r11, r12
    r11 = v8616;

    // 0x141a51a7e: sub r11, rax
    r11 = t204;

    // 0x141a51a81: sub r11, rdx
    r11 = t205;

    // 0x141a51a84: sub r11, r9
    r11 = t206;

    // 0x141a51a87: sub r11, rcx
    r11 = v8652;

    // 0x141a51a94: add rax, r11
    rax = t207;

    // 0x141a51a97: add r14, qword ptr [rbp - 0xf8]
    r14 = t208;

    // 0x141a51a9e: add r14, rcx
    r14 = v8678;

    // 0x141a51ab3: add r14, rcx
    r14 = t209;

    // 0x141a51ab6: add r14, rax
    r14 = v8700;

    // 0x141a51ac7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5010;

    // 0x141a51ace: imul rcx, rdx
    rcx = t210;

    // 0x141a51ad2: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5092;

    // 0x141a51ad6: sub rdx, rbx
    rdx = v8729;

    // 0x141a51ad9: imul rdx, r15
    rdx = v8737;

    // 0x141a51add: add rbx, rdx
    rbx = v8745;

    // 0x141a51aed: sub r9, rbx
    r9 = t211;

    // 0x141a51afa: add rax, r9
    rax = t212;

    // 0x141a51afd: imul rax, r10
    rax = t213;

    // 0x141a51b01: mov r11, qword ptr [rbp - 0x168]
    r11 = v5075;

    // 0x141a51b08: sub r11, rbx
    r11 = t214;

    // 0x141a51b0b: sub rcx, rbx
    rcx = t215;

    // 0x141a51b0e: lea r9, [rbx + rax]
    r9 = t216;

    // 0x141a51b12: sub r11, rax
    r11 = t217;

    // 0x141a51b15: sub rcx, rax
    rcx = t218;

    // 0x141a51b18: add rax, rdx
    rax = t219;

    // 0x141a51b1b: mov rdx, r11
    rdx = v8808;

    // 0x141a51b1e: imul rdx, r13
    rdx = v8832;

    // 0x141a51b22: add r9, rdx
    r9 = t220;

    // 0x141a51b25: sub rcx, rdx
    rcx = t221;

    // 0x141a51b28: add rax, rdx
    rax = t222;

    // 0x141a51b2b: imul rcx, rsi
    rcx = t223;

    // 0x141a51b2f: add r9, rcx
    r9 = t224;

    // 0x141a51b32: add rax, rcx
    rax = t225;

    // 0x141a51b35: neg rax
    rax = t226;

    // 0x141a51b38: mov r13, qword ptr [rbp - 0x108]
    r13 = v3784;

    // 0x141a51b43: add rax, r9
    rax = v8866;

    // 0x141a51b46: mov r8, qword ptr [rbp - 0x118]
    r8 = v5036;

    // 0x141a51b4d: mov r11d, r8d
    r11 = t227;

    // 0x141a51b55: and r11d, edi
    r11 = t228;

    // 0x141a51b58: mov ecx, r8d
    rcx = t229;

    // 0x141a51b5b: and ecx, 0xa30d61
    rcx = t230;

    // 0x141a51b61: add ecx, ecx
    rcx = t231;

    // 0x141a51b63: lea r14d, [r8 + 0x2a30d61]
    r14 = t232;

    // 0x141a51b6a: and r14d, edi
    r14 = t233;

    // 0x141a51b6d: neg ecx
    rcx = t234;

    // 0x141a51b6f: lea esi, [r8 + rcx]
    rsi = t235;

    // 0x141a51b73: add esi, 0x2a30d61
    rsi = t236;

    // 0x141a51b79: and esi, edi
    rsi = t237;

    // 0x141a51b7b: mov rcx, r8
    rcx = v8904;

    // 0x141a51b7e: shr rcx, 0x1a
    rcx = t238;

    // 0x141a51b82: mov edx, ecx
    rdx = t239;

    // 0x141a51b84: and edx, edi
    rdx = t240;

    // 0x141a51b8c: mov r9, r8
    r9 = v8904;

    // 0x141a51b8f: shr r9, 0x19
    r9 = t241;

    // 0x141a51b93: and r9d, 0x1704eb7
    r9 = t242;

    // 0x141a51b9f: seta bl
    rbx = t243;

    // 0x141a51bac: mov r12, qword ptr [rbp - 0xa8]
    r12 = v6498;

    // 0x141a51bb3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7829;

    // 0x141a51bc1: adc ecx, 0xb8275b
    rcx = t244;

    // 0x141a51bc7: mov edi, ecx
    rdi = t244;

    // 0x141a51bc9: sub edi, r9d
    rdi = t245;

    // 0x141a51bcc: sub edi, ebx
    rdi = t246;

    // 0x141a51bce: mov r11d, edi
    r11 = t246;

    // 0x141a51bd1: shl rdi, 0x1a
    rdi = t247;

    // 0x141a51bd5: or rsi, rdi
    rsi = t248;

    // 0x141a51bd8: and r11d, r10d
    r11 = t249;

    // 0x141a51bdb: and ecx, r10d
    rcx = t250;

    // 0x141a51bde: mov rdi, r8
    rdi = v8904;

    // 0x141a51be1: shr rdi, 0x34
    rdi = t251;

    // 0x141a51be5: shr r8, 0x33
    r8 = t252;

    // 0x141a51be9: and r8d, 0xcac
    r8 = t253;

    // 0x141a51bf0: add r9d, ebx
    r9 = t254;

    // 0x141a51bf3: neg r9d
    r9 = t255;

    // 0x141a51c00: sete r15b
    r15 = t256;

    // 0x141a51c04: and r15d, ebx
    r15 = t257;

    // 0x141a51c0c: seta bl
    rbx = t258;

    // 0x141a51c0f: or ebx, r15d
    rbx = t259;

    // 0x141a51c12: or ebx, r8d
    rbx = t260;

    // 0x141a51c17: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x141a51c1e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8708;

    // 0x141a51c29: adc di, 0
    rdi = t261;

    // 0x141a51c2d: sub edi, ebx
    rdi = t262;

    // 0x141a51c39: and rsi, rax
    rsi = t263;

    // 0x141a51c3c: add edi, 0x656
    rdi = t264;

    // 0x141a51c42: shl rdi, 0x34
    rdi = t265;

    // 0x141a51c46: or rsi, rdi
    rsi = t266;

    // 0x141a51c4d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5200;

    // 0x141a51c54: or rcx, qword ptr [rbp - 0x170]
    rcx = t267;

    // 0x141a51c62: mov rax, qword ptr [rbp - 0x98]
    rax = v2822;

    // 0x141a51c69: or rax, qword ptr [rbp - 8]
    rax = v8387;

    // 0x141a51c6d: or r13, rax
    r13 = v9336;

    // 0x141a51c77: mov rdx, rax
    rdx = v9336;

    // 0x141a51c84: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2794;

    // 0x141a51c8b: mov rsi, rax
    rsi = v9367;

    // 0x141a51c9f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5062;

    // 0x141a51ca6: imul r10, r9
    r10 = t268;

    // 0x141a51caa: sub r9, rax
    r9 = t269;

    // 0x141a51cb7: add r9, rax
    r9 = t270;

    // 0x141a51cc1: or rdx, qword ptr [rbp - 0x120]
    rdx = t271;

    // 0x141a51cc8: or rdx, rcx
    rdx = t272;

    // 0x141a51ccb: imul rdx, r9
    rdx = t273;

    // 0x141a51cd6: sub r10, rdx
    r10 = t274;

    // 0x141a51cd9: sub r10, rsi
    r10 = t275;

    // 0x141a51cdc: add r10, rax
    r10 = t276;

    // 0x141a51cf5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5952;

    // 0x141a51cf9: shl ecx, 0xf
    rcx = t277;

    // 0x141a51cfc: add ecx, dword ptr [rbp - 0x40]
    rcx = t278;

    // 0x141a51d04: and ecx, eax
    rcx = t279;

    // 0x141a51d06: movzx eax, byte ptr [rbp - 0xb0]
    rax = t280;

    // 0x141a51d0d: shl eax, 0x1e
    rax = t281;

    // 0x141a51d10: or ecx, eax
    rcx = t282;

    // 0x141a51d12: mov rax, qword ptr [rbp - 0x68]
    rax = v6865;

    // 0x141a51d16: mov rsi, rax
    rsi = v9542;

    // 0x141a51d19: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8220;

    // 0x141a51d3c: mov r11, qword ptr [rbp - 0x30]
    r11 = v8266;

    // 0x141a51d40: imul rdx, r11
    rdx = v9577;

    // 0x141a51d48: mov r12, r15
    r12 = v9569;

    // 0x141a51d4e: add rcx, r12
    rcx = t283;

    // 0x141a51d51: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8327;

    // 0x141a51d55: imul rcx, rsi
    rcx = t284;

    // 0x141a51d5d: sub r12, rcx
    r12 = t285;

    // 0x141a51d60: add r12, qword ptr [rbp - 0x28]
    r12 = t286;

    // 0x141a51d6e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4997;

    // 0x141a51d89: add r8, qword ptr [rbp - 0x58]
    r8 = t287;

    // 0x141a51d93: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2852;

    // 0x141a51dd6: imul rdi, r11
    rdi = v9787;

    // 0x141a51dda: mov rax, qword ptr [rbp - 0x130]
    rax = v3864;

    // 0x141a51de1: mov r9, qword ptr [rbp - 0x90]
    r9 = v3970;

    // 0x141a51de8: sub r9, rax
    r9 = t288;

    // 0x141a51deb: add r9, rdi
    r9 = t289;

    // 0x141a51dee: imul r9, rsi
    r9 = t290;

    // 0x141a51e11: add rcx, r10
    rcx = v9834;

    // 0x141a51e1b: imul rcx, r11
    rcx = v9844;

    // 0x141a51e33: imul rbx, rsi
    rbx = t291;

    // 0x141a51e3b: mov rcx, qword ptr [rbp - 8]
    rcx = v8387;

    // 0x141a51e3f: mov rsi, r12
    rsi = v9645;

    // 0x141a51e42: imul rsi, rcx
    rsi = v9902;

    // 0x141a51e46: sub rdi, r9
    rdi = t292;

    // 0x141a51e49: mov r12, rdi
    r12 = v9908;

    // 0x141a51e4c: imul r12, rcx
    r12 = v9916;

    // 0x141a51e50: sub r10, rbx
    r10 = t293;

    // 0x141a51e5d: add r9, r10
    r9 = t294;

    // 0x141a51e60: imul r9, rcx
    r9 = v9932;

    // 0x141a51e68: mov r11, qword ptr [rbp - 0xe0]
    r11 = v8425;

    // 0x141a51e6f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9469;

    // 0x141a51e73: imul rcx, r11
    rcx = t295;

    // 0x141a51e8a: add rcx, r15
    rcx = v9569;

    // 0x141a51e91: sub rcx, rsi
    rcx = t296;

    // 0x141a51e94: sub rcx, qword ptr [rbp - 0x18]
    rcx = t297;

    // 0x141a51e98: imul rcx, r11
    rcx = t298;

    // 0x141a51ea6: imul rdx, rax
    rdx = t299;

    // 0x141a51eaa: add rdx, rdi
    rdx = t300;

    // 0x141a51ead: sub rdx, r12
    rdx = t301;

    // 0x141a51eb0: imul rdx, r11
    rdx = t302;

    // 0x141a51eb4: mov ebx, r8d
    rbx = t303;

    // 0x141a51eb7: sub ebx, r13d
    rbx = t304;

    // 0x141a51eba: imul ebx, r11d
    rbx = t305;

    // 0x141a51ebe: shr r8, 0x20
    r8 = t306;

    // 0x141a51ec2: sub r8d, r14d
    r8 = t307;

    // 0x141a51ec5: imul r8d, r11d
    r8 = t308;

    // 0x141a51ed0: mov rax, r11
    rax = v9955;

    // 0x141a51ed3: sub r10, r9
    r10 = t309;

    // 0x141a51ee0: add r11, r10
    r11 = t310;

    // 0x141a51ee3: imul r11, rax
    r11 = t311;

    // 0x141a51ee7: or rax, qword ptr [rbp - 0x120]
    rax = t312;

    // 0x141a51eee: or rax, qword ptr [rbp - 0xc8]
    rax = t313;

    // 0x141a51ef5: or rax, qword ptr [rbp - 0x100]
    rax = t314;

    // 0x141a51efc: mov r13, qword ptr [rbp - 0x178]
    r13 = v5023;

    // 0x141a51f03: mov r8, qword ptr [rbp - 0x80]
    r8 = v9296;

    // 0x141a51f07: sub r13, r8
    r13 = t315;

    // 0x141a51f0a: imul r13, rax
    r13 = t316;

    // 0x141a51f0e: add r13, r8
    r13 = t317;

    // 0x141a51f11: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x141a51f1c: mov rax, qword ptr [rbp - 0x180]
    rax = v3838;

    // 0x141a51f31: imul rax, qword ptr [rbp - 0x188]
    rax = t318;

    // 0x141a51f43: add r13, rax
    r13 = t319;

    // 0x141a51f46: imul r13, qword ptr [rbp - 0x118]
    r13 = t320;

    // 0x141a51f55: mov r13, qword ptr [rbp - 0xe8]
    r13 = v9405;

    // 0x141a51f5c: mov r8, qword ptr [rbp - 0x48]
    r8 = v9959;

    // 0x141a51f60: sub r13, r8
    r13 = t321;

    // 0x141a51f63: mov rax, qword ptr [rbp - 0x98]
    rax = v9438;

    // 0x141a51f6a: sub r13, rax
    r13 = t322;

    // 0x141a51f6d: add rax, qword ptr [rbp - 0xd8]
    rax = t323;

    // 0x141a51f74: add rax, r8
    rax = t324;

    // 0x141a51f77: mov r8, rax
    r8 = v10247;

    // 0x141a51f84: add rax, r8
    rax = t325;

    // 0x141a51f87: mov r8, qword ptr [rbp - 0x108]
    r8 = v3784;

    // 0x141a51f92: add rax, r13
    rax = v10259;

    // 0x141a51fae: add rax, qword ptr [rbp - 0x68]
    rax = v6865;

    // 0x141a51fb2: add r15, qword ptr [rbp - 0x78]
    r15 = v9569;

    // 0x141a51fb6: mov r13, qword ptr [rbp - 0x40]
    r13 = v9587;

    // 0x141a51fc0: sub r15, rsi
    r15 = t326;

    // 0x141a51fc3: mov r13, qword ptr [rbp - 0x18]
    r13 = v9622;

    // 0x141a51fc7: sub r15, r13
    r15 = t327;

    // 0x141a51fca: add r13, rax
    r13 = t328;

    // 0x141a51fcd: add r13, rsi
    r13 = t329;

    // 0x141a51fd0: sub r15, rcx
    r15 = t330;

    // 0x141a51fd3: add r13, rcx
    r13 = t331;

    // 0x141a51fd6: mov rax, r13
    rax = v10374;

    // 0x141a51fdd: add rax, r15
    rax = v10382;

    // 0x141a51ff1: imul rax, qword ptr [rbp - 0x30]
    rax = v10407;

    // 0x141a51ff6: add rax, qword ptr [rbp - 0x130]
    rax = t332;

    // 0x141a51ffd: add rax, qword ptr [rbp - 0x90]
    rax = t333;

    // 0x141a52004: add rax, r12
    rax = t334;

    // 0x141a52007: sub rdi, r12
    rdi = t335;

    // 0x141a5200a: add rax, rdx
    rax = t336;

    // 0x141a5200d: sub rdi, rdx
    rdi = t337;

    // 0x141a52014: add rdi, rax
    rdi = v10445;

    // 0x141a5201e: mov r12, r9
    r12 = v10160;

    // 0x141a5202a: mov r13, qword ptr [rbp - 0x128]
    r13 = v5049;

    // 0x141a52031: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4997;

    // 0x141a52048: mov rdx, rcx
    rdx = v10499;

    // 0x141a52064: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10076;

    // 0x141a5206b: sub edx, r9d
    rdx = t338;

    // 0x141a52079: sub edi, r9d
    rdi = t339;

    // 0x141a5207c: mov rsi, r9
    rsi = v10547;

    // 0x141a5207f: sub edi, edx
    rdi = t339;

    // 0x141a52081: mov r9, qword ptr [rbp - 0x138]
    r9 = v3730;

    // 0x141a5209d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x141a520b2: add r8d, ebx
    r8 = t340;

    // 0x141a520b5: sub r15d, ebx
    r15 = t341;

    // 0x141a520b8: add r15d, 0xd0504704
    r15 = t342;

    // 0x141a520c3: add r15d, r8d
    r15 = t340;

    // 0x141a520ce: lea ebx, [r14 + rsi]
    rbx = t343;

    // 0x141a520d2: add ebx, edx
    rbx = t343;

    // 0x141a520d4: add edi, ebx
    rdi = t343;

    // 0x141a520f7: sub r10, r11
    r10 = t344;

    // 0x141a52104: add rcx, r10
    rcx = t345;

    // 0x141a5210f: add rax, r13
    rax = v10495;

    // 0x141a52116: add rax, qword ptr [rbp - 0x10]
    rax = t346;

    // 0x141a5211a: add rax, qword ptr [rbp - 8]
    rax = t347;

    // 0x141a5211e: add rax, r11
    rax = t348;

    // 0x141a52121: add rax, rcx
    rax = v10798;

    // 0x141a5212e: add rcx, rax
    rcx = t349;

    // 0x141a52131: add rcx, qword ptr [rbp - 0x60]
    rcx = t350;

    // 0x141a5213c: pop rbp
    rbp = v2057;

    // 0x140479f6d: mov rsp, r12
    rsp = v10484;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8896;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10152;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10173;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10202;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10273;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10388;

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
    rdx = v10465;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140479f7d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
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
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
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
    *(uint8_t*)0x7fff001fee97 = t365;
    *(uint8_t*)0x7fff001fee96 = t366;
    *(uint8_t*)0x7fff001fee95 = t367;
    *(uint8_t*)0x7fff001fee94 = t368;
    *(uint8_t*)0x7fff001fee93 = t369;
    *(uint8_t*)0x7fff001fee92 = t370;
    *(uint8_t*)0x7fff001fee91 = t371;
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
    *(uint8_t*)0x7fff001feecf = t372;
    *(uint8_t*)0x7fff001feece = t373;
    *(uint8_t*)0x7fff001feecd = t374;
    *(uint8_t*)0x7fff001feecc = t375;
    *(uint8_t*)0x7fff001feecb = t376;
    *(uint8_t*)0x7fff001feeca = t377;
    *(uint8_t*)0x7fff001feec9 = t378;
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
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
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
    *(uint8_t*)0x7fff001fef2f = t386;
    *(uint8_t*)0x7fff001fef2e = t387;
    *(uint8_t*)0x7fff001fef2d = t388;
    *(uint8_t*)0x7fff001fef2c = t389;
    *(uint8_t*)0x7fff001fef2b = t390;
    *(uint8_t*)0x7fff001fef2a = t391;
    *(uint8_t*)0x7fff001fef29 = t392;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t393;
    *(uint8_t*)0x7fff001fef3e = t394;
    *(uint8_t*)0x7fff001fef3d = t395;
    *(uint8_t*)0x7fff001fef3c = t396;
    *(uint8_t*)0x7fff001fef3b = t397;
    *(uint8_t*)0x7fff001fef3a = t398;
    *(uint8_t*)0x7fff001fef39 = t399;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t400;
    *(uint8_t*)0x7fff001fef46 = t401;
    *(uint8_t*)0x7fff001fef45 = t402;
    *(uint8_t*)0x7fff001fef44 = t403;
    *(uint8_t*)0x7fff001fef43 = t404;
    *(uint8_t*)0x7fff001fef42 = t405;
    *(uint8_t*)0x7fff001fef41 = t406;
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
    *(uint8_t*)0x7fff001fef67 = t407;
    *(uint8_t*)0x7fff001fef66 = t408;
    *(uint8_t*)0x7fff001fef65 = t409;
    *(uint8_t*)0x7fff001fef64 = t410;
    *(uint8_t*)0x7fff001fef63 = t411;
    *(uint8_t*)0x7fff001fef62 = t412;
    *(uint8_t*)0x7fff001fef61 = t413;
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
    *(uint8_t*)0x7fff001fef97 = t414;
    *(uint8_t*)0x7fff001fef96 = t415;
    *(uint8_t*)0x7fff001fef95 = t416;
    *(uint8_t*)0x7fff001fef94 = t417;
    *(uint8_t*)0x7fff001fef93 = t418;
    *(uint8_t*)0x7fff001fef92 = t419;
    *(uint8_t*)0x7fff001fef91 = t420;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t421;
    *(uint8_t*)0x7fff001fef9e = t422;
    *(uint8_t*)0x7fff001fef9d = t423;
    *(uint8_t*)0x7fff001fef9c = t424;
    *(uint8_t*)0x7fff001fef9b = t425;
    *(uint8_t*)0x7fff001fef9a = t426;
    *(uint8_t*)0x7fff001fef99 = t427;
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
    *(uint8_t*)0x7fff001fefb7 = t428;
    *(uint8_t*)0x7fff001fefb6 = t429;
    *(uint8_t*)0x7fff001fefb5 = t430;
    *(uint8_t*)0x7fff001fefb4 = t431;
    *(uint8_t*)0x7fff001fefb3 = t432;
    *(uint8_t*)0x7fff001fefb2 = t433;
    *(uint8_t*)0x7fff001fefb1 = t434;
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

    // 0x1404176d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140228976: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140228987: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a50932: push rbp
    *(uint8_t*)0x7fff001fee37 = t407;
    *(uint8_t*)0x7fff001fee36 = t408;
    *(uint8_t*)0x7fff001fee35 = t409;
    *(uint8_t*)0x7fff001fee34 = t410;
    *(uint8_t*)0x7fff001fee33 = t411;
    *(uint8_t*)0x7fff001fee32 = t412;
    *(uint8_t*)0x7fff001fee31 = t413;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a50966: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x574d2ab5d95cd9dd;

    // 0x141a5096d: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2822;

    // 0x141a50980: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x574d2ab5d95cd9de;

    // 0x141a50986: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2852;

    // 0x141a50994: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2867;

    // 0x141a50998: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141a509bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeea2e57125ed84e0;

    // 0x141a509cb: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141a50a02: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3010;

    // 0x141a50a12: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x200ff99abb2d3d21;

    // 0x141a50a15: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x95;
    *(uint8_t*)0x7fff001fee16 = 0x7e;
    *(uint8_t*)0x7fff001fee15 = 0x18;
    *(uint8_t*)0x7fff001fee14 = 0x5d;
    *(uint8_t*)0x7fff001fee13 = 0xfa;
    *(uint8_t*)0x7fff001fee12 = 0x32;
    *(uint8_t*)0x7fff001fee11 = 0x9;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141a50a8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v3179;

    // 0x141a50a9f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t442;
    *(uint8_t*)0x7fff001fedde = t443;
    *(uint8_t*)0x7fff001feddd = t444;
    *(uint8_t*)0x7fff001feddc = t445;
    *(uint8_t*)0x7fff001feddb = t446;
    *(uint8_t*)0x7fff001fedda = t447;
    *(uint8_t*)0x7fff001fedd9 = t448;
    *(uint64_t*)0x7fff001fedd8 = v2940;

    // 0x141a50ac8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t449;
    *(uint8_t*)0x7fff001fed4e = t450;
    *(uint8_t*)0x7fff001fed4d = t451;
    *(uint8_t*)0x7fff001fed4c = t452;
    *(uint8_t*)0x7fff001fed4b = t453;
    *(uint8_t*)0x7fff001fed4a = t454;
    *(uint8_t*)0x7fff001fed49 = t455;
    *(uint64_t*)0x7fff001fed48 = v3148;

    // 0x141a50ade: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t456;
    *(uint8_t*)0x7fff001fed56 = t457;
    *(uint8_t*)0x7fff001fed55 = t458;
    *(uint8_t*)0x7fff001fed54 = t459;
    *(uint8_t*)0x7fff001fed53 = t460;
    *(uint8_t*)0x7fff001fed52 = t461;
    *(uint8_t*)0x7fff001fed51 = t462;
    *(uint64_t*)0x7fff001fed50 = v3288;

    // 0x141a50b27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t463;
    *(uint8_t*)0x7fff001fed5e = t464;
    *(uint8_t*)0x7fff001fed5d = t465;
    *(uint8_t*)0x7fff001fed5c = t466;
    *(uint8_t*)0x7fff001fed5b = t467;
    *(uint8_t*)0x7fff001fed5a = t468;
    *(uint8_t*)0x7fff001fed59 = t469;
    *(uint64_t*)0x7fff001fed58 = v3375;

    // 0x141a50b92: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2992;

    // 0x141a50baf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf36c51e523e6345;

    // 0x141a50be5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3495;

    // 0x141a50bf9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbdf72cd42ac92991;

    // 0x141a50c0d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3395;

    // 0x141a50c40: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4254b870f10ce0b2;

    // 0x141a50c51: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3730;

    // 0x141a50c64: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3769;

    // 0x141a50c71: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3784;

    // 0x141a50c7b: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = t470;
    *(uint8_t*)0x7fff001fecae = t471;
    *(uint8_t*)0x7fff001fecad = t472;
    *(uint8_t*)0x7fff001fecac = t473;
    *(uint8_t*)0x7fff001fecab = t474;
    *(uint8_t*)0x7fff001fecaa = t475;
    *(uint8_t*)0x7fff001feca9 = t476;
    *(uint64_t*)0x7fff001feca8 = v3802;

    // 0x141a50ca9: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t477;
    *(uint8_t*)0x7fff001fecb6 = t478;
    *(uint8_t*)0x7fff001fecb5 = t479;
    *(uint8_t*)0x7fff001fecb4 = t480;
    *(uint8_t*)0x7fff001fecb3 = t481;
    *(uint8_t*)0x7fff001fecb2 = t482;
    *(uint8_t*)0x7fff001fecb1 = t483;
    *(uint64_t*)0x7fff001fecb0 = v3838;

    // 0x141a50cd6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t484;
    *(uint8_t*)0x7fff001fedd6 = t485;
    *(uint8_t*)0x7fff001fedd5 = t486;
    *(uint8_t*)0x7fff001fedd4 = t487;
    *(uint8_t*)0x7fff001fedd3 = t488;
    *(uint8_t*)0x7fff001fedd2 = t489;
    *(uint8_t*)0x7fff001fedd1 = t490;
    *(uint64_t*)0x7fff001fedd0 = v3868;

    // 0x141a50cda: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t491;
    *(uint8_t*)0x7fff001fed06 = t492;
    *(uint8_t*)0x7fff001fed05 = t493;
    *(uint8_t*)0x7fff001fed04 = t494;
    *(uint8_t*)0x7fff001fed03 = t495;
    *(uint8_t*)0x7fff001fed02 = t496;
    *(uint8_t*)0x7fff001fed01 = t497;
    *(uint64_t*)0x7fff001fed00 = v3864;

    // 0x141a50ced: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x200ff99abb2d3d22;

    // 0x141a50cf3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3911;

    // 0x141a50d30: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3970;

    // 0x141a50d92: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4090;

    // 0x141a50d9a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t498;
    *(uint8_t*)0x7fff001fee26 = t499;
    *(uint8_t*)0x7fff001fee25 = t500;
    *(uint8_t*)0x7fff001fee24 = t501;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint64_t*)0x7fff001fee20 = v4108;

    // 0x141a50dc0: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50de2: mov dword ptr [rbp - 0xb0], esi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141a50e02: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e08: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e31: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e36: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a50e76: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141a50e7d: cmp r10b, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x141a50e83: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a50ea5: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x3;

    // 0x141a50ead: test sil, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x141a50eba: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141a50ec1: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x141a50ee2: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4623;

    // 0x141a50ef3: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4643;

    // 0x141a50fa5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4870;

    // 0x141a50fdb: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t505;
    *(uint8_t*)0x7fff001fecde = t506;
    *(uint8_t*)0x7fff001fecdd = t507;
    *(uint8_t*)0x7fff001fecdc = t508;
    *(uint8_t*)0x7fff001fecdb = t509;
    *(uint8_t*)0x7fff001fecda = t510;
    *(uint8_t*)0x7fff001fecd9 = t511;
    *(uint64_t*)0x7fff001fecd8 = v4852;

    // 0x141a50ff4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4968;

    // 0x141a5100b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xf5;
    *(uint8_t*)0x7fff001fed3e = 0x9f;
    *(uint8_t*)0x7fff001fed3d = 0xb7;
    *(uint8_t*)0x7fff001fed3c = 0x30;
    *(uint8_t*)0x7fff001fed3b = 0x72;
    *(uint8_t*)0x7fff001fed3a = 0xd5;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v4997;

    // 0x141a51016: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t512;
    *(uint8_t*)0x7fff001fecd6 = t513;
    *(uint8_t*)0x7fff001fecd5 = t514;
    *(uint8_t*)0x7fff001fecd4 = t515;
    *(uint8_t*)0x7fff001fecd3 = t516;
    *(uint8_t*)0x7fff001fecd2 = t517;
    *(uint8_t*)0x7fff001fecd1 = t518;
    *(uint64_t*)0x7fff001fecd0 = v5010;

    // 0x141a51021: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t519;
    *(uint8_t*)0x7fff001fecbe = t520;
    *(uint8_t*)0x7fff001fecbd = t521;
    *(uint8_t*)0x7fff001fecbc = t522;
    *(uint8_t*)0x7fff001fecbb = t523;
    *(uint8_t*)0x7fff001fecba = t524;
    *(uint8_t*)0x7fff001fecb9 = t525;
    *(uint64_t*)0x7fff001fecb8 = v5023;

    // 0x141a5102f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t526;
    *(uint8_t*)0x7fff001fed1e = t527;
    *(uint8_t*)0x7fff001fed1d = t528;
    *(uint8_t*)0x7fff001fed1c = t529;
    *(uint8_t*)0x7fff001fed1b = t530;
    *(uint8_t*)0x7fff001fed1a = t531;
    *(uint8_t*)0x7fff001fed19 = t532;
    *(uint64_t*)0x7fff001fed18 = v5036;

    // 0x141a5103d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v5049;

    // 0x141a5104b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t537;
    *(uint8_t*)0x7fff001fed7a = t538;
    *(uint8_t*)0x7fff001fed79 = t539;
    *(uint64_t*)0x7fff001fed78 = v5062;

    // 0x141a51059: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t540;
    *(uint8_t*)0x7fff001fecce = t541;
    *(uint8_t*)0x7fff001feccd = t542;
    *(uint8_t*)0x7fff001feccc = t543;
    *(uint8_t*)0x7fff001feccb = t544;
    *(uint8_t*)0x7fff001fecca = t545;
    *(uint8_t*)0x7fff001fecc9 = t546;
    *(uint64_t*)0x7fff001fecc8 = v5075;

    // 0x141a51072: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5092;

    // 0x141a510ca: cmp r10, rax
    *(bytes<0>*)<sym> = t547;

    // 0x141a510d0: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5200;

    // 0x141a510df: and eax, esi
    *(bytes<0>*)<sym> = t548;

    // 0x141a510e1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v5218;

    // 0x141a51101: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t556;
    *(uint8_t*)0x7fff001fece6 = t557;
    *(uint8_t*)0x7fff001fece5 = t558;
    *(uint8_t*)0x7fff001fece4 = t559;
    *(uint8_t*)0x7fff001fece3 = t560;
    *(uint8_t*)0x7fff001fece2 = t561;
    *(uint8_t*)0x7fff001fece1 = t562;
    *(uint64_t*)0x7fff001fece0 = v5260;

    // 0x141a51160: mov edi, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x141a51163: xor edi, eax
    *(bytes<0>*)<sym> = t564;

    // 0x141a51185: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t565;
    *(uint8_t*)0x7fff001fecee = t566;
    *(uint8_t*)0x7fff001feced = t567;
    *(uint8_t*)0x7fff001fecec = t568;
    *(uint8_t*)0x7fff001feceb = t569;
    *(uint8_t*)0x7fff001fecea = t570;
    *(uint8_t*)0x7fff001fece9 = t571;
    *(uint64_t*)0x7fff001fece8 = v5416;

    // 0x141a5118c: xor edi, 0xa8572c38
    *(bytes<0>*)<sym> = t572;

    // 0x141a51197: and esi, eax
    *(bytes<0>*)<sym> = t573;

    // 0x141a5119e: and ecx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x141a511a0: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = t575;
    *(uint8_t*)0x7fff001fed22 = t576;
    *(uint8_t*)0x7fff001fed21 = t577;
    *(uint8_t*)0x7fff001fed20 = t578;
    *(uint32_t*)0x7fff001fed20 = v5455;

    // 0x141a511b0: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141a511c4: shr esi, 0xd
    *(bytes<0>*)<sym> = t579;

    // 0x141a511c7: mov dword ptr [rbp - 0x10c], esi
    *(uint8_t*)0x7fff001fed27 = t580;
    *(uint8_t*)0x7fff001fed26 = t581;
    *(uint8_t*)0x7fff001fed25 = t582;
    *(uint8_t*)0x7fff001fed24 = t583;
    *(uint32_t*)0x7fff001fed24 = v5506;

    // 0x141a511e3: add r11d, 0xe5028c1d
    *(bytes<0>*)<sym> = t584;

    // 0x141a511ed: lea r13d, [r11 + r12]
    *(bytes<0>*)<sym> = t585;

    // 0x141a511f1: and r11d, r12d
    *(bytes<0>*)<sym> = t586;

    // 0x141a511f4: add r11d, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x141a511fa: sub r13d, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x141a511fd: add edi, 0xe5028c1d
    *(bytes<0>*)<sym> = t584;

    // 0x141a51206: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = t589;
    *(uint8_t*)0x7fff001fede2 = t590;
    *(uint8_t*)0x7fff001fede1 = t591;
    *(uint32_t*)0x7fff001fede0 = v5588;

    // 0x141a5120f: and r15d, r14d
    *(bytes<0>*)<sym> = t592;

    // 0x141a51221: and edx, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x141a51224: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t594;
    *(uint8_t*)0x7fff001fedf2 = t595;
    *(uint8_t*)0x7fff001fedf1 = t596;
    *(uint32_t*)0x7fff001fedf0 = v5634;

    // 0x141a51227: and r10d, r14d
    *(bytes<0>*)<sym> = t597;

    // 0x141a5122a: and r13d, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x141a51234: shr edi, 0xf
    *(bytes<0>*)<sym> = t599;

    // 0x141a51237: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t600;
    *(uint8_t*)0x7fff001fee1e = t601;
    *(uint8_t*)0x7fff001fee1d = t602;
    *(uint8_t*)0x7fff001fee1c = t603;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v5675;

    // 0x141a51243: and r14d, edi
    *(bytes<0>*)<sym> = t607;

    // 0x141a51246: mov dword ptr [rbp - 0x28], r14d
    *(uint8_t*)0x7fff001fee0b = t608;
    *(uint8_t*)0x7fff001fee0a = t609;
    *(uint8_t*)0x7fff001fee09 = t610;
    *(uint32_t*)0x7fff001fee08 = v5697;

    // 0x141a5124d: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51258: cmp dx, r10w
    *(bytes<0>*)<sym> = t611;

    // 0x141a51294: cmp dword ptr [rbp - 0xa0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5129e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a512bb: add r9d, r15d
    *(bytes<0>*)<sym> = t612;

    // 0x141a512c6: and r14d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x141a512cb: cmp r13w, r10w
    *(bytes<0>*)<sym> = t614;

    // 0x141a512db: shr esi, 0xe
    *(bytes<0>*)<sym> = t615;

    // 0x141a512e0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t616;
    *(uint8_t*)0x7fff001fee1e = t617;
    *(uint8_t*)0x7fff001fee1d = t618;
    *(uint8_t*)0x7fff001fee1c = t619;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v5952;

    // 0x141a512e4: lea esi, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t620;

    // 0x141a512f0: and ecx, edi
    *(bytes<0>*)<sym> = t607;

    // 0x141a512f2: add esi, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x141a512f4: sub r9d, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141a512f7: and edi, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x141a512fa: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = t624;
    *(uint8_t*)0x7fff001fee2a = t625;
    *(uint8_t*)0x7fff001fee29 = t626;
    *(uint32_t*)0x7fff001fee28 = v6011;

    // 0x141a512fd: shl r9d, 0xf
    *(bytes<0>*)<sym> = t627;

    // 0x141a51301: or r9d, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x141a5130e: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t629;

    // 0x141a51315: add r11d, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x141a51318: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t631;

    // 0x141a51326: cmp cx, r14w
    *(bytes<0>*)<sym> = t632;

    // 0x141a51331: cmp word ptr [rbp - 0x28], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5133c: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5134d: shr ecx, 0xe
    *(bytes<0>*)<sym> = t633;

    // 0x141a51350: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t634;

    // 0x141a51354: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t635;
    *(uint8_t*)0x7fff001fed86 = t636;
    *(uint8_t*)0x7fff001fed85 = t637;
    *(uint8_t*)0x7fff001fed84 = t638;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6168;

    // 0x141a5135b: add eax, eax
    *(bytes<0>*)<sym> = t639;

    // 0x141a51366: cmp word ptr [rbp - 8], r14w
    *(bytes<0>*)<sym> = t640;

    // 0x141a5136e: test esi, 0x7fff
    *(bytes<0>*)<sym> = t641;

    // 0x141a5138a: movzx eax, dl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x141a5138d: shl eax, 0x1e
    *(bytes<0>*)<sym> = t644;

    // 0x141a51395: and r9d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x141a51398: or r9d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x141a5139b: mov dword ptr [rbp - 8], r9d
    *(uint8_t*)0x7fff001fee2b = t647;
    *(uint8_t*)0x7fff001fee2a = t648;
    *(uint8_t*)0x7fff001fee29 = t649;
    *(uint32_t*)0x7fff001fee28 = v6306;

    // 0x141a51442: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t650;
    *(uint8_t*)0x7fff001fed8e = t651;
    *(uint8_t*)0x7fff001fed8d = t652;
    *(uint8_t*)0x7fff001fed8c = t653;
    *(uint8_t*)0x7fff001fed8b = t654;
    *(uint8_t*)0x7fff001fed8a = t655;
    *(uint8_t*)0x7fff001fed89 = t656;
    *(uint64_t*)0x7fff001fed88 = v6498;

    // 0x141a514d2: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51512: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6546;

    // 0x141a51519: cmp r14, rdi
    *(bytes<0>*)<sym> = v6665;

    // 0x141a5152e: cmp r8, r10
    *(bytes<0>*)<sym> = v6642;

    // 0x141a5155d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x4;
    *(uint8_t*)0x7fff001fedce = 0x74;
    *(uint8_t*)0x7fff001fedcd = 0x9e;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0x42;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0x59;
    *(uint64_t*)0x7fff001fedc8 = v6865;

    // 0x141a515a6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6971;

    // 0x141a515ba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7008;

    // 0x141a51610: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51618: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51621: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141a5162a: mov dword ptr [rbp - 0x30], r10d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141a51656: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5166f: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a516ac: cmp qword ptr [rbp - 0x28], r12
    *(bytes<0>*)<sym> = v6971;

    // 0x141a516b3: cmp r11, r12
    *(bytes<0>*)<sym> = v7038;

    // 0x141a516d8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a516ea: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51728: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x15b407;

    // 0x141a51743: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51750: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a5176b: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51777: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a51794: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xd6;
    *(uint8_t*)0x7fff001fee0e = 0xd0;
    *(uint8_t*)0x7fff001fee0d = 0x1f;
    *(uint8_t*)0x7fff001fee0c = 0xfc;
    *(uint8_t*)0x7fff001fee0b = 0x67;
    *(uint8_t*)0x7fff001fee0a = 0xa;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v7753;

    // 0x141a517d3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xd6;
    *(uint8_t*)0x7fff001fed96 = 0xd0;
    *(uint8_t*)0x7fff001fed95 = 0x1f;
    *(uint8_t*)0x7fff001fed94 = 0xfc;
    *(uint8_t*)0x7fff001fed93 = 0x67;
    *(uint8_t*)0x7fff001fed92 = 0xa;
    *(uint8_t*)0x7fff001fed91 = 0xca;
    *(uint64_t*)0x7fff001fed90 = v7829;

    // 0x141a5188b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x80;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x24;
    *(uint8_t*)0x7fff001fede4 = 0x5;
    *(uint8_t*)0x7fff001fede3 = 0x42;
    *(uint8_t*)0x7fff001fede2 = 0x6d;
    *(uint8_t*)0x7fff001fede1 = 0xad;
    *(uint64_t*)0x7fff001fede0 = v8046;

    // 0x141a518df: cmp r11, rax
    *(bytes<0>*)<sym> = 0x38cc45cc7f73c528;

    // 0x141a5191d: mov dword ptr [rcx + r11], edi
    *(uint8_t*)0x7fff001fec9b = t647;
    *(uint8_t*)0x7fff001fec9a = t648;
    *(uint8_t*)0x7fff001fec99 = t649;
    *(uint8_t*)0x7fff001fec98 = t657;
    *(uint32_t*)0x7fff001fec98 = v6306;

    // 0x141a51923: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8220;

    // 0x141a51958: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8266;

    // 0x141a51973: and r10d, esi
    *(bytes<0>*)<sym> = t658;

    // 0x141a5197a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t659;
    *(uint8_t*)0x7fff001fee26 = t660;
    *(uint8_t*)0x7fff001fee25 = t661;
    *(uint8_t*)0x7fff001fee24 = t662;
    *(uint8_t*)0x7fff001fee23 = t663;
    *(uint8_t*)0x7fff001fee22 = t664;
    *(uint8_t*)0x7fff001fee21 = t665;
    *(uint64_t*)0x7fff001fee20 = v8327;

    // 0x141a519af: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8387;

    // 0x141a519c2: and ecx, r11d
    *(bytes<0>*)<sym> = t666;

    // 0x141a519fc: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t667;
    *(uint8_t*)0x7fff001fedde = t668;
    *(uint8_t*)0x7fff001feddd = t669;
    *(uint8_t*)0x7fff001feddc = t670;
    *(uint8_t*)0x7fff001feddb = t671;
    *(uint8_t*)0x7fff001fedda = t672;
    *(uint8_t*)0x7fff001fedd9 = t673;
    *(uint64_t*)0x7fff001fedd8 = v8478;

    // 0x141a51a1d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t674;
    *(uint8_t*)0x7fff001fed56 = t675;
    *(uint8_t*)0x7fff001fed55 = t676;
    *(uint8_t*)0x7fff001fed54 = t677;
    *(uint8_t*)0x7fff001fed53 = t678;
    *(uint8_t*)0x7fff001fed52 = t679;
    *(uint8_t*)0x7fff001fed51 = t680;
    *(uint64_t*)0x7fff001fed50 = v8425;

    // 0x141a51a74: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xf4;
    *(uint8_t*)0x7fff001fed46 = 0xad;
    *(uint8_t*)0x7fff001fed45 = 0x2d;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0xa7;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0x2d;
    *(uint64_t*)0x7fff001fed40 = v8616;

    // 0x141a51ab9: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t681;
    *(uint8_t*)0x7fff001fedd6 = t682;
    *(uint8_t*)0x7fff001fedd5 = t683;
    *(uint8_t*)0x7fff001fedd4 = t684;
    *(uint8_t*)0x7fff001fedd3 = t685;
    *(uint8_t*)0x7fff001fedd2 = t686;
    *(uint8_t*)0x7fff001fedd1 = t687;
    *(uint64_t*)0x7fff001fedd0 = v8708;

    // 0x141a51b4d: mov r11d, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x141a51b55: and r11d, edi
    *(bytes<0>*)<sym> = t689;

    // 0x141a51b58: mov ecx, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x141a51b5b: and ecx, 0xa30d61
    *(bytes<0>*)<sym> = t690;

    // 0x141a51b61: add ecx, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x141a51b63: lea r14d, [r8 + 0x2a30d61]
    *(bytes<0>*)<sym> = t692;

    // 0x141a51b6a: and r14d, edi
    *(bytes<0>*)<sym> = t693;

    // 0x141a51b6d: neg ecx
    *(bytes<0>*)<sym> = t694;

    // 0x141a51b6f: lea esi, [r8 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x141a51b73: add esi, 0x2a30d61
    *(bytes<0>*)<sym> = t696;

    // 0x141a51b79: and esi, edi
    *(bytes<0>*)<sym> = t697;

    // 0x141a51b82: mov edx, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x141a51b84: and edx, edi
    *(bytes<0>*)<sym> = t699;

    // 0x141a51b93: and r9d, 0x1704eb7
    *(bytes<0>*)<sym> = t700;

    // 0x141a51b9c: cmp esi, r14d
    *(bytes<0>*)<sym> = t701;

    // 0x141a51bba: mov qword ptr [r15 + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0xd6;
    *(uint8_t*)0x7fff001ff00e = 0xd0;
    *(uint8_t*)0x7fff001ff00d = 0x1f;
    *(uint8_t*)0x7fff001ff00c = 0xfc;
    *(uint8_t*)0x7fff001ff00b = 0x67;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v9039;

    // 0x141a51bbe: cmp r14d, r11d
    *(bytes<0>*)<sym> = t702;

    // 0x141a51bc1: adc ecx, 0xb8275b
    *(bytes<0>*)<sym> = t703;

    // 0x141a51bc9: sub edi, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x141a51bcc: sub edi, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x141a51bd8: and r11d, r10d
    *(bytes<0>*)<sym> = t706;

    // 0x141a51bdb: and ecx, r10d
    *(bytes<0>*)<sym> = t707;

    // 0x141a51be9: and r8d, 0xcac
    *(bytes<0>*)<sym> = t708;

    // 0x141a51bf0: add r9d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x141a51bf3: neg r9d
    *(bytes<0>*)<sym> = t710;

    // 0x141a51bf9: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t711;

    // 0x141a51c04: and r15d, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x141a51c09: cmp r11d, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x141a51c0f: or ebx, r15d
    *(bytes<0>*)<sym> = t714;

    // 0x141a51c12: or ebx, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x141a51c15: cmp ecx, edx
    *(bytes<0>*)<sym> = t716;

    // 0x141a51c22: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t717;
    *(uint8_t*)0x7fff001fee46 = t718;
    *(uint8_t*)0x7fff001fee45 = t719;
    *(uint8_t*)0x7fff001fee44 = t720;
    *(uint8_t*)0x7fff001fee43 = t721;
    *(uint8_t*)0x7fff001fee42 = t722;
    *(uint8_t*)0x7fff001fee41 = t723;
    *(uint64_t*)0x7fff001fee40 = v9230;

    // 0x141a51c25: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t724;
    *(uint8_t*)0x7fff001fee4e = t725;
    *(uint8_t*)0x7fff001fee4d = t726;
    *(uint8_t*)0x7fff001fee4c = t727;
    *(uint8_t*)0x7fff001fee4b = t728;
    *(uint8_t*)0x7fff001fee4a = t729;
    *(uint8_t*)0x7fff001fee49 = t730;
    *(uint64_t*)0x7fff001fee48 = v8896;

    // 0x141a51c2d: sub edi, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x141a51c3c: add edi, 0x656
    *(bytes<0>*)<sym> = t732;

    // 0x141a51c49: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t733;
    *(uint8_t*)0x7fff001fedb6 = t734;
    *(uint8_t*)0x7fff001fedb5 = t735;
    *(uint8_t*)0x7fff001fedb4 = t736;
    *(uint8_t*)0x7fff001fedb3 = t737;
    *(uint8_t*)0x7fff001fedb2 = t738;
    *(uint8_t*)0x7fff001fedb1 = t739;
    *(uint64_t*)0x7fff001fedb0 = v9296;

    // 0x141a51c5b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t740;
    *(uint8_t*)0x7fff001fed36 = t741;
    *(uint8_t*)0x7fff001fed35 = t742;
    *(uint8_t*)0x7fff001fed34 = t743;
    *(uint8_t*)0x7fff001fed33 = t744;
    *(uint8_t*)0x7fff001fed32 = t745;
    *(uint8_t*)0x7fff001fed31 = t746;
    *(uint64_t*)0x7fff001fed30 = v9316;

    // 0x141a51c70: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9343;

    // 0x141a51c8e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x69;
    *(uint8_t*)0x7fff001fed5e = 0xf9;
    *(uint8_t*)0x7fff001fed5d = 0xb8;
    *(uint8_t*)0x7fff001fed5c = 0x5d;
    *(uint8_t*)0x7fff001fed5b = 0x91;
    *(uint8_t*)0x7fff001fed5a = 0x7d;
    *(uint8_t*)0x7fff001fed59 = 0xe;
    *(uint64_t*)0x7fff001fed58 = v9367;

    // 0x141a51cba: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t747;
    *(uint8_t*)0x7fff001fed4e = t748;
    *(uint8_t*)0x7fff001fed4d = t749;
    *(uint8_t*)0x7fff001fed4c = t750;
    *(uint8_t*)0x7fff001fed4b = t751;
    *(uint8_t*)0x7fff001fed4a = t752;
    *(uint8_t*)0x7fff001fed49 = t753;
    *(uint64_t*)0x7fff001fed48 = v9405;

    // 0x141a51ccf: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t754;
    *(uint8_t*)0x7fff001fed9e = t755;
    *(uint8_t*)0x7fff001fed9d = t756;
    *(uint8_t*)0x7fff001fed9c = t757;
    *(uint8_t*)0x7fff001fed9b = t758;
    *(uint8_t*)0x7fff001fed9a = t759;
    *(uint8_t*)0x7fff001fed99 = t760;
    *(uint64_t*)0x7fff001fed98 = v9438;

    // 0x141a51cdf: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t761;
    *(uint8_t*)0x7fff001fedee = t762;
    *(uint8_t*)0x7fff001feded = t763;
    *(uint8_t*)0x7fff001fedec = t764;
    *(uint8_t*)0x7fff001fedeb = t765;
    *(uint8_t*)0x7fff001fedea = t766;
    *(uint8_t*)0x7fff001fede9 = t767;
    *(uint64_t*)0x7fff001fede8 = v9469;

    // 0x141a51cf9: shl ecx, 0xf
    *(bytes<0>*)<sym> = t768;

    // 0x141a51cfc: add ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t769;

    // 0x141a51d04: and ecx, eax
    *(bytes<0>*)<sym> = t770;

    // 0x141a51d06: movzx eax, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t771;

    // 0x141a51d0d: shl eax, 0x1e
    *(bytes<0>*)<sym> = t772;

    // 0x141a51d10: or ecx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x141a51d21: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9548;

    // 0x141a51d44: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x38;
    *(uint8_t*)0x7fff001fedf6 = 0x37;
    *(uint8_t*)0x7fff001fedf5 = 0x65;
    *(uint8_t*)0x7fff001fedf4 = 0xdd;
    *(uint8_t*)0x7fff001fedf3 = 0x2c;
    *(uint8_t*)0x7fff001fedf2 = 0x9a;
    *(uint8_t*)0x7fff001fedf1 = 0x20;
    *(uint64_t*)0x7fff001fedf0 = v9587;

    // 0x141a51d59: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t774;
    *(uint8_t*)0x7fff001fee1e = t775;
    *(uint8_t*)0x7fff001fee1d = t776;
    *(uint8_t*)0x7fff001fee1c = t777;
    *(uint8_t*)0x7fff001fee1b = t778;
    *(uint8_t*)0x7fff001fee1a = t779;
    *(uint8_t*)0x7fff001fee19 = t780;
    *(uint64_t*)0x7fff001fee18 = v9622;

    // 0x141a51d90: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x141a51db3: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0xaa;
    *(uint8_t*)0x7fff001fed7a = 0x9a;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint32_t*)0x7fff001fed78 = 0xaa9af71f;

    // 0x141a51df2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t781;
    *(uint8_t*)0x7fff001feda6 = t782;
    *(uint8_t*)0x7fff001feda5 = t783;
    *(uint8_t*)0x7fff001feda4 = t784;
    *(uint8_t*)0x7fff001feda3 = t785;
    *(uint8_t*)0x7fff001feda2 = t786;
    *(uint8_t*)0x7fff001feda1 = t787;
    *(uint64_t*)0x7fff001feda0 = v9813;

    // 0x141a51e1f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x1e;
    *(uint8_t*)0x7fff001fedc6 = 0x7e;
    *(uint8_t*)0x7fff001fedc5 = 0xad;
    *(uint8_t*)0x7fff001fedc4 = 0xd7;
    *(uint8_t*)0x7fff001fedc3 = 0x4c;
    *(uint8_t*)0x7fff001fedc2 = 0xfa;
    *(uint8_t*)0x7fff001fedc1 = 0x1f;
    *(uint64_t*)0x7fff001fedc0 = v9852;

    // 0x141a51e37: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t788;
    *(uint8_t*)0x7fff001fee26 = t789;
    *(uint8_t*)0x7fff001fee25 = t790;
    *(uint8_t*)0x7fff001fee24 = t791;
    *(uint8_t*)0x7fff001fee23 = t792;
    *(uint8_t*)0x7fff001fee22 = t793;
    *(uint8_t*)0x7fff001fee21 = t794;
    *(uint64_t*)0x7fff001fee20 = v9885;

    // 0x141a51e64: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t795;
    *(uint8_t*)0x7fff001fee2e = t796;
    *(uint8_t*)0x7fff001fee2d = t797;
    *(uint8_t*)0x7fff001fee2c = t798;
    *(uint8_t*)0x7fff001fee2b = t799;
    *(uint8_t*)0x7fff001fee2a = t800;
    *(uint8_t*)0x7fff001fee29 = t801;
    *(uint64_t*)0x7fff001fee28 = v9940;

    // 0x141a51e77: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t802;
    *(uint8_t*)0x7fff001fedee = t803;
    *(uint8_t*)0x7fff001feded = t804;
    *(uint8_t*)0x7fff001fedec = t805;
    *(uint8_t*)0x7fff001fedeb = t806;
    *(uint8_t*)0x7fff001fedea = t807;
    *(uint8_t*)0x7fff001fede9 = t808;
    *(uint64_t*)0x7fff001fede8 = v9959;

    // 0x141a51eb4: mov ebx, r8d
    *(bytes<0>*)<sym> = t809;

    // 0x141a51eb7: sub ebx, r13d
    *(bytes<0>*)<sym> = t810;

    // 0x141a51eba: imul ebx, r11d
    *(bytes<0>*)<sym> = t811;

    // 0x141a51ec2: sub r8d, r14d
    *(bytes<0>*)<sym> = t812;

    // 0x141a51ec5: imul r8d, r11d
    *(bytes<0>*)<sym> = t813;

    // 0x141a51ec9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t814;
    *(uint8_t*)0x7fff001fed76 = t815;
    *(uint8_t*)0x7fff001fed75 = t816;
    *(uint8_t*)0x7fff001fed74 = t817;
    *(uint8_t*)0x7fff001fed73 = t818;
    *(uint8_t*)0x7fff001fed72 = t819;
    *(uint8_t*)0x7fff001fed71 = t820;
    *(uint64_t*)0x7fff001fed70 = v10076;

    // 0x141a51f18: mov qword ptr [r9 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t821;
    *(uint8_t*)0x7fff001fee76 = t822;
    *(uint8_t*)0x7fff001fee75 = t823;
    *(uint8_t*)0x7fff001fee74 = t824;
    *(uint8_t*)0x7fff001fee73 = t825;
    *(uint8_t*)0x7fff001fee72 = t826;
    *(uint8_t*)0x7fff001fee71 = t827;
    *(uint64_t*)0x7fff001fee70 = v10152;

    // 0x141a51f23: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t828;
    *(uint8_t*)0x7fff001fee8e = t829;
    *(uint8_t*)0x7fff001fee8d = t830;
    *(uint8_t*)0x7fff001fee8c = t831;
    *(uint8_t*)0x7fff001fee8b = t832;
    *(uint8_t*)0x7fff001fee8a = t833;
    *(uint8_t*)0x7fff001fee89 = t834;
    *(uint64_t*)0x7fff001fee88 = v10173;

    // 0x141a51f4e: mov qword ptr [r9 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t835;
    *(uint8_t*)0x7fff001feece = t836;
    *(uint8_t*)0x7fff001feecd = t837;
    *(uint8_t*)0x7fff001feecc = t838;
    *(uint8_t*)0x7fff001feecb = t839;
    *(uint8_t*)0x7fff001feeca = t840;
    *(uint8_t*)0x7fff001feec9 = t841;
    *(uint64_t*)0x7fff001feec8 = v10202;

    // 0x141a51f95: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t842;
    *(uint8_t*)0x7fff001fef2e = t843;
    *(uint8_t*)0x7fff001fef2d = t844;
    *(uint8_t*)0x7fff001fef2c = t845;
    *(uint8_t*)0x7fff001fef2b = t846;
    *(uint8_t*)0x7fff001fef2a = t847;
    *(uint8_t*)0x7fff001fef29 = t848;
    *(uint64_t*)0x7fff001fef28 = v10273;

    // 0x141a51fe0: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t849;
    *(uint8_t*)0x7fff001fef36 = t850;
    *(uint8_t*)0x7fff001fef35 = t851;
    *(uint8_t*)0x7fff001fef34 = t852;
    *(uint8_t*)0x7fff001fef33 = t853;
    *(uint8_t*)0x7fff001fef32 = t854;
    *(uint8_t*)0x7fff001fef31 = t855;
    *(uint64_t*)0x7fff001fef30 = v10388;

    // 0x141a52017: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t856;
    *(uint8_t*)0x7fff001fefb6 = t857;
    *(uint8_t*)0x7fff001fefb5 = t858;
    *(uint8_t*)0x7fff001fefb4 = t859;
    *(uint8_t*)0x7fff001fefb3 = t860;
    *(uint8_t*)0x7fff001fefb2 = t861;
    *(uint8_t*)0x7fff001fefb1 = t862;
    *(uint64_t*)0x7fff001fefb0 = v10465;

    // 0x141a5206b: sub edx, r9d
    *(bytes<0>*)<sym> = t863;

    // 0x141a52079: sub edi, r9d
    *(bytes<0>*)<sym> = t864;

    // 0x141a520b2: add r8d, ebx
    *(bytes<0>*)<sym> = t865;

    // 0x141a520b5: sub r15d, ebx
    *(bytes<0>*)<sym> = t866;

    // 0x141a520b8: add r15d, 0xd0504704
    *(bytes<0>*)<sym> = t867;

    // 0x141a520c6: mov dword ptr [r12 + 0x198], r15d
    *(uint8_t*)0x7fff001fefdb = t868;
    *(uint8_t*)0x7fff001fefda = t869;
    *(uint8_t*)0x7fff001fefd9 = t870;
    *(uint32_t*)0x7fff001fefd8 = v10651;

    // 0x141a520ce: lea ebx, [r14 + rsi]
    *(bytes<0>*)<sym> = t871;

    // 0x141a520d6: mov dword ptr [r12 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = t872;
    *(uint8_t*)0x7fff001fefde = t873;
    *(uint8_t*)0x7fff001fefdd = t874;
    *(uint8_t*)0x7fff001fefdc = t875;
    *(uint32_t*)0x7fff001fefdc = v10697;

    // 0x141a520e0: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x140479f70: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x140479f75;

    // 0x140479f7d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x140479f81;

    // 0xd6d01ffc670aca08: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t876;
    *(uint8_t*)0xd6d01ffc670aca08 = t876;

    // 0xd6d01ffc670aca0a: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t877;
    *(uint8_t*)0xd6d01ffc670aca08 = t877;

    // 0xd6d01ffc670aca0c: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t878;
    *(uint8_t*)0xd6d01ffc670aca08 = t878;

    // 0xd6d01ffc670aca0e: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t879;
    *(uint8_t*)0xd6d01ffc670aca08 = t879;

    // 0xd6d01ffc670aca10: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t880;
    *(uint8_t*)0xd6d01ffc670aca08 = t880;

    // 0xd6d01ffc670aca12: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t881;
    *(uint8_t*)0xd6d01ffc670aca08 = t881;

    // 0xd6d01ffc670aca14: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t882;
    *(uint8_t*)0xd6d01ffc670aca08 = t882;

    // 0xd6d01ffc670aca16: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t883;
    *(uint8_t*)0xd6d01ffc670aca08 = t883;

    // 0xd6d01ffc670aca18: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t884;
    *(uint8_t*)0xd6d01ffc670aca08 = t884;

    // 0xd6d01ffc670aca1a: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t885;
    *(uint8_t*)0xd6d01ffc670aca08 = t885;

    // 0xd6d01ffc670aca1c: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t886;
    *(uint8_t*)0xd6d01ffc670aca08 = t886;

    // 0xd6d01ffc670aca1e: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t887;
    *(uint8_t*)0xd6d01ffc670aca08 = t887;

    // 0xd6d01ffc670aca20: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t888;
    *(uint8_t*)0xd6d01ffc670aca08 = t888;

    // 0xd6d01ffc670aca22: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t889;
    *(uint8_t*)0xd6d01ffc670aca08 = t889;

    // 0xd6d01ffc670aca24: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t890;
    *(uint8_t*)0xd6d01ffc670aca08 = t890;

    // 0xd6d01ffc670aca26: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t891;
    *(uint8_t*)0xd6d01ffc670aca08 = t891;

    // 0xd6d01ffc670aca28: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t892;
    *(uint8_t*)0xd6d01ffc670aca08 = t892;

    // 0xd6d01ffc670aca2a: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t893;
    *(uint8_t*)0xd6d01ffc670aca08 = t893;

    // 0xd6d01ffc670aca2c: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t894;
    *(uint8_t*)0xd6d01ffc670aca08 = t894;

    // 0xd6d01ffc670aca2e: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t895;
    *(uint8_t*)0xd6d01ffc670aca08 = t895;

    // 0xd6d01ffc670aca30: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t896;
    *(uint8_t*)0xd6d01ffc670aca08 = t896;

    // 0xd6d01ffc670aca32: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t897;
    *(uint8_t*)0xd6d01ffc670aca08 = t897;

    // 0xd6d01ffc670aca34: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t898;
    *(uint8_t*)0xd6d01ffc670aca08 = t898;

    // 0xd6d01ffc670aca36: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t899;
    *(uint8_t*)0xd6d01ffc670aca08 = t899;

    // 0xd6d01ffc670aca38: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t900;
    *(uint8_t*)0xd6d01ffc670aca08 = t900;

    // 0xd6d01ffc670aca3a: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t901;
    *(uint8_t*)0xd6d01ffc670aca08 = t901;

    // 0xd6d01ffc670aca3c: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t902;
    *(uint8_t*)0xd6d01ffc670aca08 = t902;

    // 0xd6d01ffc670aca3e: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t903;
    *(uint8_t*)0xd6d01ffc670aca08 = t903;

    // 0xd6d01ffc670aca40: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t904;
    *(uint8_t*)0xd6d01ffc670aca08 = t904;

    // 0xd6d01ffc670aca42: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t905;
    *(uint8_t*)0xd6d01ffc670aca08 = t905;

    // 0xd6d01ffc670aca44: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t906;
    *(uint8_t*)0xd6d01ffc670aca08 = t906;

    // 0xd6d01ffc670aca46: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t907;
    *(uint8_t*)0xd6d01ffc670aca08 = t907;

    // 0xd6d01ffc670aca48: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t908;
    *(uint8_t*)0xd6d01ffc670aca08 = t908;

    // 0xd6d01ffc670aca4a: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t909;
    *(uint8_t*)0xd6d01ffc670aca08 = t909;

    // 0xd6d01ffc670aca4c: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t910;
    *(uint8_t*)0xd6d01ffc670aca08 = t910;

    // 0xd6d01ffc670aca4e: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t911;
    *(uint8_t*)0xd6d01ffc670aca08 = t911;

    // 0xd6d01ffc670aca50: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t912;
    *(uint8_t*)0xd6d01ffc670aca08 = t912;

    // 0xd6d01ffc670aca52: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t913;
    *(uint8_t*)0xd6d01ffc670aca08 = t913;

    // 0xd6d01ffc670aca54: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t914;
    *(uint8_t*)0xd6d01ffc670aca08 = t914;

    // 0xd6d01ffc670aca56: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t915;
    *(uint8_t*)0xd6d01ffc670aca08 = t915;

    // 0xd6d01ffc670aca58: add byte ptr [rax], al
    *(uint8_t*)0xd6d01ffc670aca08 = t916;
    *(uint8_t*)0xd6d01ffc670aca08 = t916;
```

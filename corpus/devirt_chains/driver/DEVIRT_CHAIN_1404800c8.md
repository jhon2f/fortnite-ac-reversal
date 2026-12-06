# Devirtualized pseudocode — chain driver_1404800c8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404800c8` |
| seed | `0x9bab51ddf1260837` |
| insns_emulated | `4000` |
| expected_insns | `1970` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc9c9b9521ca78cfa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1871 |
| raw mem_writes | 5515 |
| stmts after lifting | 3591 |
| constant-only writes before fold | 1811 |
| constant-only writes after fold  | 1811 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 1127 |
| CSE duplicate RHS avoided | 107 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

## Final register state (meta.final_regs)

```
   rax = 0xc9c9b9521ca77dd8
   rcx = 0xad1681d30e5b5919
   rdx = 0xc9d87022f00c6780
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc9c9b9521ca78cfc
```

## CSE common sub-expressions

```
    t1 = (v4517 * v3637)
    t2 = (v4548 + v4530)
    t3 = (v4560 + v4530)
    t4 = (v4550 - v4580)
    t5 = (v4568 - v4580)
    t6 = (v4626 * v3637)
    t7 = (v4657 + v4628)
    t8 = (v5226 ^ v5222)
    t9 = (v5228 * v5222)
   t10 = (v5239 >> 0x3c)
   t11 = (v5248 >> 0x20)
   t12 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
   t13 = (v5257 ^ v5235)
   t14 = (v5272 * v5222)
   t15 = (v5285 ^ v5283)
   t16 = (v5287 * v5283)
   t17 = (v5298 >> 0x3c)
   t18 = (v5307 >> 0x20)
   t19 = (v5309 >> (zext<64>(extract<7:0>(v5300)) & 0x3f))
   t20 = (v5316 ^ v5294)
   t21 = (v5323 * v5283)
   t22 = (v5279 ^ v5330)
   t23 = (v5341 ^ v5334)
   t24 = (v5352 ^ v5350)
   t25 = (v5354 * v5350)
   t26 = (v5365 >> 0x3c)
   t27 = (v5374 >> 0x20)
   t28 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t29 = (v5383 ^ v5361)
   t30 = (v5390 * v5350)
   t31 = (v5397 ^ v5330)
   t32 = (v5408 ^ v5401)
   t33 = concat(0x0, ((v5422 == 1) ? 0x1 : 0x0))
   t34 = (v5430 ^ v5428)
   t35 = (v5432 * v5428)
   t36 = (v5443 >> 0x3c)
   t37 = (v5452 >> 0x20)
   t38 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t39 = (v5461 ^ v5439)
   t40 = (v5468 * v5428)
   t41 = (v5475 ^ v5330)
   t42 = (v5486 ^ v5479)
   t43 = (v5417 | v5343)
   t44 = (v5495 | v5488)
   t45 = concat(extract<63:8>(v5445), ((v5507 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v5507 == 0) ? 0x1 : 0x0))
   t47 = zext<?>(v5523)
   t48 = (v5524 * v5264)
   t49 = (v5539 - v5526)
   t50 = (v5555 + v5547)
   t51 = (v5526 + v2940)
   t52 = (v5488 | v5343)
   t53 = concat(0x0, ((v5632 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5638)
   t55 = (v5608 * v5654)
   t56 = (v5692 - v5661)
   t57 = (v5661 + v5682)
   t58 = (v5646 * v5665)
   t59 = (v5682 + v5721)
   t60 = (v5684 - v5721)
   t61 = (v5224 ^ v5802)
   t62 = (v5804 * v5802)
   t63 = (v5815 >> 0x3c)
   t64 = (v5824 >> 0x20)
   t65 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
   t66 = (v5833 ^ v5811)
   t67 = (v5869 * v5802)
   t68 = (v5876 ^ v5330)
   t69 = (v6040 + v5929)
   t70 = (v6042 * v5639)
   t71 = zext<?>(v6260)
   t72 = zext<?>(v6268)
   t73 = (v6353 + v6361)
   t74 = (v6387 - v6074)
   t75 = (v6397 + v6389)
   t76 = (v6407 * v6276)
   t77 = (v6788 + v6074)
   t78 = (v6074 + v6596)
   t79 = (v6817 - v6809)
   t80 = (v6829 + v6819)
   t81 = (v7123 - v7115)
   t82 = (v7125 + 0x122f8)
   t83 = (v7232 - v7115)
   t84 = (v7250 + v7242)
   t85 = (v7284 - v7115)
   t86 = (v7683 - v7115)
   t87 = (v7701 - v7511)
   t88 = (v7717 + v7709)
   t89 = (v7727 + v6790)
   t90 = (v7745 + v7511)
   t91 = (v8234 - v8194)
   t92 = (v8275 | v6269)
   t93 = (v8282 * v8265)
   t94 = -(v8289)
   t95 = (v8265 - v8289)
   t96 = (v8303 + v8327)
   t97 = (v8319 - v8327)
   t98 = (v8499 ^ v8495)
   t99 = (v8501 * v8495)
  t100 = (v8512 >> 0x3c)
  t101 = (v8521 >> 0x20)
  t102 = (v8523 >> (zext<64>(extract<7:0>(v8514)) & 0x3f))
  t103 = (v8530 ^ v8508)
  t104 = (v8554 * v8495)
  t105 = (v8567 ^ v8565)
  t106 = (v8569 * v8565)
  t107 = (v8580 >> 0x3c)
  t108 = (v8589 >> 0x20)
  t109 = (v8591 >> (zext<64>(extract<7:0>(v8582)) & 0x3f))
  t110 = (v8598 ^ v8576)
  t111 = (v8605 * v8565)
  t112 = zext<?>(v8616)
  t113 = zext<?>(v8619)
  t114 = (v8612 ^ v8561)
  t115 = (v8634 ^ v8627)
  t116 = (v8643 + v8636)
  t117 = concat(extract<63:8>(v8657), (extract<7:0>(v8619) ^ 0xf9))
  t118 = concat(extract<63:8>(v8657), ((extract<7:0>(v8619) ^ 0xf9) + 0xa3))
  t119 = concat(0x0, ((extract<7:0>(v8619) ^ 0xf9) + 0xa3))
  t120 = zext<?>(v8683)
  t121 = concat(extract<63:8>(v8684), 0x0)
  t122 = concat(extract<63:8>(v8686), (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) & 0x1f))
  t123 = zext<?>(v8712)
  t124 = concat(extract<63:8>(v8713), (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5))
  t125 = concat(0x0, (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5))
  t126 = concat(0x0, ((((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5) + zext<?>(v8740)))
  t127 = (v8802 ^ v8627)
  t128 = (v8811 + v8804)
  t129 = (v8834 ^ v8627)
  t130 = (v8843 + v8836)
  t131 = concat(extract<63:8>(v8853), (extract<7:0>(v8619) ^ 0x8c))
  t132 = concat(extract<63:8>(v8853), ((extract<7:0>(v8619) ^ 0x8c) + 0x6))
  t133 = zext<?>(v8872)
  t134 = zext<?>(v8877)
  t135 = concat(extract<63:8>(v8873), (((extract<7:0>(v8619) ^ 0x8c) + 0x6) | ((extract<7:0>(v8619) ^ 0xf9) + 0xa3)))
  t136 = concat(extract<63:8>(v8878), (extract<7:0>((v8873 + v8666)) - (((extract<7:0>(v8619) ^ 0x8c) + 0x6) | ((extract<7:0>(v8619) ^ 0xf9) + 0xa3))))
  t137 = zext<?>(v8899)
  t138 = zext<?>(v8918)
  t139 = zext<?>(v8927)
  t140 = (v8944 & v8942)
  t141 = zext<?>(v8968)
  t142 = zext<?>(v8976)
  t143 = zext<?>(v8983)
  t144 = (v8991 & v8942)
  t145 = concat(extract<63:8>(v8875), (((extract<7:0>(v8619) ^ 0x8c) + 0x6) & 0x1f))
  t146 = concat(extract<63:8>(v8887), (extract<7:0>((v8873 + v8666)) & 0x1f))
  t147 = concat(extract<63:8>(v8853), (((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5))
  t148 = concat(extract<63:8>(v8853), ((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)))
  t149 = zext<?>(v9037)
  t150 = concat(extract<63:8>(v9038), (((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) | (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)))
  t151 = concat(extract<63:8>(v8853), ((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) + (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9049)))
  t152 = concat(extract<63:8>(v8878), ((extract<7:0>((v8873 + v8666)) - (((extract<7:0>(v8619) ^ 0x8c) + 0x6) | ((extract<7:0>(v8619) ^ 0xf9) + 0xa3))) & 0x1f))
  t153 = concat(extract<63:8>(v8853), (((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) + (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9049)) - ((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) | (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9072))))
  t154 = concat(extract<63:8>(v8853), ((((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) + (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9049)) - ((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) | (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9072))) << 0x5))
  t155 = concat(extract<63:8>(v8853), (((((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) + (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9049)) - ((((((extract<7:0>(v8619) ^ 0x8c) + 0x6) >> 0x5) + zext<?>(v9023)) | (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) >> 0x5)) + zext<?>(v9072))) << 0x5) | ((extract<7:0>((v8873 + v8666)) - (((extract<7:0>(v8619) ^ 0x8c) + 0x6) | ((extract<7:0>(v8619) ^ 0xf9) + 0xa3))) & 0x1f)))
  t156 = (v8845 >> 0x15)
  t157 = (v9274 & v9281)
  t158 = zext<?>(v9330)
  t159 = zext<?>(v9341)
  t160 = concat(extract<63:8>(v9373), (extract<7:0>(v8619) ^ 0xc5))
  t161 = concat(extract<63:8>(v9373), ((extract<7:0>(v8619) ^ 0xc5) + 0xcc))
  t162 = zext<?>(v9390)
  t163 = concat(0x0, (extract<15:0>(v9390) + zext<?>(v9407)))
  t164 = zext<?>(v9421)
  t165 = zext<?>(v9424)
  t166 = zext<?>(v9432)
  t167 = zext<?>(v9440)
  t168 = zext<?>(v9448)
  t169 = zext<?>(v9451)
  t170 = zext<?>(v9459)
  t171 = zext<?>(v9470)
  t172 = zext<?>(v9483)
  t173 = concat(extract<63:8>(v9493), (extract<7:0>(v8619) ^ 0x38))
  t174 = concat(extract<63:8>(v9493), ((extract<7:0>(v8619) ^ 0x38) + 0x5c))
  t175 = zext<?>(v9529)
  t176 = zext<?>(v9537)
  t177 = zext<?>(v9549)
  t178 = zext<?>(v9561)
  t179 = zext<?>(v9571)
  t180 = zext<?>(v9581)
  t181 = zext<?>(v9589)
  t182 = zext<?>(v9612)
  t183 = zext<?>(v9617)
  t184 = zext<?>(v9627)
  t185 = zext<?>(v9634)
  t186 = zext<?>(v9642)
  t187 = zext<?>(v9653)
  t188 = zext<?>(v9661)
  t189 = zext<?>(v9677)
  t190 = zext<?>(v9685)
  t191 = zext<?>(v9698)
  t192 = zext<?>(v9713)
  t193 = zext<?>(v9728)
  t194 = zext<?>(v9736)
  t195 = zext<?>(v9754)
  t196 = zext<?>(v9763)
  t197 = zext<?>(v9774)
  t198 = zext<?>(v9782)
  t199 = zext<?>(v9799)
  t200 = zext<?>(v9807)
  t201 = zext<?>(v9814)
  t202 = zext<?>(v9822)
  t203 = zext<?>(v9827)
  t204 = zext<?>(v9842)
  t205 = concat(0x0, (((~(v9859) & ~(v9863)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v9867)
  t207 = zext<?>(v9872)
  t208 = zext<?>(v9880)
  t209 = zext<?>(v9885)
  t210 = zext<?>(v9893)
  t211 = zext<?>(v9903)
  t212 = zext<?>(v9911)
  t213 = concat(extract<63:16>(v9894), (extract<15:0>(v9893) + zext<?>(v9923)))
  t214 = concat(extract<63:16>(v9912), ((extract<15:0>(v9911) + (extract<15:0>(v9390) + zext<?>(v9407))) + zext<?>(v9939)))
  t215 = zext<?>(v9953)
  t216 = zext<?>(v9962)
  t217 = zext<?>(v9967)
  t218 = zext<?>(v9975)
  t219 = zext<?>(v9984)
  t220 = zext<?>(v9994)
  t221 = zext<?>(v10002)
  t222 = zext<?>(v10007)
  t223 = zext<?>(v10012)
  t224 = zext<?>(v10021)
  t225 = zext<?>(v10030)
  t226 = zext<?>(v10039)
  t227 = zext<?>(v10048)
  t228 = zext<?>(v10057)
  t229 = zext<?>(v10066)
  t230 = zext<?>(v10084)
  t231 = zext<?>(v10093)
  t232 = zext<?>(v10102)
  t233 = zext<?>(v10113)
  t234 = zext<?>(v10121)
  t235 = zext<?>(v10131)
  t236 = zext<?>(v10139)
  t237 = zext<?>(v10150)
  t238 = zext<?>(v10161)
  t239 = zext<?>(v10171)
  t240 = concat(extract<63:8>(v10179), (extract<7:0>(v8619) ^ 0x50))
  t241 = concat(extract<63:8>(v10179), ((extract<7:0>(v8619) ^ 0x50) + 0x46))
  t242 = zext<?>(v10196)
  t243 = zext<?>(v10204)
  t244 = concat(extract<63:16>(v10132), (extract<15:0>(v10131) + zext<?>(v10216)))
  t245 = concat(extract<63:16>(v10197), ((extract<15:0>(v10196) + extract<15:0>(v9953)) + zext<?>(v10232)))
  t246 = zext<?>(v10252)
  t247 = zext<?>(v10263)
  t248 = zext<?>(v10271)
  t249 = zext<?>(v10279)
  t250 = zext<?>(v10315)
  t251 = zext<?>(v10318)
  t252 = zext<?>(v10326)
  t253 = zext<?>(v10337)
  t254 = zext<?>(v10348)
  t255 = zext<?>(v10356)
  t256 = zext<?>(v10361)
  t257 = zext<?>(v10369)
  t258 = zext<?>(v10377)
  t259 = zext<?>(v10385)
  t260 = zext<?>(v10393)
  t261 = concat(extract<63:16>(v10370), (extract<15:0>(v10369) + zext<?>(v10403)))
  t262 = concat(extract<63:16>(v10386), ((extract<15:0>(v10385) + extract<15:0>(v10252)) + zext<?>(v10419)))
  t263 = zext<?>(v10433)
  t264 = zext<?>(v10444)
  t265 = zext<?>(v10452)
  t266 = zext<?>(v10462)
  t267 = (v10463 * v10470)
  t268 = (v10470 >> 0x15)
  t269 = (v10476 & v10483)
  t270 = (v10485 * v10453)
  t271 = (v10453 & v10483)
  t272 = (v10496 * v8946)
  t273 = (v10472 + v10492)
  t274 = (v10507 << 0x15)
  t275 = (v10515 + v10503)
  t276 = zext<?>(v10532)
  t277 = zext<?>(v10535)
  t278 = zext<?>(v10544)
  t279 = (v10522 >> 0x15)
  t280 = zext<?>(v10556)
  t281 = zext<?>(v10566)
  t282 = concat(extract<63:16>(v10547), ((extract<15:0>(v10547) + extract<15:0>(v8927)) + zext<?>(v10576)))
  t283 = zext<?>(v10592)
  t284 = zext<?>(v10602)
  t285 = zext<?>(v10612)
  t286 = zext<?>(v10620)
  t287 = zext<?>(v10628)
  t288 = zext<?>(v10636)
  t289 = zext<?>(v10644)
  t290 = zext<?>(v10654)
  t291 = zext<?>(v10664)
  t292 = zext<?>(v10674)
  t293 = zext<?>(v10682)
  t294 = zext<?>(v10690)
  t295 = zext<?>(v10698)
  t296 = (v10723 + v10756)
  t297 = zext<?>(v10760)
  t298 = zext<?>(v10770)
  t299 = (v10779 - v10771)
  t300 = concat(0x0, (((~(v10798) & ~(v10802)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v10814)
  t302 = (v10815 << 0x2a)
  t303 = (v10781 & v10830)
  t304 = (v10832 | v10823)
  t305 = (v10846 * v10839)
  t306 = (v10852 * v10839)
  t307 = (v10848 + v10858)
  t308 = (v10860 * v10868)
  t309 = (v10874 + v10870)
  t310 = (v10858 - v10870)
  t311 = (v10854 + v10884)
  t312 = (v10900 * v10902)
  t313 = (v10904 + v10884)
  t314 = (v10916 * v10902)
  t315 = (v10918 + v10884)
  t316 = (v10930 * v10902)
  t317 = (v10932 + v10884)
  t318 = (v10884 + v10902)
  t319 = (v10892 * v10952)
  t320 = (v10958 + v10954)
  t321 = (v10908 - v10954)
  t322 = (v10922 - v10954)
  t323 = (v10936 - v10954)
  t324 = (v10944 - v10954)
  t325 = (v11114 + v11074)
  t326 = zext<?>(v11144)
  t327 = zext<?>(v11154)
  t328 = zext<?>(v11163)
  t329 = zext<?>(v11172)
  t330 = zext<?>(v11185)
  t331 = zext<?>(v11193)
  t332 = zext<?>(v11201)
  t333 = concat(extract<63:16>(v11202), ((extract<15:0>(v11201) + 0x120) + zext<?>(v11211)))
  t334 = zext<?>(v11236)
  t335 = zext<?>(v11244)
  t336 = (v11252 * v11245)
  t337 = (v11258 * v11245)
  t338 = (v11254 + v11138)
  t339 = (v11264 * v10868)
  t340 = (v11132 + v11272)
  t341 = (v11138 - v11272)
  t342 = (v11260 + v11284)
  t343 = (v11344 + v11284)
  t344 = (v11292 * v10952)
  t345 = (v11276 + v11362)
  t346 = (v11308 - v11362)
  t347 = (v11322 - v11362)
  t348 = (v11336 - v11362)
  t349 = (v11346 - v11362)
  t350 = (v11354 - v11362)
  t351 = (v11502 + v11526)
  t352 = (v11518 - v11526)
  t353 = (v11558 * v11560)
  t354 = (v11566 * v11562)
  t355 = (v11562 * v11572)
  t356 = (v11574 + v11560)
  t357 = (v11586 * v11560)
  t358 = (v11588 + v11568)
  t359 = (v11620 * v11572)
  t360 = (v11622 + v11612)
  t361 = (v11686 + v11668)
  t362 = (v11698 * v11700)
  t363 = (v11706 * v11702)
  t364 = (v11702 * v11712)
  t365 = (v11714 + v11700)
  t366 = (v11726 * v11700)
  t367 = (v11728 + v11708)
  t368 = (v11760 * v11712)
  t369 = (v11762 + v11752)
  t370 = (v11826 + v11810)
  t371 = (v12465 - v12472)
  t372 = (v12482 + v12474)
  t373 = (v12492 * v12484)
  t374 = (v12498 * v12472)
  t375 = (v12500 - v12494)
  t376 = (v12504 + v12512)
  t377 = (v12514 * v12306)
  t378 = (v12484 - v12494)
  t379 = (v12520 - v12516)
  t380 = (v12512 - v12516)
  t381 = (v12504 + v12536)
  t382 = (v12536 + v3546)
  t383 = (v12562 * v12472)
  t384 = (v12552 - v12494)
  t385 = (v12554 - v12472)
  t386 = (v12576 - v12494)
  t387 = (v12494 + v12472)
  t388 = (v12592 + v12516)
  t389 = (v12564 + v12568)
  t390 = (v12710 - v12726)
  t391 = (v12718 + v12726)
  t392 = (v12746 + v12738)
  t393 = (v12783 + v5929)
  t394 = (v12785 * v12793)
  t395 = (v12799 - v12795)
  t396 = (v12809 + v12801)
  t397 = (v12811 * v6269)
  t398 = (v12795 + v12819)
  t399 = (v12825 - v12823)
  t400 = (v12835 + v12827)
  t401 = (v12857 - v12849)
  t402 = (v12879 - v12871)
  t403 = (v12889 + v12881)
  t404 = (v12905 + v12903)
  t405 = (v12921 - v12913)
  t406 = (v12795 + v12903)
  t407 = (v12931 + v12819)
  t408 = (v12971 + v12963)
  t409 = (v13014 * v12793)
  t410 = (v13016 + v13039)
  t411 = (v13041 * v6269)
  t412 = (v13016 - v13043)
  t413 = (v13055 + v13047)
  t414 = (v12793 * v13069)
  t415 = (v13069 + v13075)
  t416 = (v13039 + v13095)
  t417 = (v13123 + v13115)
  t418 = (v13115 - v13133)
  t419 = (v13147 + v13145)
  t420 = (v13071 + v3559)
  t421 = (v13161 + v13043)
  t422 = (v13193 + v13133)
  t423 = (v13217 + v13209)
  t424 = (v13219 + v7791)
  t425 = (v13405 * v13403)
  t426 = (v13411 >> 0x20)
  t427 = (v13420 >> 0x3c)
  t428 = (v13413 >> (zext<64>(extract<7:0>(v13422)) & 0x3f))
  t429 = (v13429 ^ v13407)
  t430 = (v13436 * v13403)
  t431 = (v13443 ^ v13269)
  t432 = (v13467 * v13447)
  t433 = (v13473 ^ v13269)
  t434 = (v13475 ^ v13469)
  t435 = (v13447 * v13401)
  t436 = (v13493 - v13489)
  t437 = extract<63:56>(v2048)
  t438 = extract<55:48>(v2048)
  t439 = extract<47:40>(v2048)
  t440 = extract<39:32>(v2048)
  t441 = extract<31:24>(v2048)
  t442 = extract<23:16>(v2048)
  t443 = extract<15:8>(v2048)
  t444 = extract<63:56>(v2050)
  t445 = extract<55:48>(v2050)
  t446 = extract<47:40>(v2050)
  t447 = extract<39:32>(v2050)
  t448 = extract<31:24>(v2050)
  t449 = extract<23:16>(v2050)
  t450 = extract<15:8>(v2050)
  t451 = extract<63:56>(v2054)
  t452 = extract<55:48>(v2054)
  t453 = extract<47:40>(v2054)
  t454 = extract<39:32>(v2054)
  t455 = extract<31:24>(v2054)
  t456 = extract<23:16>(v2054)
  t457 = extract<15:8>(v2054)
  t458 = extract<63:56>(v2058)
  t459 = extract<55:48>(v2058)
  t460 = extract<47:40>(v2058)
  t461 = extract<39:32>(v2058)
  t462 = extract<31:24>(v2058)
  t463 = extract<23:16>(v2058)
  t464 = extract<15:8>(v2058)
  t465 = extract<63:56>(v2056)
  t466 = extract<55:48>(v2056)
  t467 = extract<47:40>(v2056)
  t468 = extract<39:32>(v2056)
  t469 = extract<31:24>(v2056)
  t470 = extract<23:16>(v2056)
  t471 = extract<15:8>(v2056)
  t472 = extract<63:56>(v2051)
  t473 = extract<55:48>(v2051)
  t474 = extract<47:40>(v2051)
  t475 = extract<39:32>(v2051)
  t476 = extract<31:24>(v2051)
  t477 = extract<23:16>(v2051)
  t478 = extract<15:8>(v2051)
  t479 = extract<63:56>(v2053)
  t480 = extract<55:48>(v2053)
  t481 = extract<47:40>(v2053)
  t482 = extract<39:32>(v2053)
  t483 = extract<31:24>(v2053)
  t484 = extract<23:16>(v2053)
  t485 = extract<15:8>(v2053)
  t486 = extract<63:56>(v2055)
  t487 = extract<55:48>(v2055)
  t488 = extract<47:40>(v2055)
  t489 = extract<39:32>(v2055)
  t490 = extract<31:24>(v2055)
  t491 = extract<23:16>(v2055)
  t492 = extract<15:8>(v2055)
  t493 = extract<63:56>(v2057)
  t494 = extract<55:48>(v2057)
  t495 = extract<47:40>(v2057)
  t496 = extract<39:32>(v2057)
  t497 = extract<31:24>(v2057)
  t498 = extract<23:16>(v2057)
  t499 = extract<15:8>(v2057)
  t500 = extract<63:56>(v2403)
  t501 = extract<55:48>(v2403)
  t502 = extract<47:40>(v2403)
  t503 = extract<39:32>(v2403)
  t504 = extract<31:24>(v2403)
  t505 = extract<23:16>(v2403)
  t506 = extract<15:8>(v2403)
  t507 = extract<63:56>(v2059)
  t508 = extract<55:48>(v2059)
  t509 = extract<47:40>(v2059)
  t510 = extract<39:32>(v2059)
  t511 = extract<31:24>(v2059)
  t512 = extract<23:16>(v2059)
  t513 = extract<15:8>(v2059)
  t514 = extract<63:56>(v2049)
  t515 = extract<55:48>(v2049)
  t516 = extract<47:40>(v2049)
  t517 = extract<39:32>(v2049)
  t518 = extract<31:24>(v2049)
  t519 = extract<23:16>(v2049)
  t520 = extract<15:8>(v2049)
  t521 = extract<63:56>(v3520)
  t522 = extract<55:48>(v3520)
  t523 = extract<47:40>(v3520)
  t524 = extract<39:32>(v3520)
  t525 = extract<31:24>(v3520)
  t526 = extract<23:16>(v3520)
  t527 = extract<15:8>(v3520)
  t528 = extract<63:56>(v3533)
  t529 = extract<55:48>(v3533)
  t530 = extract<47:40>(v3533)
  t531 = extract<39:32>(v3533)
  t532 = extract<31:24>(v3533)
  t533 = extract<23:16>(v3533)
  t534 = extract<15:8>(v3533)
  t535 = extract<63:56>(v3546)
  t536 = extract<55:48>(v3546)
  t537 = extract<47:40>(v3546)
  t538 = extract<39:32>(v3546)
  t539 = extract<31:24>(v3546)
  t540 = extract<23:16>(v3546)
  t541 = extract<15:8>(v3546)
  t542 = extract<63:56>(v3572)
  t543 = extract<55:48>(v3572)
  t544 = extract<47:40>(v3572)
  t545 = extract<39:32>(v3572)
  t546 = extract<31:24>(v3572)
  t547 = extract<23:16>(v3572)
  t548 = extract<15:8>(v3572)
  t549 = extract<63:56>(v3585)
  t550 = extract<55:48>(v3585)
  t551 = extract<47:40>(v3585)
  t552 = extract<39:32>(v3585)
  t553 = extract<31:24>(v3585)
  t554 = extract<23:16>(v3585)
  t555 = extract<15:8>(v3585)
  t556 = extract<63:56>(v3598)
  t557 = extract<55:48>(v3598)
  t558 = extract<47:40>(v3598)
  t559 = extract<39:32>(v3598)
  t560 = extract<31:24>(v3598)
  t561 = extract<23:16>(v3598)
  t562 = extract<15:8>(v3598)
  t563 = extract<63:56>(v3637)
  t564 = extract<55:48>(v3637)
  t565 = extract<47:40>(v3637)
  t566 = extract<39:32>(v3637)
  t567 = extract<31:24>(v3637)
  t568 = extract<23:16>(v3637)
  t569 = extract<15:8>(v3637)
  t570 = extract<63:56>(v4628)
  t571 = extract<55:48>(v4628)
  t572 = extract<47:40>(v4628)
  t573 = extract<39:32>(v4628)
  t574 = extract<31:24>(v4628)
  t575 = extract<23:16>(v4628)
  t576 = extract<15:8>(v4628)
  t577 = ((v5507 == 0) ? 0x1 : 0x0)
  t578 = zext<?>(v5522)
  t579 = (extract<31:0>(v5426) & extract<31:0>(v5636))
  t580 = extract<63:56>(v5654)
  t581 = extract<55:48>(v5654)
  t582 = extract<47:40>(v5654)
  t583 = extract<39:32>(v5654)
  t584 = extract<31:24>(v5638)
  t585 = extract<23:16>(v5638)
  t586 = extract<15:8>(v5638)
  t587 = extract<63:56>(v5702)
  t588 = extract<55:48>(v5702)
  t589 = extract<47:40>(v5702)
  t590 = extract<39:32>(v5702)
  t591 = extract<31:24>(v5702)
  t592 = extract<23:16>(v5702)
  t593 = extract<15:8>(v5702)
  t594 = extract<63:56>(v5725)
  t595 = extract<55:48>(v5725)
  t596 = extract<47:40>(v5725)
  t597 = extract<39:32>(v5725)
  t598 = extract<31:24>(v5725)
  t599 = extract<23:16>(v5725)
  t600 = extract<15:8>(v5725)
  t601 = extract<63:56>(v5995)
  t602 = extract<55:48>(v5995)
  t603 = extract<47:40>(v5995)
  t604 = extract<39:32>(v5995)
  t605 = extract<31:24>(v5995)
  t606 = extract<23:16>(v5995)
  t607 = extract<15:8>(v5995)
  t608 = extract<63:56>(v6010)
  t609 = extract<55:48>(v6010)
  t610 = extract<47:40>(v6010)
  t611 = extract<39:32>(v6010)
  t612 = extract<31:24>(v6010)
  t613 = extract<23:16>(v6010)
  t614 = extract<15:8>(v6010)
  t615 = extract<63:56>(v5929)
  t616 = extract<55:48>(v5929)
  t617 = extract<47:40>(v5929)
  t618 = extract<39:32>(v5929)
  t619 = extract<31:24>(v5929)
  t620 = extract<23:16>(v5929)
  t621 = extract<15:8>(v5929)
  t622 = extract<63:56>(v5639)
  t623 = extract<55:48>(v5639)
  t624 = extract<47:40>(v5639)
  t625 = extract<39:32>(v5639)
  t626 = (0x1 & v5638)
  t627 = (0x1 & v6260)
  t628 = extract<63:56>(v6269)
  t629 = extract<55:48>(v6269)
  t630 = extract<47:40>(v6269)
  t631 = extract<39:32>(v6269)
  t632 = extract<31:24>(v6268)
  t633 = extract<23:16>(v6268)
  t634 = extract<15:8>(v6268)
  t635 = extract<63:56>(v6368)
  t636 = extract<55:48>(v6368)
  t637 = extract<47:40>(v6368)
  t638 = extract<39:32>(v6368)
  t639 = extract<31:24>(v6368)
  t640 = extract<23:16>(v6368)
  t641 = extract<15:8>(v6368)
  t642 = extract<63:56>(v6596)
  t643 = extract<55:48>(v6596)
  t644 = extract<47:40>(v6596)
  t645 = extract<39:32>(v6596)
  t646 = extract<31:24>(v6596)
  t647 = extract<23:16>(v6596)
  t648 = extract<15:8>(v6596)
  t649 = extract<63:56>(v6790)
  t650 = extract<55:48>(v6790)
  t651 = extract<47:40>(v6790)
  t652 = extract<39:32>(v6790)
  t653 = extract<31:24>(v6790)
  t654 = extract<23:16>(v6790)
  t655 = extract<15:8>(v6790)
  t656 = extract<63:56>(v7791)
  t657 = extract<55:48>(v7791)
  t658 = extract<47:40>(v7791)
  t659 = extract<39:32>(v7791)
  t660 = extract<31:24>(v7791)
  t661 = extract<23:16>(v7791)
  t662 = extract<15:8>(v7791)
  t663 = extract<63:56>(v8351)
  t664 = extract<55:48>(v8351)
  t665 = extract<47:40>(v8351)
  t666 = extract<39:32>(v8351)
  t667 = extract<31:24>(v8351)
  t668 = extract<23:16>(v8351)
  t669 = extract<15:8>(v8351)
  t670 = extract<31:0>(v8561)
  t671 = (v8616 ^ extract<31:0>(v8612))
  t672 = extract<31:0>(v8666)
  t673 = (((extract<7:0>(v8619) ^ 0xf9) + 0xa3) & 0x1f)
  t674 = extract<63:56>(v8813)
  t675 = extract<55:48>(v8813)
  t676 = extract<47:40>(v8813)
  t677 = extract<39:32>(v8813)
  t678 = extract<31:24>(v8813)
  t679 = extract<23:16>(v8813)
  t680 = extract<15:8>(v8813)
  t681 = extract<31:0>(v8862)
  t682 = extract<31:0>((v8873 + v8666))
  t683 = (v8619 ^ 0x619654ea)
  t684 = extract<63:56>(v8900)
  t685 = extract<55:48>(v8900)
  t686 = extract<47:40>(v8900)
  t687 = extract<39:32>(v8900)
  t688 = extract<31:24>(v8899)
  t689 = extract<23:16>(v8899)
  t690 = extract<15:8>(v8899)
  t691 = (v8899 + 0xa3c7aca)
  t692 = (v8918 >> 0x15)
  t693 = extract<31:24>(v8927)
  t694 = extract<23:16>(v8927)
  t695 = extract<15:8>(v8927)
  t696 = extract<7:0>(v8927)
  t697 = extract<63:56>(v8946)
  t698 = extract<55:48>(v8946)
  t699 = extract<47:40>(v8946)
  t700 = extract<39:32>(v8946)
  t701 = extract<31:24>(v8946)
  t702 = extract<23:16>(v8946)
  t703 = extract<15:8>(v8946)
  t704 = (v8619 ^ 0x2e6eeb45)
  t705 = extract<31:0>((0xffffffff847bc261 + v8969))
  t706 = (v8976 & 0x1fffff)
  t707 = (((extract<7:0>(v8619) ^ 0x8c) + 0x6) & 0x1f)
  t708 = extract<31:0>(v9029)
  t709 = ((extract<7:0>((v8873 + v8666)) & 0x1f) - (((extract<7:0>(v8619) ^ 0x8c) + 0x6) & 0x1f))
  t710 = ((extract<7:0>((v8873 + v8666)) & 0x1f) - ((extract<7:0>((v8873 + v8666)) - (((extract<7:0>(v8619) ^ 0x8c) + 0x6) | ((extract<7:0>(v8619) ^ 0xf9) + 0xa3))) & 0x1f))
  t711 = (v8968 + 0x847bc261)
  t712 = (v9330 & 0x1fffff)
  t713 = extract<63:56>(v9342)
  t714 = extract<55:48>(v9342)
  t715 = extract<47:40>(v9342)
  t716 = extract<39:32>(v9342)
  t717 = extract<31:24>(v9341)
  t718 = extract<23:16>(v9341)
  t719 = extract<15:8>(v9341)
  t720 = extract<63:56>(v8966)
  t721 = extract<55:48>(v8966)
  t722 = extract<47:40>(v8966)
  t723 = extract<39:32>(v8966)
  t724 = extract<31:24>(v8619)
  t725 = extract<23:16>(v8619)
  t726 = extract<15:8>(v8619)
  t727 = (v8976 >> 0x15)
  t728 = (v9341 - v8983)
  t729 = extract<31:0>(v9413)
  t730 = (v9421 << 0x15)
  t731 = (v9424 | v9341)
  t732 = (v9432 >> (zext<32>(((extract<7:0>(v8619) ^ 0xc5) + 0xcc)) & 0x1f))
  t733 = extract<31:0>((v9331 + v9441))
  t734 = (v9330 & v9440)
  t735 = (v9451 + v9451)
  t736 = (v9448 - v9459)
  t737 = (v9470 & 0xffc00)
  t738 = (0xde184c4b << (zext<32>(((extract<7:0>(v8619) ^ 0x38) + 0x5c)) & 0x1f))
  t739 = (0xffc00 & v9529)
  t740 = (v9529 & 0x3ff)
  t741 = (v9470 & 0x3ff)
  t742 = (v9529 >> 0x14)
  t743 = (v9571 & 0x3ff)
  t744 = (v9581 * v9561)
  t745 = extract<31:24>(v9589)
  t746 = extract<23:16>(v9589)
  t747 = extract<15:8>(v9589)
  t748 = extract<7:0>(v9589)
  t749 = extract<31:24>(v9549)
  t750 = extract<23:16>(v9549)
  t751 = extract<15:8>(v9549)
  t752 = extract<7:0>(v9549)
  t753 = (v9561 * v9549)
  t754 = (v9483 >> 0xa)
  t755 = (v9617 * v9549)
  t756 = (v9627 << 0xa)
  t757 = (v9634 + v9612)
  t758 = (v9537 >> 0xa)
  t759 = (v9561 * v9653)
  t760 = extract<31:24>(v9653)
  t761 = extract<23:16>(v9653)
  t762 = extract<15:8>(v9653)
  t763 = extract<7:0>(v9653)
  t764 = (v9661 << 0xa)
  t765 = (v9677 + v9642)
  t766 = (v9642 & 0xfffff)
  t767 = extract<31:24>(v9698)
  t768 = extract<23:16>(v9698)
  t769 = extract<15:8>(v9698)
  t770 = (0xfffff & v9685)
  t771 = extract<31:24>(v9713)
  t772 = extract<23:16>(v9713)
  t773 = extract<15:8>(v9713)
  t774 = (v9685 & v9470)
  t775 = (v9728 + v9728)
  t776 = extract<31:24>(v9470)
  t777 = extract<23:16>(v9470)
  t778 = extract<15:8>(v9470)
  t779 = extract<7:0>(v9470)
  t780 = (v9470 - v9736)
  t781 = (v9571 * v9617)
  t782 = (v9440 & 0x1fffff)
  t783 = (v9448 & 0x1fffff)
  t784 = extract<31:24>(v9782)
  t785 = extract<23:16>(v9782)
  t786 = extract<15:8>(v9782)
  t787 = extract<7:0>(v9782)
  t788 = (v9470 & 0x1fffff)
  t789 = (v9617 * v9653)
  t790 = (v9529 >> 0x1e)
  t791 = (v9814 * v9470)
  t792 = (v9661 >> 0xa)
  t793 = extract<31:24>(v9827)
  t794 = extract<23:16>(v9827)
  t795 = extract<15:8>(v9827)
  t796 = extract<7:0>(v9827)
  t797 = (v9627 >> 0xa)
  t798 = (v9612 - v9698)
  t799 = extract<31:0>(v9865)
  t800 = (v9341 >> 0x14)
  t801 = extract<31:0>((v9873 + (v9413 * 0x2)))
  t802 = (v9440 >> 0x14)
  t803 = (v9885 & v9880)
  t804 = (v9799 >> 0x14)
  t805 = (v9440 >> 0x15)
  t806 = (v9782 - v9799)
  t807 = (v9782 - v9774)
  t808 = (extract<31:0>(v9945) - extract<31:0>(v9929))
  t809 = extract<31:0>((v9904 + (v9954 * 0x2)))
  t810 = (0x3ff & v9962)
  t811 = (v9967 * v9549)
  t812 = (v9962 & 0xfff)
  t813 = (v9984 >> 0xa)
  t814 = (v9994 * v9529)
  t815 = (v9984 * v9653)
  t816 = (v9822 + v9763)
  t817 = (v10012 + v10007)
  t818 = (v10021 + v10002)
  t819 = (v9807 + v9589)
  t820 = (v10039 + v9827)
  t821 = (v10048 + v9842)
  t822 = (v10030 << 0xa)
  t823 = (v9713 - v9698)
  t824 = ((v10057 + v9867) + zext<?>(v10078))
  t825 = (v10066 + v9975)
  t826 = (v10093 + v10084)
  t827 = (v10102 << 0x14)
  t828 = (v10113 | v9713)
  t829 = (v10102 & v9962)
  t830 = (v9754 + v10121)
  t831 = (v10121 + v9470)
  t832 = (v10121 & 0x1fffff)
  t833 = (v10139 & 0x1fffff)
  t834 = (v10102 >> 0x1)
  t835 = (v10150 & 0x1fffff)
  t836 = (v10204 - v10171)
  t837 = (v10204 - v10161)
  t838 = (extract<31:0>(v10244) - extract<31:0>(v10222))
  t839 = (v10252 << 0x15)
  t840 = (v10263 | v10171)
  t841 = (v10271 >> (zext<32>(((extract<7:0>(v8619) ^ 0x50) + 0x46)) & 0x1f))
  t842 = extract<31:0>((v10280 + v10140))
  t843 = (v10139 & v10279)
  t844 = (v10318 + v10318)
  t845 = (v10315 - v10326)
  t846 = (v10171 >> 0x14)
  t847 = extract<31:0>((v10349 + (v10253 * 0x2)))
  t848 = (v10279 >> 0x14)
  t849 = (v10361 & v10356)
  t850 = (v10315 & 0x1fffff)
  t851 = (v10279 >> 0x15)
  t852 = (v10337 & 0x1fffff)
  t853 = (v10377 - v10393)
  t854 = (v10377 - v10171)
  t855 = (extract<31:0>(v10425) - extract<31:0>(v10409))
  t856 = (v10433 << 0x15)
  t857 = (v10444 | v10393)
  t858 = (v10433 & 0x7ff)
  t859 = extract<31:0>((v10522 + v10530))
  t860 = (v10532 + 0xa3c7aca)
  t861 = extract<31:0>(v10522)
  t862 = (v10544 & 0x1fffff)
  t863 = (v10535 & 0x1fffff)
  t864 = (v10566 - v10556)
  t865 = (v10535 >> 0x8)
  t866 = (v10592 & 0x1f00)
  t867 = (0x7f8 & extract<31:0>(v10582))
  t868 = (v10612 >> 0x3)
  t869 = (v10602 | v10620)
  t870 = (extract<31:0>(v10582) << 0xd)
  t871 = (v10636 | v10628)
  t872 = (v10535 << 0x8)
  t873 = (v10654 & 0xff0000)
  t874 = (v10644 & 0xffff)
  t875 = (v10674 | v10664)
  t876 = (v10535 << 0x18)
  t877 = (v10690 | v10682)
  t878 = extract<63:56>(v10708)
  t879 = extract<55:48>(v10708)
  t880 = extract<47:40>(v10708)
  t881 = extract<39:32>(v10708)
  t882 = extract<31:24>(v10708)
  t883 = extract<23:16>(v10708)
  t884 = extract<15:8>(v10708)
  t885 = extract<63:56>(v10743)
  t886 = extract<55:48>(v10743)
  t887 = extract<47:40>(v10743)
  t888 = extract<39:32>(v10743)
  t889 = extract<31:24>(v10743)
  t890 = extract<23:16>(v10743)
  t891 = extract<15:8>(v10743)
  t892 = (v10698 & 0xb9)
  t893 = (v10760 + v10760)
  t894 = (v10768 - v10758)
  t895 = (v10758 - v10781)
  t896 = (extract<31:0>(v10804) - zext<?>(v10808))
  t897 = (v8619 ^ 0xfd8938a8)
  t898 = (0x2408d3b9 + v11144)
  t899 = (v11154 + 0x6ee148d4)
  t900 = (v11144 + 0x6ee148d4)
  t901 = (v11172 & 0x1fffff)
  t902 = (v11163 & 0x1fffff)
  t903 = (v11172 >> 0x15)
  t904 = (v11193 - v11185)
  t905 = extract<63:56>(v11126)
  t906 = extract<55:48>(v11126)
  t907 = extract<47:40>(v11126)
  t908 = extract<39:32>(v11126)
  t909 = extract<31:24>(v11126)
  t910 = extract<23:16>(v11126)
  t911 = extract<15:8>(v11126)
  t912 = (extract<31:0>(v11217) << 0x15)
  t913 = (v11236 | v11193)
  t914 = extract<63:56>(v11550)
  t915 = extract<55:48>(v11550)
  t916 = extract<47:40>(v11550)
  t917 = extract<39:32>(v11550)
  t918 = extract<31:24>(v11550)
  t919 = extract<23:16>(v11550)
  t920 = extract<15:8>(v11550)
  t921 = extract<63:56>(v11690)
  t922 = extract<55:48>(v11690)
  t923 = extract<47:40>(v11690)
  t924 = extract<39:32>(v11690)
  t925 = extract<31:24>(v11690)
  t926 = extract<23:16>(v11690)
  t927 = extract<15:8>(v11690)
  t928 = extract<63:56>(v11830)
  t929 = extract<55:48>(v11830)
  t930 = extract<47:40>(v11830)
  t931 = extract<39:32>(v11830)
  t932 = extract<31:24>(v11830)
  t933 = extract<23:16>(v11830)
  t934 = extract<15:8>(v11830)
  t935 = extract<63:56>(v12762)
  t936 = extract<55:48>(v12762)
  t937 = extract<47:40>(v12762)
  t938 = extract<39:32>(v12762)
  t939 = extract<31:24>(v12762)
  t940 = extract<23:16>(v12762)
  t941 = extract<15:8>(v12762)
  t942 = extract<63:56>(v12985)
  t943 = extract<55:48>(v12985)
  t944 = extract<47:40>(v12985)
  t945 = extract<39:32>(v12985)
  t946 = extract<31:24>(v12985)
  t947 = extract<23:16>(v12985)
  t948 = extract<15:8>(v12985)
  t949 = extract<63:56>(v13275)
  t950 = extract<55:48>(v13275)
  t951 = extract<47:40>(v13275)
  t952 = extract<39:32>(v13275)
  t953 = extract<31:24>(v13275)
  t954 = extract<23:16>(v13275)
  t955 = extract<15:8>(v13275)
  t956 = extract<63:56>(v13283)
  t957 = extract<55:48>(v13283)
  t958 = extract<47:40>(v13283)
  t959 = extract<39:32>(v13283)
  t960 = extract<31:24>(v13283)
  t961 = extract<23:16>(v13283)
  t962 = extract<15:8>(v13283)
  t963 = extract<63:56>(v13315)
  t964 = extract<55:48>(v13315)
  t965 = extract<47:40>(v13315)
  t966 = extract<39:32>(v13315)
  t967 = extract<31:24>(v13315)
  t968 = extract<23:16>(v13315)
  t969 = extract<15:8>(v13315)
  t970 = extract<63:56>(v13313)
  t971 = extract<55:48>(v13313)
  t972 = extract<47:40>(v13313)
  t973 = extract<39:32>(v13313)
  t974 = extract<31:24>(v13313)
  t975 = extract<23:16>(v13313)
  t976 = extract<15:8>(v13313)
  t977 = extract<7:0>(v13495)
  t978 = (0x2 * extract<7:0>(v13495))
  t979 = (0x3 * extract<7:0>(v13495))
  t980 = (0x4 * extract<7:0>(v13495))
  t981 = (0x5 * extract<7:0>(v13495))
  t982 = (0x6 * extract<7:0>(v13495))
  t983 = (0x7 * extract<7:0>(v13495))
  t984 = (0x8 * extract<7:0>(v13495))
  t985 = (0x9 * extract<7:0>(v13495))
  t986 = (0xa * extract<7:0>(v13495))
  t987 = (0xb * extract<7:0>(v13495))
  t988 = (0xc * extract<7:0>(v13495))
  t989 = (0xd * extract<7:0>(v13495))
  t990 = (0xe * extract<7:0>(v13495))
  t991 = (0xf * extract<7:0>(v13495))
  t992 = (0x10 * extract<7:0>(v13495))
  t993 = (0x11 * extract<7:0>(v13495))
  t994 = (0x12 * extract<7:0>(v13495))
  t995 = (0x13 * extract<7:0>(v13495))
  t996 = (0x14 * extract<7:0>(v13495))
  t997 = (0x15 * extract<7:0>(v13495))
  t998 = (0x16 * extract<7:0>(v13495))
  t999 = (0x17 * extract<7:0>(v13495))
  t1000 = (0x18 * extract<7:0>(v13495))
  t1001 = (0x19 * extract<7:0>(v13495))
  t1002 = (0x1a * extract<7:0>(v13495))
  t1003 = (0x1b * extract<7:0>(v13495))
  t1004 = (0x1c * extract<7:0>(v13495))
  t1005 = (0x1d * extract<7:0>(v13495))
  t1006 = (0x1e * extract<7:0>(v13495))
  t1007 = (0x1f * extract<7:0>(v13495))
  t1008 = (0x20 * extract<7:0>(v13495))
  t1009 = (0x21 * extract<7:0>(v13495))
  t1010 = (0x22 * extract<7:0>(v13495))
  t1011 = (0x23 * extract<7:0>(v13495))
  t1012 = (0x24 * extract<7:0>(v13495))
  t1013 = (0x25 * extract<7:0>(v13495))
  t1014 = (0x26 * extract<7:0>(v13495))
  t1015 = (0x27 * extract<7:0>(v13495))
  t1016 = (0x28 * extract<7:0>(v13495))
  t1017 = (0x29 * extract<7:0>(v13495))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425fd584: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141131c23: mov rbp, rsp
    rbp = v2770;

    // 0x141131c2d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141131c35: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141131ca3: imul r9, rdx
    r9 = v2924;

    // 0x141131ce6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141131d52: mov r15, r12
    r15 = v3138;

    // 0x141131d55: xor r15, rdi
    r15 = v3140;

    // 0x141131d5c: mov rcx, r15
    rcx = v3151;

    // 0x141131d63: mov rax, r15
    rax = v3151;

    // 0x141131d77: mov rbx, r12
    rbx = v3138;

    // 0x141131d7a: xor rbx, rsi
    rbx = v3180;

    // 0x141131d81: mov rcx, rbx
    rcx = v3191;

    // 0x141131d88: mov rdx, rbx
    rdx = v3191;

    // 0x141131dba: mov rdi, r12
    rdi = v3138;

    // 0x141131dbd: xor rdi, rax
    rdi = v3258;

    // 0x141131dc4: mov rcx, rdi
    rcx = v3269;

    // 0x141131dcb: mov rbx, rdi
    rbx = v3269;

    // 0x141131df6: mov rbx, r12
    rbx = v3138;

    // 0x141131df9: xor rbx, rdi
    rbx = v3325;

    // 0x141131e00: mov rcx, rbx
    rcx = v3336;

    // 0x141131e07: mov r15, rbx
    r15 = v3336;

    // 0x141131e54: sub r8, rax
    r8 = v3459;

    // 0x141131e57: mov r11, qword ptr [rbp - 8]
    r11 = v2792;

    // 0x141131e5e: add r14, rax
    r14 = v3477;

    // 0x141131e61: imul r8, qword ptr [rbp - 0x10]
    r8 = v3467;

    // 0x141131e69: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x141131e70: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141131e7a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141131e85: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141131e8d: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141131e9b: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141131ea9: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141131eb7: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141131ec5: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141131eef: mov r15, qword ptr [rax + 0x170]
    r15 = v2049;

    // 0x141131ef6: mov rax, qword ptr [rbp - 0x20]
    rax = v2940;

    // 0x141131f20: mov rsi, rcx
    rsi = v3656;

    // 0x141131f42: mov rdx, rsi
    rdx = v3680;

    // 0x141131f5c: mov r9, rdx
    r9 = v3750;

    // 0x141131fc9: add rax, rdx
    rax = v3945;

    // 0x141131fdf: mov r10, rax
    r10 = v3955;

    // 0x1411320aa: mov rax, rsi
    rax = v4341;

    // 0x1411320be: mov rdi, rsi
    rdi = v4367;

    // 0x141132108: mov r9, rdi
    r9 = v4508;

    // 0x14113211c: imul rax, r15
    rax = t1;

    // 0x14113212a: mov r8, r11
    r8 = v3475;

    // 0x14113213b: add rdx, rax
    rdx = t2;

    // 0x141132148: add rcx, rax
    rcx = t3;

    // 0x141132155: mov r11, qword ptr [rbp - 0x58]
    r11 = v2794;

    // 0x14113215c: sub rdx, rsi
    rdx = t4;

    // 0x14113215f: sub rcx, rsi
    rcx = t5;

    // 0x141132184: imul rdi, r15
    rdi = t6;

    // 0x14113218c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3440;

    // 0x141132194: sub rcx, rdx
    rcx = v4595;

    // 0x14113219b: add rsi, rdi
    rsi = t7;

    // 0x14113219e: add rsi, rdx
    rsi = v4659;

    // 0x1411321af: mov rax, qword ptr [rbp - 0x10]
    rax = v2847;

    // 0x1411321b3: imul rcx, rax
    rcx = v4649;

    // 0x1411321bb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3641;

    // 0x1411321de: or rsi, rcx
    rsi = v4698;

    // 0x1411321e1: mov rcx, r13
    rcx = v4546;

    // 0x1411321e4: sub rcx, rsi
    rcx = v4742;

    // 0x1411321eb: mov r13, rbx
    r13 = v4643;

    // 0x1411321ee: mov rdx, r10
    rdx = v4558;

    // 0x1411321f1: sub rdx, rsi
    rdx = v4758;

    // 0x1411321f8: sub rdx, rcx
    rdx = v4760;

    // 0x1411321fb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3014;

    // 0x141132206: mov r8, r9
    r8 = v4515;

    // 0x14113221d: mov r12, rdi
    r12 = v4690;

    // 0x141132228: imul rdx, rax
    rdx = v4770;

    // 0x1411322c4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2970;

    // 0x1411322d7: sub rdx, rsi
    rdx = v5081;

    // 0x1411322de: add rcx, rsi
    rcx = v5101;

    // 0x1411322e1: imul rdx, rax
    rdx = v5093;

    // 0x14113232b: mov r12, qword ptr [rbp - 0x68]
    r12 = v4628;

    // 0x14113232f: mov rdi, r12
    rdi = v5224;

    // 0x141132332: xor rdi, rsi
    rdi = t8;

    // 0x141132335: imul rdi, rsi
    rdi = t9;

    // 0x141132339: mov rcx, rdi
    rcx = v5235;

    // 0x14113233c: shr rcx, 0x3c
    rcx = t10;

    // 0x141132340: mov rdx, rdi
    rdx = v5235;

    // 0x141132343: shr rdx, 0x20
    rdx = t11;

    // 0x141132347: shr rdx, cl
    rdx = t12;

    // 0x14113234e: xor rdx, rdi
    rdx = t13;

    // 0x141132351: imul rdx, rsi
    rdx = t14;

    // 0x14113235f: mov rdi, r12
    rdi = v5224;

    // 0x141132362: xor rdi, rsi
    rdi = t15;

    // 0x141132365: imul rdi, rsi
    rdi = t16;

    // 0x141132369: mov rcx, rdi
    rcx = v5294;

    // 0x14113236c: shr rcx, 0x3c
    rcx = t17;

    // 0x141132370: mov rbx, rdi
    rbx = v5294;

    // 0x141132373: shr rbx, 0x20
    rbx = t18;

    // 0x141132377: shr rbx, cl
    rbx = t19;

    // 0x14113237a: xor rbx, rdi
    rbx = t20;

    // 0x14113237d: imul rbx, rsi
    rbx = t21;

    // 0x141132381: xor rdx, rbx
    rdx = t22;

    // 0x14113238e: xor r10, rdx
    r10 = t23;

    // 0x14113239b: mov rsi, r12
    rsi = v5224;

    // 0x14113239e: xor rsi, rdx
    rsi = t24;

    // 0x1411323a1: imul rsi, rdx
    rsi = t25;

    // 0x1411323a5: mov rcx, rsi
    rcx = v5361;

    // 0x1411323a8: shr rcx, 0x3c
    rcx = t26;

    // 0x1411323ac: mov rdi, rsi
    rdi = v5361;

    // 0x1411323af: shr rdi, 0x20
    rdi = t27;

    // 0x1411323b3: shr rdi, cl
    rdi = t28;

    // 0x1411323b6: xor rdi, rsi
    rdi = t29;

    // 0x1411323b9: imul rdi, rdx
    rdi = t30;

    // 0x1411323bd: xor rdi, rbx
    rdi = t31;

    // 0x1411323cc: xor rsi, rdi
    rsi = t32;

    // 0x1411323cf: sete cl
    rcx = t33;

    // 0x1411323d2: mov r15, rcx
    r15 = v5424;

    // 0x1411323df: mov rdi, r12
    rdi = v5224;

    // 0x1411323e2: xor rdi, rdx
    rdi = t34;

    // 0x1411323e5: imul rdi, rdx
    rdi = t35;

    // 0x1411323e9: mov rcx, rdi
    rcx = v5439;

    // 0x1411323ec: shr rcx, 0x3c
    rcx = t36;

    // 0x1411323f0: mov r9, rdi
    r9 = v5439;

    // 0x1411323f3: shr r9, 0x20
    r9 = t37;

    // 0x1411323f7: shr r9, cl
    r9 = t38;

    // 0x1411323fa: xor r9, rdi
    r9 = t39;

    // 0x1411323fd: imul r9, rdx
    r9 = t40;

    // 0x141132401: xor r9, rbx
    r9 = t41;

    // 0x14113240e: xor rdx, r9
    rdx = t42;

    // 0x141132411: or rsi, r10
    rsi = t43;

    // 0x141132414: or rsi, rdx
    rsi = t44;

    // 0x141132417: setne cl
    rcx = t45;

    // 0x14113241d: mov rax, r13
    rax = v4756;

    // 0x141132420: or sil, cl
    rsi = t46;

    // 0x141132423: movzx esi, sil
    rsi = t47;

    // 0x141132427: imul rsi, r14
    rsi = t48;

    // 0x14113243c: sub rcx, rsi
    rcx = t49;

    // 0x141132449: add rdi, rcx
    rdi = t50;

    // 0x14113244c: add rsi, qword ptr [rbp - 0x20]
    rsi = t51;

    // 0x141132450: mov r13, qword ptr [rbp - 8]
    r13 = v2792;

    // 0x141132454: mov rcx, r13
    rcx = v5573;

    // 0x14113246e: mov r8, r11
    r8 = v4578;

    // 0x141132481: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5557;

    // 0x141132489: or rdx, r10
    rdx = t52;

    // 0x141132490: sete r9b
    r9 = t53;

    // 0x141132494: and r15d, r9d
    r15 = t54;

    // 0x14113249e: or rax, r15
    rax = v5639;

    // 0x1411324a1: imul r11, rax
    r11 = t55;

    // 0x1411324a5: mov r9, rax
    r9 = v5654;

    // 0x1411324b3: mov rsi, rdx
    rsi = v5678;

    // 0x1411324b6: mov rax, r14
    rax = v5577;

    // 0x1411324bc: mov r14, rsi
    r14 = v5684;

    // 0x1411324bf: sub r14, r11
    r14 = t56;

    // 0x1411324c2: add r11, rax
    r11 = t57;

    // 0x1411324cc: imul rcx, r9
    rcx = t58;

    // 0x1411324d0: add rax, rcx
    rax = t59;

    // 0x1411324da: sub rsi, rcx
    rsi = t60;

    // 0x1411324dd: mov r11, rsi
    r11 = v5744;

    // 0x1411324ea: mov rcx, r8
    rcx = v5596;

    // 0x1411324f0: mov rsi, r13
    rsi = v5573;

    // 0x14113251d: xor r12, rdx
    r12 = t61;

    // 0x141132520: imul r12, rdx
    r12 = t62;

    // 0x141132524: mov rcx, r12
    rcx = v5811;

    // 0x141132527: shr rcx, 0x3c
    rcx = t63;

    // 0x14113252b: mov rdi, r12
    rdi = v5811;

    // 0x14113252e: shr rdi, 0x20
    rdi = t64;

    // 0x141132532: shr rdi, cl
    rdi = t65;

    // 0x141132550: xor rdi, r12
    rdi = t66;

    // 0x141132553: imul rdi, rdx
    rdi = t67;

    // 0x141132561: mov r13, r10
    r13 = v5634;

    // 0x141132564: mov rdx, r10
    rdx = v5634;

    // 0x141132567: xor rdx, rax
    rdx = v5880;

    // 0x14113256e: mov rcx, rdx
    rcx = v5893;

    // 0x141132575: mov rsi, rdx
    rsi = v5893;

    // 0x14113257f: xor rdi, rbx
    rdi = t68;

    // 0x141132582: mov r10, rdi
    r10 = v5922;

    // 0x141132596: mov r9, r13
    r9 = v5882;

    // 0x141132599: xor r9, rdx
    r9 = v5942;

    // 0x1411325a0: mov rcx, r9
    rcx = v5953;

    // 0x1411325a7: mov rax, r9
    rax = v5953;

    // 0x1411325b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2847;

    // 0x1411325bc: imul r14, rcx
    r14 = v5694;

    // 0x1411325c7: imul r11, rcx
    r11 = v5752;

    // 0x1411325d2: imul r8, rcx
    r8 = v5785;

    // 0x1411325e7: add rdi, r10
    rdi = t69;

    // 0x1411325ea: mov rdx, r10
    rdx = v5929;

    // 0x1411325f8: imul rdi, r15
    rdi = t70;

    // 0x14113261b: mov r9, r13
    r9 = v5882;

    // 0x14113261e: xor r9, rsi
    r9 = v6104;

    // 0x141132625: mov rcx, r9
    rcx = v6115;

    // 0x14113262c: mov r10, r9
    r10 = v6115;

    // 0x14113265d: mov r10, r13
    r10 = v5882;

    // 0x141132660: xor r10, r9
    r10 = v6181;

    // 0x141132667: mov rcx, r10
    rcx = v6192;

    // 0x14113266e: mov r11, r10
    r11 = v6192;

    // 0x141132699: and ebx, r15d
    rbx = t71;

    // 0x14113269c: and ecx, ebx
    rcx = t72;

    // 0x14113269e: mov r8, rcx
    r8 = v6269;

    // 0x1411326af: mov r9, r13
    r9 = v5882;

    // 0x1411326b2: xor r9, rsi
    r9 = v6289;

    // 0x1411326b9: mov rcx, r9
    rcx = v6300;

    // 0x1411326c0: mov r10, r9
    r10 = v6300;

    // 0x1411326cd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2794;

    // 0x1411326e4: add rdx, r10
    rdx = t73;

    // 0x1411326ee: mov rax, rdx
    rax = v6368;

    // 0x1411326f1: sub rax, rdi
    rax = t74;

    // 0x1411326fe: add rcx, rax
    rcx = t75;

    // 0x141132701: mov rbx, rcx
    rbx = v6399;

    // 0x14113270e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3611;

    // 0x141132715: mov rax, rdx
    rax = v6411;

    // 0x141132718: xor rax, r9
    rax = v6409;

    // 0x14113271f: mov rcx, rax
    rcx = v6422;

    // 0x141132726: mov rsi, rax
    rsi = v6422;

    // 0x14113273d: mov r11, rdx
    r11 = v6411;

    // 0x141132740: xor r11, r10
    r11 = v6458;

    // 0x141132747: mov rcx, r11
    rcx = v6469;

    // 0x14113274e: mov rax, r11
    rax = v6469;

    // 0x141132770: mov r10, rdx
    r10 = v6411;

    // 0x141132773: xor r10, r9
    r10 = v6520;

    // 0x14113277a: mov rcx, r10
    rcx = v6531;

    // 0x141132781: mov r11, r10
    r11 = v6531;

    // 0x1411327af: imul rbx, r8
    rbx = t76;

    // 0x1411327ca: mov r10, rdx
    r10 = v6411;

    // 0x1411327cd: xor r10, r9
    r10 = v6627;

    // 0x1411327d4: mov rcx, r10
    rcx = v6638;

    // 0x1411327db: mov r11, r10
    r11 = v6638;

    // 0x141132806: mov r8, rcx
    r8 = v6699;

    // 0x141132817: mov r9, rdx
    r9 = v6411;

    // 0x14113281a: xor r9, rsi
    r9 = v6719;

    // 0x141132821: mov rcx, r9
    rcx = v6730;

    // 0x141132828: mov rdx, r9
    rdx = v6730;

    // 0x141132843: mov rax, qword ptr [rbp - 0x108]
    rax = v3507;

    // 0x14113284a: add rax, rdi
    rax = t77;

    // 0x141132851: add rdi, rbx
    rdi = t78;

    // 0x141132854: mov rax, rdx
    rax = v6770;

    // 0x141132857: sub rax, rdi
    rax = t79;

    // 0x14113285a: mov rbx, rdi
    rbx = v6809;

    // 0x141132867: add rdx, rax
    rdx = t80;

    // 0x141132874: mov r14, qword ptr [rbp - 0x30]
    r14 = v3641;

    // 0x141132878: mov rax, r14
    rax = v6841;

    // 0x14113287b: xor rax, rsi
    rax = v6839;

    // 0x141132882: mov rcx, rax
    rcx = v6852;

    // 0x141132889: mov r9, rax
    r9 = v6852;

    // 0x14113289d: mov r15, r14
    r15 = v6841;

    // 0x1411328a0: xor r15, r11
    r15 = v6881;

    // 0x1411328a7: mov rcx, r15
    rcx = v6892;

    // 0x1411328ae: mov r10, r15
    r10 = v6892;

    // 0x1411328e0: mov r9, r14
    r9 = v6841;

    // 0x1411328e3: xor r9, rax
    r9 = v6959;

    // 0x1411328ea: mov rcx, r9
    rcx = v6970;

    // 0x1411328f1: mov r15, r9
    r15 = v6970;

    // 0x14113291c: mov r9, r14
    r9 = v6841;

    // 0x14113291f: xor r9, rax
    r9 = v7026;

    // 0x141132926: mov rcx, r9
    rcx = v7037;

    // 0x14113292d: mov r15, r9
    r15 = v7037;

    // 0x141132937: or r11, rsi
    r11 = v6952;

    // 0x141132959: add rbx, rdx
    rbx = v6827;

    // 0x141132966: sub r9, rbx
    r9 = t81;

    // 0x141132969: add r9, 0x122f8
    r9 = t82;

    // 0x141132970: mov r8, qword ptr [rbp - 0x60]
    r8 = v3440;

    // 0x14113297a: or rax, r11
    rax = v7066;

    // 0x14113298a: mov rsi, r14
    rsi = v6841;

    // 0x14113298d: xor rsi, rax
    rsi = v7163;

    // 0x141132994: mov rcx, rsi
    rcx = v7174;

    // 0x14113299b: mov r11, rsi
    r11 = v7174;

    // 0x1411329b6: mov rax, r11
    rax = v7214;

    // 0x1411329b9: sub rax, rbx
    rax = t83;

    // 0x1411329bc: sub rax, r9
    rax = v7234;

    // 0x1411329c9: add r10, rax
    r10 = t84;

    // 0x1411329e8: sub r12, rbx
    r12 = t85;

    // 0x1411329eb: sub r12, r11
    r12 = v7286;

    // 0x1411329f8: mov rax, r13
    rax = v5882;

    // 0x1411329fb: xor rax, rsi
    rax = v7302;

    // 0x141132a02: mov rcx, rax
    rcx = v7313;

    // 0x141132a09: mov r15, rax
    r15 = v7313;

    // 0x141132a20: mov r8, r13
    r8 = v5882;

    // 0x141132a23: xor r8, rdx
    r8 = v7349;

    // 0x141132a2a: mov rcx, r8
    rcx = v7360;

    // 0x141132a31: mov rax, r8
    rax = v7360;

    // 0x141132a53: mov rsi, r13
    rsi = v5882;

    // 0x141132a56: xor rsi, rdx
    rsi = v7411;

    // 0x141132a5d: mov rcx, rsi
    rcx = v7422;

    // 0x141132a64: mov r8, rsi
    r8 = v7422;

    // 0x141132a92: mov r14, qword ptr [rbp - 0x58]
    r14 = v2794;

    // 0x141132a99: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2847;

    // 0x141132aa3: imul r12, rdx
    r12 = v7294;

    // 0x141132ab7: mov rsi, r13
    rsi = v5882;

    // 0x141132aba: xor rsi, rdx
    rsi = v7524;

    // 0x141132ac1: mov rcx, rsi
    rcx = v7535;

    // 0x141132ac8: mov r8, rsi
    r8 = v7535;

    // 0x141132afa: mov r8, rcx
    r8 = v7605;

    // 0x141132b07: mov rdx, r13
    rdx = v5882;

    // 0x141132b0a: xor rdx, rax
    rdx = v7614;

    // 0x141132b11: mov rcx, rdx
    rcx = v7625;

    // 0x141132b18: mov rsi, rdx
    rsi = v7625;

    // 0x141132b33: mov rax, rsi
    rax = v7665;

    // 0x141132b36: sub rax, rbx
    rax = t86;

    // 0x141132b39: sub rax, r9
    rax = v7685;

    // 0x141132b3c: sub rax, r10
    rax = v7693;

    // 0x141132b3f: sub rax, r12
    rax = t87;

    // 0x141132b4c: add rdi, rax
    rdi = t88;

    // 0x141132b4f: mov rax, qword ptr [rbp - 8]
    rax = v6596;

    // 0x141132b53: add rax, qword ptr [rbp - 0x80]
    rax = t89;

    // 0x141132b57: add rax, qword ptr [rbp - 0x70]
    rax = v7729;

    // 0x141132b5b: add rax, r11
    rax = v7737;

    // 0x141132b5e: add rax, r12
    rax = t90;

    // 0x141132b61: mov r9, rax
    r9 = v7753;

    // 0x141132b68: mov r12, r8
    r12 = v7612;

    // 0x141132b6b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2999;

    // 0x141132b72: mov rcx, r8
    rcx = v7769;

    // 0x141132b83: mov rax, rcx
    rax = v7773;

    // 0x141132b89: mov rsi, rax
    rsi = v7784;

    // 0x141132b8c: add r9, rdi
    r9 = v7761;

    // 0x141132bb5: add rax, rsi
    rax = v7789;

    // 0x141132be7: mov rcx, rax
    rcx = v7838;

    // 0x141132bf2: mov r10, rax
    r10 = v7838;

    // 0x141132c26: mov r8, rax
    r8 = v7838;

    // 0x141132c83: mov rsi, rax
    rsi = v8187;

    // 0x141132c9b: or rax, r12
    rax = v7767;

    // 0x141132c9e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3520;

    // 0x141132ca5: sub rcx, rsi
    rcx = t91;

    // 0x141132cb0: mov r8, rcx
    r8 = v8255;

    // 0x141132cb3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3533;

    // 0x141132cb7: mov rax, qword ptr [rbp - 0x30]
    rax = v3641;

    // 0x141132cbb: sub rcx, rax
    rcx = v8261;

    // 0x141132cbe: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5654;

    // 0x141132cc2: or rdi, qword ptr [rbp - 0x48]
    rdi = v8273;

    // 0x141132cc6: or rdi, qword ptr [rbp - 0x20]
    rdi = t92;

    // 0x141132cca: imul rdi, rcx
    rdi = t93;

    // 0x141132cce: mov r9, r13
    r9 = v5882;

    // 0x141132cd1: sub r9, rax
    r9 = v8293;

    // 0x141132cd4: add rax, rdi
    rax = v8289;

    // 0x141132cd7: sub r9, rdi
    r9 = t94;

    // 0x141132cda: sub rcx, rdi
    rcx = t95;

    // 0x141132cdd: imul r9, qword ptr [rbp - 0x18]
    r9 = v8311;

    // 0x141132ce2: add rax, r9
    rax = t96;

    // 0x141132ce5: sub rcx, r9
    rcx = t97;

    // 0x141132cec: add rcx, rax
    rcx = v8331;

    // 0x141132cf3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4813;

    // 0x141132cfa: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4784;

    // 0x141132d07: mov rdi, rax
    rdi = v8370;

    // 0x141132d0c: mov rax, rcx
    rax = v8374;

    // 0x141132d12: add r8, rsi
    r8 = v8194;

    // 0x141132d3b: or rax, rdx
    rax = v8464;

    // 0x141132d5d: mov r8, qword ptr [rbp - 0x68]
    r8 = v4628;

    // 0x141132d61: mov rdi, r8
    rdi = v8497;

    // 0x141132d64: xor rdi, rsi
    rdi = t98;

    // 0x141132d67: imul rdi, rsi
    rdi = t99;

    // 0x141132d6b: mov rcx, rdi
    rcx = v8508;

    // 0x141132d6e: shr rcx, 0x3c
    rcx = t100;

    // 0x141132d72: mov rdx, rdi
    rdx = v8508;

    // 0x141132d75: shr rdx, 0x20
    rdx = t101;

    // 0x141132d79: shr rdx, cl
    rdx = t102;

    // 0x141132d8e: xor rdx, rdi
    rdx = t103;

    // 0x141132d91: imul rdx, rsi
    rdx = t104;

    // 0x141132d9f: mov rdi, r8
    rdi = v8497;

    // 0x141132da2: xor rdi, rsi
    rdi = t105;

    // 0x141132da5: imul rdi, rsi
    rdi = t106;

    // 0x141132da9: mov rcx, rdi
    rcx = v8576;

    // 0x141132dac: shr rcx, 0x3c
    rcx = t107;

    // 0x141132db0: mov rax, rdi
    rax = v8576;

    // 0x141132db3: shr rax, 0x20
    rax = t108;

    // 0x141132db7: shr rax, cl
    rax = t109;

    // 0x141132dba: xor rax, rdi
    rax = t110;

    // 0x141132dbd: imul rax, rsi
    rax = t111;

    // 0x141132dc1: mov r9d, edx
    r9 = t112;

    // 0x141132dc4: xor r9d, eax
    r9 = t113;

    // 0x141132dc7: xor rax, rdx
    rax = t114;

    // 0x141132dd4: xor rcx, rax
    rcx = t115;

    // 0x141132de1: add r10, rcx
    r10 = t116;

    // 0x141132de9: mov esi, r9d
    rsi = t113;

    // 0x141132dec: xor sil, 0xf9
    rsi = t117;

    // 0x141132df0: add sil, 0xa3
    rsi = t118;

    // 0x141132df7: or cl, sil
    rcx = t119;

    // 0x141132dfa: lea edi, [r10 + rsi]
    rdi = t120;

    // 0x141132dfe: mov ebx, edi
    rbx = t120;

    // 0x141132e00: sub dil, cl
    rdi = t121;

    // 0x141132e09: and bl, 0x1f
    rbx = t122;

    // 0x141132e0c: mov edx, esi
    rdx = t123;

    // 0x141132e0e: shr dl, 5
    rdx = t124;

    // 0x141132e18: or r8b, dl
    r8 = t125;

    // 0x141132e1d: adc r10b, dl
    r10 = t126;

    // 0x141132e20: and dil, 0x1f
    rdi = t121;

    // 0x141132e3f: xor rcx, rax
    rcx = t127;

    // 0x141132e4c: add rdi, rcx
    rdi = t128;

    // 0x141132e4f: mov r8, rdi
    r8 = v8813;

    // 0x141132e63: xor rcx, rax
    rcx = t129;

    // 0x141132e70: add rax, rcx
    rax = t130;

    // 0x141132e73: mov ecx, r9d
    rcx = t113;

    // 0x141132e76: xor cl, 0x8c
    rcx = t131;

    // 0x141132e79: add cl, 6
    rcx = t132;

    // 0x141132e7c: mov r14, qword ptr [rbp - 0x90]
    r14 = v3682;

    // 0x141132e83: lea edi, [rcx + r14]
    rdi = t133;

    // 0x141132e87: mov r10d, edi
    r10 = t133;

    // 0x141132e8a: lea ebx, [rdi + rsi]
    rbx = t134;

    // 0x141132e8d: or dil, sil
    rdi = t135;

    // 0x141132e90: mov r11d, ebx
    r11 = t134;

    // 0x141132e93: sub bl, dil
    rbx = t136;

    // 0x141132e96: mov esi, r9d
    rsi = t113;

    // 0x141132e99: xor esi, 0x619654ea
    rsi = t137;

    // 0x141132ea6: add esi, 0xa3c7aca
    rsi = t138;

    // 0x141132eac: shr esi, 0x15
    rsi = t139;

    // 0x141132ebb: mov rsi, r8
    rsi = v8821;

    // 0x141132ebe: and rsi, r13
    rsi = t140;

    // 0x141132ec8: mov r8d, r9d
    r8 = t113;

    // 0x141132ecb: mov r12, r9
    r12 = v8620;

    // 0x141132ece: xor r8d, 0x2e6eeb45
    r8 = t141;

    // 0x141132ed5: lea esi, [r8 - 0x7b843d9f]
    rsi = t142;

    // 0x141132edc: mov edi, esi
    rdi = t142;

    // 0x141132ee4: and edi, r9d
    rdi = t143;

    // 0x141132ee7: mov r9, rax
    r9 = v8845;

    // 0x141132eea: and r9, r13
    r9 = t144;

    // 0x141132eed: and r10b, 0x1f
    r10 = t145;

    // 0x141132ef1: and r11b, 0x1f
    r11 = t146;

    // 0x141132ef5: shr cl, 5
    rcx = t147;

    // 0x141132efb: adc cl, 0
    rcx = t148;

    // 0x141132efe: mov r14d, ecx
    r14 = t149;

    // 0x141132f01: or r14b, dl
    r14 = t150;

    // 0x141132f07: adc cl, dl
    rcx = t151;

    // 0x141132f09: and bl, 0x1f
    rbx = t152;

    // 0x141132f0f: sbb cl, r14b
    rcx = t153;

    // 0x141132f12: shl cl, 5
    rcx = t154;

    // 0x141132f15: or cl, bl
    rcx = t155;

    // 0x141132f17: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3750;

    // 0x141132f8d: shr rax, 0x15
    rax = t156;

    // 0x141132f96: and rax, rcx
    rax = t157;

    // 0x141132fa4: add rdx, rax
    rdx = v9290;

    // 0x141132fab: add rdx, r10
    rdx = v9301;

    // 0x141132fae: lea eax, [rdx + r8]
    rax = t141;

    // 0x141132fb2: add eax, 0x847bc261
    rax = t158;

    // 0x141132fb7: mov ecx, eax
    rcx = t158;

    // 0x141132fb9: and ecx, r14d
    rcx = t159;

    // 0x141132fbc: mov r8, rcx
    r8 = v9342;

    // 0x141132fca: mov ecx, r12d
    rcx = t113;

    // 0x141132fcd: xor cl, 0xc5
    rcx = t160;

    // 0x141132fd0: add cl, 0xcc
    rcx = t161;

    // 0x141132fd3: shr esi, 0x15
    rsi = t162;

    // 0x141132fdd: adc dx, si
    rdx = t163;

    // 0x141132fe0: mov r13d, edx
    r13 = t164;

    // 0x141132fe3: shl r13d, 0x15
    r13 = t165;

    // 0x141132fe7: or r13d, r8d
    r13 = t166;

    // 0x141132fea: shr r13d, cl
    r13 = t167;

    // 0x141132fed: lea edi, [rax + r13]
    rdi = t168;

    // 0x141132ff1: and eax, r13d
    rax = t169;

    // 0x141132ff4: add eax, eax
    rax = t170;

    // 0x141132ff6: mov r15d, edi
    r15 = t168;

    // 0x141132ff9: sub edi, eax
    rdi = t171;

    // 0x141133000: mov eax, edi
    rax = t171;

    // 0x141133002: and eax, ecx
    rax = t172;

    // 0x141133009: mov ecx, r12d
    rcx = t113;

    // 0x14113300c: xor cl, 0x38
    rcx = t173;

    // 0x14113300f: add cl, 0x5c
    rcx = t174;

    // 0x141133012: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2794;

    // 0x141133027: shl r11d, cl
    r11 = t175;

    // 0x14113302a: and ebx, r11d
    rbx = t176;

    // 0x14113302d: mov esi, r11d
    rsi = t175;

    // 0x141133035: and esi, ecx
    rsi = t177;

    // 0x141133037: mov r12d, esi
    r12 = t177;

    // 0x14113303a: mov esi, edi
    rsi = t171;

    // 0x14113303c: and esi, ecx
    rsi = t178;

    // 0x14113303e: mov r10d, r11d
    r10 = t175;

    // 0x141133041: shr r10d, 0x14
    r10 = t179;

    // 0x141133045: mov r9d, r10d
    r9 = t179;

    // 0x141133048: and r9d, ecx
    r9 = t180;

    // 0x14113304b: imul r9d, esi
    r9 = t181;

    // 0x141133053: mov r14d, esi
    r14 = t178;

    // 0x141133056: mov r8d, esi
    r8 = t178;

    // 0x141133060: imul r8d, r12d
    r8 = t182;

    // 0x141133064: shr eax, 0xa
    rax = t183;

    // 0x141133067: mov r9d, eax
    r9 = t183;

    // 0x14113306a: imul r9d, r12d
    r9 = t184;

    // 0x14113306e: mov ecx, r9d
    rcx = t184;

    // 0x141133071: shl ecx, 0xa
    rcx = t185;

    // 0x141133074: add ecx, r8d
    rcx = t186;

    // 0x141133077: mov r12d, ebx
    r12 = t176;

    // 0x14113307a: shr r12d, 0xa
    r12 = t187;

    // 0x14113307e: imul r14d, r12d
    r14 = t188;

    // 0x141133089: mov ebx, r14d
    rbx = t188;

    // 0x14113308c: mov esi, r14d
    rsi = t188;

    // 0x14113308f: shl ebx, 0xa
    rbx = t189;

    // 0x141133092: add ebx, ecx
    rbx = t190;

    // 0x141133094: mov r14d, ecx
    r14 = t186;

    // 0x14113309c: and r14d, ecx
    r14 = t191;

    // 0x1411330a3: and ecx, ebx
    rcx = t192;

    // 0x1411330ab: and ebx, edi
    rbx = t193;

    // 0x1411330ad: add ebx, ebx
    rbx = t194;

    // 0x1411330af: mov r14d, edi
    r14 = t171;

    // 0x1411330b5: sub r14d, ebx
    r14 = t195;

    // 0x1411330b8: imul r10d, eax
    r10 = t196;

    // 0x1411330bc: mov ecx, eax
    rcx = t183;

    // 0x1411330be: mov ebx, r13d
    rbx = t167;

    // 0x1411330c6: and ebx, eax
    rbx = t197;

    // 0x1411330c8: and r15d, eax
    r15 = t198;

    // 0x1411330d2: mov r15d, edi
    r15 = t171;

    // 0x1411330d5: and r15d, eax
    r15 = t199;

    // 0x1411330d8: imul ecx, r12d
    rcx = t200;

    // 0x1411330dc: mov eax, r11d
    rax = t175;

    // 0x1411330df: shr eax, 0x1e
    rax = t201;

    // 0x1411330e2: imul eax, edi
    rax = t202;

    // 0x1411330e5: shr esi, 0xa
    rsi = t203;

    // 0x1411330ee: shr r9d, 0xa
    r9 = t204;

    // 0x1411330f8: seta sil
    rsi = t205;

    // 0x1411330fc: mov r8d, esi
    r8 = t206;

    // 0x1411330ff: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9342;

    // 0x141133106: shr esi, 0x14
    rsi = t207;

    // 0x141133109: lea esi, [rsi + rdx*2]
    rsi = t208;

    // 0x14113310c: mov r12d, r13d
    r12 = t167;

    // 0x14113310f: shr r13d, 0x14
    r13 = t209;

    // 0x141133113: and r13d, esi
    r13 = t210;

    // 0x141133116: mov edi, r15d
    rdi = t199;

    // 0x141133119: shr edi, 0x14
    rdi = t211;

    // 0x14113311c: shr r12d, 0x15
    r12 = t212;

    // 0x141133120: mov esi, dword ptr [rbp - 0xcc]
    rsi = t198;

    // 0x141133129: adc r13w, 0
    r13 = t213;

    // 0x141133130: adc r12w, dx
    r12 = t214;

    // 0x141133134: sub r12d, r13d
    r12 = t215;

    // 0x141133137: lea r13d, [rdi + r12*2]
    r13 = t216;

    // 0x141133140: and edx, r13d
    rdx = t217;

    // 0x141133143: imul edx, dword ptr [rbp - 0xd8]
    rdx = t218;

    // 0x14113314a: mov ebx, edx
    rbx = t218;

    // 0x14113314c: mov edx, r13d
    rdx = t216;

    // 0x14113314f: and edx, 0xfff
    rdx = t219;

    // 0x141133155: mov esi, edx
    rsi = t219;

    // 0x141133157: shr esi, 0xa
    rsi = t220;

    // 0x14113315a: imul esi, r11d
    rsi = t221;

    // 0x14113315e: imul edx, dword ptr [rbp - 0xd0]
    rdx = t222;

    // 0x141133165: add eax, r10d
    rax = t223;

    // 0x141133168: add eax, edx
    rax = t224;

    // 0x14113316a: add eax, esi
    rax = t225;

    // 0x14113316c: add ecx, dword ptr [rbp - 0x24]
    rcx = t226;

    // 0x14113316f: add ecx, dword ptr [rbp - 0xd4]
    rcx = t227;

    // 0x141133175: add ecx, r9d
    rcx = t228;

    // 0x141133178: shl eax, 0xa
    rax = t229;

    // 0x14113317b: mov edx, dword ptr [rbp - 0x90]
    rdx = t192;

    // 0x141133184: adc ecx, r8d
    rcx = t230;

    // 0x141133187: add eax, ebx
    rax = t231;

    // 0x141133189: add eax, ecx
    rax = t232;

    // 0x14113318b: mov ebx, eax
    rbx = t232;

    // 0x14113318d: shl ebx, 0x14
    rbx = t233;

    // 0x141133190: or ebx, edx
    rbx = t234;

    // 0x141133192: mov edx, eax
    rdx = t232;

    // 0x141133194: and eax, r13d
    rax = t235;

    // 0x141133197: add r14d, ebx
    r14 = t236;

    // 0x14113319a: mov r8d, ebx
    r8 = t234;

    // 0x14113319d: add ebx, dword ptr [rbp - 0x28]
    rbx = t237;

    // 0x1411331a6: and r8d, r9d
    r8 = t238;

    // 0x1411331a9: mov esi, r14d
    rsi = t236;

    // 0x1411331ac: and esi, r9d
    rsi = t239;

    // 0x1411331af: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8966;

    // 0x1411331b3: xor cl, 0x50
    rcx = t240;

    // 0x1411331b6: add cl, 0x46
    rcx = t241;

    // 0x1411331b9: shr edx, 1
    rdx = t242;

    // 0x1411331bb: and ebx, r9d
    rbx = t243;

    // 0x1411331c6: adc ax, 0
    rax = t244;

    // 0x1411331cd: mov r8, qword ptr [rbp - 0x160]
    r8 = v5702;

    // 0x1411331d4: mov r9, qword ptr [rbp - 0x140]
    r9 = v5995;

    // 0x1411331df: adc dx, r12w
    rdx = t245;

    // 0x1411331e3: sub edx, eax
    rdx = t246;

    // 0x1411331e5: mov r8d, edx
    r8 = t246;

    // 0x1411331e8: shl r8d, 0x15
    r8 = t247;

    // 0x1411331ec: or r8d, esi
    r8 = t248;

    // 0x1411331ef: shr r8d, cl
    r8 = t249;

    // 0x1411331f2: mov rax, qword ptr [rbp - 0x168]
    rax = v5725;

    // 0x1411331f9: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6010;

    // 0x14113320a: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5850;

    // 0x141133211: mov r9, qword ptr [rbp - 0x150]
    r9 = v6025;

    // 0x14113321c: lea ecx, [r8 + r14]
    rcx = t250;

    // 0x141133220: and r14d, r8d
    r14 = t251;

    // 0x141133223: add r14d, r14d
    r14 = t252;

    // 0x141133226: mov ebx, ecx
    rbx = t250;

    // 0x141133228: sub ecx, r14d
    rcx = t253;

    // 0x14113322b: mov eax, esi
    rax = t239;

    // 0x14113322d: shr eax, 0x14
    rax = t254;

    // 0x141133230: lea edi, [rax + rdx*2]
    rdi = t255;

    // 0x141133233: mov eax, r8d
    rax = t249;

    // 0x141133236: shr r8d, 0x14
    r8 = t256;

    // 0x14113323a: and r8d, edi
    r8 = t257;

    // 0x14113323d: and ebx, r10d
    rbx = t258;

    // 0x141133240: shr eax, 0x15
    rax = t259;

    // 0x141133243: and ecx, r10d
    rcx = t260;

    // 0x141133248: adc r8w, 0
    r8 = t261;

    // 0x14113324f: adc ax, dx
    rax = t262;

    // 0x141133252: sub eax, r8d
    rax = t263;

    // 0x141133255: mov edx, eax
    rdx = t263;

    // 0x141133257: shl edx, 0x15
    rdx = t264;

    // 0x14113325a: or edx, ecx
    rdx = t265;

    // 0x141133261: and eax, ecx
    rax = t266;

    // 0x141133263: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8813;

    // 0x14113326a: imul rax, rcx
    rax = t267;

    // 0x14113326e: shr rcx, 0x15
    rcx = t268;

    // 0x141133277: and rcx, rsi
    rcx = t269;

    // 0x14113327a: imul rcx, rdx
    rcx = t270;

    // 0x14113327e: and rdx, rsi
    rdx = t271;

    // 0x141133281: imul rdx, qword ptr [rbp - 0x128]
    rdx = t272;

    // 0x141133289: add rax, rcx
    rax = t273;

    // 0x14113328c: shl rax, 0x15
    rax = t274;

    // 0x141133290: add rax, rdx
    rax = t275;

    // 0x141133293: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8900;

    // 0x14113329a: lea edx, [rax + rcx]
    rdx = t276;

    // 0x14113329d: add edx, 0xa3c7aca
    rdx = t277;

    // 0x1411332a3: mov ecx, eax
    rcx = t278;

    // 0x1411332a5: shr rax, 0x15
    rax = t279;

    // 0x1411332ae: and ecx, edi
    rcx = t280;

    // 0x1411332b0: mov esi, edx
    rsi = t277;

    // 0x1411332b2: and esi, edi
    rsi = t281;

    // 0x1411332b6: adc ax, word ptr [rbp - 0xdc]
    rax = t282;

    // 0x1411332bd: mov ecx, edx
    rcx = t277;

    // 0x1411332bf: shr ecx, 8
    rcx = t283;

    // 0x1411332c7: and ecx, esi
    rcx = t284;

    // 0x1411332ce: and esi, eax
    rsi = t285;

    // 0x1411332d0: shr esi, 3
    rsi = t286;

    // 0x1411332d3: or ecx, esi
    rcx = t287;

    // 0x1411332d5: shl eax, 0xd
    rax = t288;

    // 0x1411332d8: or eax, ecx
    rax = t289;

    // 0x1411332da: mov ecx, edx
    rcx = t277;

    // 0x1411332dc: shl ecx, 8
    rcx = t290;

    // 0x1411332e4: and ecx, esi
    rcx = t291;

    // 0x1411332eb: and eax, esi
    rax = t292;

    // 0x1411332ed: or eax, ecx
    rax = t293;

    // 0x1411332ef: shl edx, 0x18
    rdx = t294;

    // 0x1411332f2: or edx, eax
    rdx = t295;

    // 0x1411332f4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2673;

    // 0x1411332fb: mov rax, qword ptr [rbp - 8]
    rax = v7791;

    // 0x141133302: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8784;

    // 0x141133306: shr edx, cl
    rdx = t295;

    // 0x141133308: mov rax, qword ptr [rbp - 0xb8]
    rax = v8403;

    // 0x141133313: mov rax, qword ptr [rbp - 0x38]
    rax = v8351;

    // 0x14113331b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4813;

    // 0x141133322: lea rax, [rdx + rcx]
    rax = t296;

    // 0x141133326: and edx, ecx
    rdx = t297;

    // 0x141133328: mov rsi, rcx
    rsi = v10756;

    // 0x14113332b: add edx, edx
    rdx = t298;

    // 0x14113332d: mov rcx, rax
    rcx = v10758;

    // 0x141133330: sub rcx, rdx
    rcx = t299;

    // 0x141133338: seta dl
    rdx = t300;

    // 0x14113333e: sbb edx, 0
    rdx = t301;

    // 0x141133341: shl rdx, 0x2a
    rdx = t302;

    // 0x14113334f: and rcx, r14
    rcx = t303;

    // 0x141133352: or rcx, rdx
    rcx = t304;

    // 0x14113335f: imul rdx, rcx
    rdx = t305;

    // 0x14113336d: imul rax, rcx
    rax = t306;

    // 0x141133371: mov r9, qword ptr [rbp - 0x78]
    r9 = v8539;

    // 0x141133375: add rdx, r9
    rdx = t307;

    // 0x141133378: mov r13, qword ptr [rbp - 0x50]
    r13 = v5639;

    // 0x14113337c: imul rdx, r13
    rdx = t308;

    // 0x141133380: mov r8, qword ptr [rbp - 0x88]
    r8 = v8480;

    // 0x141133387: add r8, rdx
    r8 = t309;

    // 0x14113338a: sub r9, rdx
    r9 = t310;

    // 0x14113338d: add rax, r9
    rax = t311;

    // 0x14113339a: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3572;

    // 0x1411333a1: imul rcx, rdi
    rcx = t312;

    // 0x1411333a5: add rcx, r9
    rcx = t313;

    // 0x1411333b2: imul rdx, rdi
    rdx = t314;

    // 0x1411333b6: add rdx, r9
    rdx = t315;

    // 0x1411333c3: imul rsi, rdi
    rsi = t316;

    // 0x1411333c7: add rsi, r9
    rsi = t317;

    // 0x1411333ca: add r9, rdi
    r9 = t318;

    // 0x1411333cd: mov r14, qword ptr [rbp - 0x20]
    r14 = v6269;

    // 0x1411333d1: imul rax, r14
    rax = t319;

    // 0x1411333d5: mov rdi, r8
    rdi = v10876;

    // 0x1411333d8: add rdi, rax
    rdi = t320;

    // 0x1411333db: sub rcx, rax
    rcx = t321;

    // 0x1411333de: sub rdx, rax
    rdx = t322;

    // 0x1411333e1: sub rsi, rax
    rsi = t323;

    // 0x1411333e4: sub r9, rax
    r9 = t324;

    // 0x1411333e7: mov r15, qword ptr [rbp - 0x48]
    r15 = v6699;

    // 0x1411333ef: add rdi, rcx
    rdi = v10960;

    // 0x1411333f2: sub rdx, rcx
    rdx = v10976;

    // 0x1411333f5: sub rsi, rcx
    rsi = v10984;

    // 0x1411333f8: sub r9, rcx
    r9 = v10992;

    // 0x141133400: add rdi, rdx
    rdi = v11006;

    // 0x141133403: sub rsi, rdx
    rsi = v11022;

    // 0x141133406: mov rcx, r9
    rcx = v11030;

    // 0x141133409: sub rcx, rdx
    rcx = v11058;

    // 0x14113340c: mov rax, qword ptr [rbp - 0x138]
    rax = v7260;

    // 0x141133417: add rdi, rsi
    rdi = v11042;

    // 0x14113341a: sub rcx, rsi
    rcx = v11060;

    // 0x14113341d: mov r12, qword ptr [rbp - 0x10]
    r12 = v7767;

    // 0x141133421: mov rdx, r12
    rdx = v11090;

    // 0x141133424: mov r11, qword ptr [rbp - 0x18]
    r11 = v7493;

    // 0x141133428: or rdx, r11
    rdx = v11094;

    // 0x14113342f: imul rcx, rdx
    rcx = v11082;

    // 0x141133433: add rcx, rdi
    rcx = t325;

    // 0x141133436: mov r8, rcx
    r8 = v11118;

    // 0x141133443: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5197;

    // 0x14113345c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8966;

    // 0x141133460: xor edi, 0xfd8938a8
    rdi = t326;

    // 0x141133466: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5131;

    // 0x14113346d: add esi, edi
    rsi = t327;

    // 0x14113346f: add esi, 0x6ee148d4
    rsi = t328;

    // 0x141133475: add edi, 0x6ee148d4
    rdi = t329;

    // 0x14113347b: mov ebx, edi
    rbx = t329;

    // 0x141133483: and ebx, r9d
    rbx = t330;

    // 0x141133486: and esi, r9d
    rsi = t331;

    // 0x141133489: shr edi, 0x15
    rdi = t332;

    // 0x14113348e: adc di, word ptr [rbp - 0xe0]
    rdi = t333;

    // 0x14113349c: shl edi, 0x15
    rdi = t334;

    // 0x14113349f: or edi, esi
    rdi = t335;

    // 0x1411334ab: imul r8, rdi
    r8 = t336;

    // 0x1411334b9: imul rsi, rdi
    rsi = t337;

    // 0x1411334bd: add r8, rcx
    r8 = t338;

    // 0x1411334c0: imul r8, r13
    r8 = t339;

    // 0x1411334c4: add rdx, r8
    rdx = t340;

    // 0x1411334c7: sub rcx, r8
    rcx = t341;

    // 0x1411334ca: add rsi, rcx
    rsi = t342;

    // 0x1411334d7: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2999;

    // 0x1411334e2: add rdi, rcx
    rdi = v11284;

    // 0x1411334f3: add r8, rcx
    r8 = v11284;

    // 0x141133504: add r9, rcx
    r9 = v11284;

    // 0x141133507: mov r13, qword ptr [rbp - 0x80]
    r13 = v8194;

    // 0x14113350b: add r13, rcx
    r13 = t343;

    // 0x14113350e: add rcx, r10
    rcx = v11284;

    // 0x141133511: imul rsi, r14
    rsi = t344;

    // 0x141133515: add rdx, rsi
    rdx = t345;

    // 0x141133518: sub rdi, rsi
    rdi = t346;

    // 0x14113351b: sub r8, rsi
    r8 = t347;

    // 0x14113351e: sub r9, rsi
    r9 = t348;

    // 0x141133521: sub r13, rsi
    r13 = t349;

    // 0x141133524: sub rcx, rsi
    rcx = t350;

    // 0x14113352b: add rdx, rdi
    rdx = v11366;

    // 0x14113352e: sub r8, rdi
    r8 = v11382;

    // 0x141133531: sub r9, rdi
    r9 = v11390;

    // 0x141133534: mov rsi, r13
    rsi = v11398;

    // 0x141133537: sub rsi, rdi
    rsi = v11442;

    // 0x14113353a: sub rcx, rdi
    rcx = v11406;

    // 0x14113353d: mov r13, qword ptr [rbp - 0x60]
    r13 = v3440;

    // 0x141133545: add rdx, r8
    rdx = v11418;

    // 0x141133548: sub r9, r8
    r9 = v11434;

    // 0x14113354b: sub rsi, r8
    rsi = v11444;

    // 0x14113354e: sub rcx, r8
    rcx = v11452;

    // 0x141133555: add rdx, r9
    rdx = v11466;

    // 0x141133558: sub rsi, r9
    rsi = v11482;

    // 0x14113355b: sub rcx, r9
    rcx = v11490;

    // 0x14113355e: imul rsi, r11
    rsi = v11510;

    // 0x141133562: add rdx, rsi
    rdx = t351;

    // 0x141133565: sub rcx, rsi
    rcx = t352;

    // 0x14113356c: add rcx, rdx
    rcx = v11530;

    // 0x14113356f: mov rsi, r14
    rsi = v10952;

    // 0x141133572: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3585;

    // 0x141133579: imul rsi, r9
    rsi = t353;

    // 0x141133587: imul rdx, rsi
    rdx = t354;

    // 0x141133595: imul rsi, rdi
    rsi = t355;

    // 0x141133599: add rsi, r9
    rsi = t356;

    // 0x1411335a6: imul r8, r9
    r8 = t357;

    // 0x1411335aa: add r8, rdx
    r8 = t358;

    // 0x1411335b1: add rsi, r8
    rsi = v11578;

    // 0x1411335b4: sub rdx, r8
    rdx = v11568;

    // 0x1411335b7: mov r8, r9
    r8 = v11560;

    // 0x1411335ba: imul r8, rdi
    r8 = t359;

    // 0x1411335be: mov rdi, rdx
    rdi = v11612;

    // 0x1411335c5: add rsi, rdi
    rsi = v11604;

    // 0x1411335c8: add r8, rdx
    r8 = t360;

    // 0x1411335cb: sub r8, rdi
    r8 = v11640;

    // 0x1411335ce: sub rdx, rdi
    rdx = v11612;

    // 0x1411335d5: add rsi, r8
    rsi = v11632;

    // 0x1411335d8: sub rdx, r8
    rdx = v11656;

    // 0x1411335db: mov r12, qword ptr [rbp - 0x38]
    r12 = v11096;

    // 0x1411335df: imul rdx, r12
    rdx = v11676;

    // 0x1411335e3: add rdx, rsi
    rdx = t361;

    // 0x1411335e6: mov rdi, r14
    rdi = v10952;

    // 0x1411335e9: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3598;

    // 0x1411335f0: imul rdi, r10
    rdi = t362;

    // 0x1411335fe: imul rsi, rdi
    rsi = t363;

    // 0x14113360c: imul rdi, r8
    rdi = t364;

    // 0x141133610: add rdi, r10
    rdi = t365;

    // 0x14113361d: imul r9, r10
    r9 = t366;

    // 0x141133621: add r9, rsi
    r9 = t367;

    // 0x141133628: add rdi, r9
    rdi = v11718;

    // 0x14113362b: sub rsi, r9
    rsi = v11708;

    // 0x14113362e: mov r9, r10
    r9 = v11700;

    // 0x141133631: imul r9, r8
    r9 = t368;

    // 0x141133635: mov r8, rsi
    r8 = v11752;

    // 0x141133638: mov rbx, r13
    rbx = v11460;

    // 0x14113363f: add rdi, r8
    rdi = v11744;

    // 0x141133642: add r9, rsi
    r9 = t369;

    // 0x141133645: sub r9, r8
    r9 = v11782;

    // 0x141133648: sub rsi, r8
    rsi = v11752;

    // 0x14113364f: add rdi, r9
    rdi = v11774;

    // 0x141133652: sub rsi, r9
    rsi = v11798;

    // 0x141133655: imul rsi, r12
    rsi = v11818;

    // 0x141133659: add rsi, rdi
    rsi = t370;

    // 0x14113365c: mov r8, r14
    r8 = v10952;

    // 0x14113365f: mov r13, r14
    r13 = v10952;

    // 0x141133662: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3611;

    // 0x141133689: add r8, r11
    r8 = v11842;

    // 0x14113369a: add r10, rdi
    r10 = v11850;

    // 0x1411336a1: add r8, r10
    r8 = v11882;

    // 0x1411336a4: sub rdi, r10
    rdi = v11850;

    // 0x1411336a7: mov r10, r11
    r10 = v11842;

    // 0x1411336ae: mov r9, rdi
    r9 = v11894;

    // 0x1411336b5: add r8, r9
    r8 = v11910;

    // 0x1411336b8: add r10, rdi
    r10 = v11894;

    // 0x1411336bb: sub r10, r9
    r10 = v11922;

    // 0x1411336be: sub rdi, r9
    rdi = v11894;

    // 0x1411336c5: mov r14, rax
    r14 = v11068;

    // 0x1411336c8: add r8, r10
    r8 = v11946;

    // 0x1411336cb: sub rdi, r10
    rdi = v11938;

    // 0x1411336d2: add rdi, r8
    rdi = v11952;

    // 0x1411336d5: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v3772;

    // 0x1411336dc: add r10, r10
    r10 = v11980;

    // 0x1411336df: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v3752;

    // 0x1411336e6: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3750;

    // 0x1411336f1: mov r9, r8
    r9 = v11994;

    // 0x1411336f4: sub r9, r10
    r9 = v11996;

    // 0x141133701: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x141133730: or r9, r10
    r9 = v12063;

    // 0x14113374f: mov rax, qword ptr [rbp - 0x98]
    rax = v9104;

    // 0x141133756: add rax, rbx
    rax = v11992;

    // 0x141133759: mov r9, qword ptr [rbp - 0x68]
    r9 = v9124;

    // 0x14113375d: add r9, r9
    r9 = v12108;

    // 0x141133760: mov r8, rax
    r8 = v12100;

    // 0x141133763: sub r8, r9
    r8 = v12118;

    // 0x14113378e: or r8, r9
    r8 = v12190;

    // 0x1411337ad: add rdi, rdx
    rdi = v12094;

    // 0x1411337b0: mov r11, qword ptr [rbp - 0x50]
    r11 = v5639;

    // 0x1411337b8: add rcx, rdi
    rcx = v12226;

    // 0x1411337bb: sub rdx, rdi
    rdx = v12094;

    // 0x1411337be: add rsi, rdx
    rsi = v12238;

    // 0x1411337cb: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3624;

    // 0x1411337d6: add rdi, rdx
    rdi = v12238;

    // 0x1411337e7: add r8, rdx
    r8 = v12238;

    // 0x1411337f8: add r9, rdx
    r9 = v12238;

    // 0x1411337fb: add rdx, r10
    rdx = v12256;

    // 0x1411337fe: mov r15, r13
    r15 = v11840;

    // 0x141133805: add rcx, rsi
    rcx = v12308;

    // 0x141133808: sub rdi, rsi
    rdi = v12262;

    // 0x14113380b: sub r8, rsi
    r8 = v12276;

    // 0x14113380e: sub r9, rsi
    r9 = v12290;

    // 0x141133811: sub rdx, rsi
    rdx = v12298;

    // 0x141133814: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6699;

    // 0x14113381c: add rcx, rdi
    rcx = v12354;

    // 0x14113381f: sub r8, rdi
    r8 = v12328;

    // 0x141133822: sub r9, rdi
    r9 = v12336;

    // 0x141133825: sub rdx, rdi
    rdx = v12344;

    // 0x141133828: mov r13, qword ptr [rbp - 0x60]
    r13 = v3440;

    // 0x141133830: add rcx, r8
    rcx = v12392;

    // 0x141133833: sub r9, r8
    r9 = v12374;

    // 0x141133836: sub rdx, r8
    rdx = v12382;

    // 0x14113383d: add rcx, r9
    rcx = v12420;

    // 0x141133840: sub rdx, r9
    rdx = v12412;

    // 0x141133848: add rdx, rcx
    rdx = v12424;

    // 0x141133861: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3637;

    // 0x141133868: sub rax, r9
    rax = t371;

    // 0x141133875: add rcx, rax
    rcx = t372;

    // 0x141133878: mov rax, r11
    rax = v12224;

    // 0x14113387b: imul rax, rcx
    rax = t373;

    // 0x141133889: imul r10, r9
    r10 = t374;

    // 0x14113388d: sub r10, rax
    r10 = t375;

    // 0x14113389a: lea rdi, [r10 + rdx]
    rdi = t376;

    // 0x14113389e: imul rdi, r15
    rdi = t377;

    // 0x1411338a2: sub rcx, rax
    rcx = t378;

    // 0x1411338a5: sub rcx, rdi
    rcx = t379;

    // 0x1411338a8: sub rdx, rdi
    rdx = t380;

    // 0x1411338ab: add r10, rdx
    r10 = t381;

    // 0x1411338ae: mov rsi, rdx
    rsi = v12536;

    // 0x1411338b1: add rdx, qword ptr [rbp - 0x1d0]
    rdx = t382;

    // 0x1411338c2: imul r8, r9
    r8 = t383;

    // 0x1411338c6: sub rsi, rax
    rsi = t384;

    // 0x1411338c9: sub rdx, r9
    rdx = t385;

    // 0x1411338cc: sub rdx, rax
    rdx = t386;

    // 0x1411338cf: add rax, r9
    rax = t387;

    // 0x1411338d2: add rax, rdi
    rax = t388;

    // 0x1411338d5: add r8, rsi
    r8 = t389;

    // 0x1411338dc: sub rcx, r8
    rcx = v12528;

    // 0x1411338df: sub r10, r8
    r10 = v12544;

    // 0x1411338e2: sub rdx, r8
    rdx = v12584;

    // 0x1411338e5: sub rsi, r8
    rsi = v12568;

    // 0x1411338e8: add rax, r8
    rax = v12600;

    // 0x1411338ef: mov rdi, r10
    rdi = v12628;

    // 0x1411338f2: sub rdi, rcx
    rdi = v12664;

    // 0x1411338f5: sub rdx, rcx
    rdx = v12636;

    // 0x1411338f8: sub rsi, rcx
    rsi = v12644;

    // 0x1411338fb: add rax, rcx
    rax = v12652;

    // 0x141133902: sub rdx, rdi
    rdx = v12674;

    // 0x141133905: sub rsi, rdi
    rsi = v12682;

    // 0x141133908: add rax, rdi
    rax = v12690;

    // 0x14113390b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v12702;

    // 0x141133910: sub rsi, rdx
    rsi = t390;

    // 0x141133913: add rax, rdx
    rax = t391;

    // 0x141133920: add rcx, rax
    rcx = t392;

    // 0x141133923: mov r11, qword ptr [rbp - 0x10]
    r11 = v7767;

    // 0x14113392b: add rcx, rsi
    rcx = v12748;

    // 0x14113392e: mov r15, r12
    r15 = v12023;

    // 0x141133943: add rax, qword ptr [rbp - 0xb0]
    rax = t393;

    // 0x14113394a: mov r12, qword ptr [rbp - 0x50]
    r12 = v5639;

    // 0x14113394e: imul rax, r12
    rax = t394;

    // 0x141133952: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6368;

    // 0x141133959: sub rdx, rax
    rdx = t395;

    // 0x141133966: add rcx, rdx
    rcx = t396;

    // 0x141133969: imul rcx, qword ptr [rbp - 0x20]
    rcx = t397;

    // 0x14113396e: lea rdi, [rax + rcx]
    rdi = t398;

    // 0x141133972: mov rsi, qword ptr [rbp - 0x190]
    rsi = v6770;

    // 0x141133979: sub rsi, rdi
    rsi = t399;

    // 0x141133986: add rdx, rsi
    rdx = t400;

    // 0x14113398d: add rdi, rdx
    rdi = v12823;

    // 0x14113399a: sub rsi, rdi
    rsi = t401;

    // 0x1411339a1: add rdi, rsi
    rdi = v12849;

    // 0x1411339a4: mov r9, qword ptr [rbp - 0x178]
    r9 = v7214;

    // 0x1411339ab: sub r9, rdi
    r9 = t402;

    // 0x1411339b8: add r8, r9
    r8 = t403;

    // 0x1411339bf: mov r10, qword ptr [rbp - 0x108]
    r10 = v3507;

    // 0x1411339c6: add rdi, r8
    rdi = v12871;

    // 0x1411339c9: add rdi, r10
    rdi = t404;

    // 0x1411339d6: sub r9, rdi
    r9 = t405;

    // 0x1411339d9: add rax, r10
    rax = t406;

    // 0x1411339dc: add rax, rcx
    rax = t407;

    // 0x1411339df: add rax, rdx
    rax = v12939;

    // 0x1411339e2: add rax, rsi
    rax = v12947;

    // 0x1411339e5: add rax, r8
    rax = v12955;

    // 0x1411339f2: add rcx, rax
    rcx = t408;

    // 0x1411339f9: add rcx, r9
    rcx = v12973;

    // 0x141133a1a: imul r9, r12
    r9 = t409;

    // 0x141133a36: lea rdx, [r9 + rcx]
    rdx = t410;

    // 0x141133a3a: imul rdx, qword ptr [rbp - 0x20]
    rdx = t411;

    // 0x141133a3f: sub r9, rdx
    r9 = t412;

    // 0x141133a4c: add rsi, r9
    rsi = t413;

    // 0x141133a5d: imul r12, rdi
    r12 = t414;

    // 0x141133a61: sub r9, rsi
    r9 = v13047;

    // 0x141133a64: add rdi, r9
    rdi = t415;

    // 0x141133a6b: sub r9, rdi
    r9 = v13075;

    // 0x141133a6e: add rcx, r9
    rcx = t416;

    // 0x141133a75: sub r9, rcx
    r9 = v13095;

    // 0x141133a82: add r8, r9
    r8 = t417;

    // 0x141133a85: imul r8, qword ptr [rbp - 0x18]
    r8 = v13125;

    // 0x141133a8a: sub r9, r8
    r9 = t418;

    // 0x141133a8d: mov r10, r9
    r10 = v13137;

    // 0x141133a9a: add r9, r10
    r9 = t419;

    // 0x141133aa1: add r12, qword ptr [rbp - 0x110]
    r12 = t420;

    // 0x141133aa8: add r12, rdx
    r12 = t421;

    // 0x141133aab: add r12, rsi
    r12 = v13169;

    // 0x141133aae: add r12, rdi
    r12 = v13177;

    // 0x141133ab1: add r12, rcx
    r12 = v13185;

    // 0x141133ab4: add r12, r8
    r12 = t422;

    // 0x141133ab7: add r12, r9
    r12 = v13201;

    // 0x141133ac4: add rcx, r12
    rcx = t423;

    // 0x141133ac7: add rcx, qword ptr [rbp - 8]
    rcx = t424;

    // 0x141133acb: mov r12, r15
    r12 = v12770;

    // 0x141133ad5: pop rbp
    rbp = v2057;

    // 0x1403acc4f: mov rsp, r12
    rsp = v13235;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10730;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10743;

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
    r9 = v11126;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11690;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11830;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11972;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12444;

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
    rdx = v12762;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14005582b: mov rsi, rdx
    rsi = v13319;

    // 0x14005582e: mov rax, rcx
    rax = v13263;

    // 0x140055831: movabs rdx, 0xc9d87022f00c6780
    rdx = 0xc9d87022f00c6780;

    // 0x14005583b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140055845: mov r10, r8
    r10 = v13269;

    // 0x140055848: imul r10, r9
    r10 = t425;

    // 0x14005584c: mov rbx, r10
    rbx = v13407;

    // 0x14005584f: shr rbx, 0x20
    rbx = t426;

    // 0x140055853: mov rcx, r10
    rcx = v13407;

    // 0x140055856: shr rcx, 0x3c
    rcx = t427;

    // 0x14005585a: shr rbx, cl
    rbx = t428;

    // 0x14005585d: xor rbx, r10
    rbx = t429;

    // 0x140055860: imul rbx, r9
    rbx = t430;

    // 0x140055864: xor rbx, r8
    rbx = t431;

    // 0x14005586a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14005587d: imul rax, rbx
    rax = t432;

    // 0x14005588b: xor rdi, r8
    rdi = t433;

    // 0x14005588e: xor rdi, rax
    rdi = t434;

    // 0x140055891: imul rbx, rdx
    rbx = t435;

    // 0x14005589c: sub rax, rbx
    rax = t436;

    // 0x14005589f: mov rcx, rdi
    rcx = v13482;

    // 0x1400558a2: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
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
    *(uint8_t*)0x7fff001fee77 = t444;
    *(uint8_t*)0x7fff001fee76 = t445;
    *(uint8_t*)0x7fff001fee75 = t446;
    *(uint8_t*)0x7fff001fee74 = t447;
    *(uint8_t*)0x7fff001fee73 = t448;
    *(uint8_t*)0x7fff001fee72 = t449;
    *(uint8_t*)0x7fff001fee71 = t450;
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
    *(uint8_t*)0x7fff001fee97 = t451;
    *(uint8_t*)0x7fff001fee96 = t452;
    *(uint8_t*)0x7fff001fee95 = t453;
    *(uint8_t*)0x7fff001fee94 = t454;
    *(uint8_t*)0x7fff001fee93 = t455;
    *(uint8_t*)0x7fff001fee92 = t456;
    *(uint8_t*)0x7fff001fee91 = t457;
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
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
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
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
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
    *(uint8_t*)0x7fff001fef2f = t472;
    *(uint8_t*)0x7fff001fef2e = t473;
    *(uint8_t*)0x7fff001fef2d = t474;
    *(uint8_t*)0x7fff001fef2c = t475;
    *(uint8_t*)0x7fff001fef2b = t476;
    *(uint8_t*)0x7fff001fef2a = t477;
    *(uint8_t*)0x7fff001fef29 = t478;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t479;
    *(uint8_t*)0x7fff001fef3e = t480;
    *(uint8_t*)0x7fff001fef3d = t481;
    *(uint8_t*)0x7fff001fef3c = t482;
    *(uint8_t*)0x7fff001fef3b = t483;
    *(uint8_t*)0x7fff001fef3a = t484;
    *(uint8_t*)0x7fff001fef39 = t485;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t486;
    *(uint8_t*)0x7fff001fef46 = t487;
    *(uint8_t*)0x7fff001fef45 = t488;
    *(uint8_t*)0x7fff001fef44 = t489;
    *(uint8_t*)0x7fff001fef43 = t490;
    *(uint8_t*)0x7fff001fef42 = t491;
    *(uint8_t*)0x7fff001fef41 = t492;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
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
    *(uint8_t*)0x7fff001fef97 = t500;
    *(uint8_t*)0x7fff001fef96 = t501;
    *(uint8_t*)0x7fff001fef95 = t502;
    *(uint8_t*)0x7fff001fef94 = t503;
    *(uint8_t*)0x7fff001fef93 = t504;
    *(uint8_t*)0x7fff001fef92 = t505;
    *(uint8_t*)0x7fff001fef91 = t506;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t507;
    *(uint8_t*)0x7fff001fef9e = t508;
    *(uint8_t*)0x7fff001fef9d = t509;
    *(uint8_t*)0x7fff001fef9c = t510;
    *(uint8_t*)0x7fff001fef9b = t511;
    *(uint8_t*)0x7fff001fef9a = t512;
    *(uint8_t*)0x7fff001fef99 = t513;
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
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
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

    // 0x1404800df: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425fd595: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425fd5a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141131c22: push rbp
    *(uint8_t*)0x7fff001fee37 = t493;
    *(uint8_t*)0x7fff001fee36 = t494;
    *(uint8_t*)0x7fff001fee35 = t495;
    *(uint8_t*)0x7fff001fee34 = t496;
    *(uint8_t*)0x7fff001fee33 = t497;
    *(uint8_t*)0x7fff001fee32 = t498;
    *(uint8_t*)0x7fff001fee31 = t499;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141131c54: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x376e5dd443f2ac7f;

    // 0x141131c6a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x376e5dd443f2ac80;

    // 0x141131c6d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xae;
    *(uint8_t*)0x7fff001fedde = 0xe1;
    *(uint8_t*)0x7fff001feddd = 0x86;
    *(uint8_t*)0x7fff001feddc = 0xe8;
    *(uint8_t*)0x7fff001feddb = 0x42;
    *(uint8_t*)0x7fff001fedda = 0x3f;
    *(uint8_t*)0x7fff001fedd9 = 0xaf;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x141131c74: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x141131c7f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x141131c86: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x141131c94: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2798;

    // 0x141131c9b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2905;

    // 0x141131cb7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2940;

    // 0x141131cd2: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v2970;

    // 0x141131cee: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2999;

    // 0x141131d19: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1f8001;

    // 0x141131d27: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x141131d3e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141131e44: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3440;

    // 0x141131e73: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x29;
    *(uint8_t*)0x7fff001fed2e = 0xc0;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0x4c;
    *(uint8_t*)0x7fff001fed2b = 0x6c;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0x65;
    *(uint64_t*)0x7fff001fed28 = v3507;

    // 0x141131e7e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t521;
    *(uint8_t*)0x7fff001fed7e = t522;
    *(uint8_t*)0x7fff001fed7d = t523;
    *(uint8_t*)0x7fff001fed7c = t524;
    *(uint8_t*)0x7fff001fed7b = t525;
    *(uint8_t*)0x7fff001fed7a = t526;
    *(uint8_t*)0x7fff001fed79 = t527;
    *(uint64_t*)0x7fff001fed78 = v3520;

    // 0x141131e89: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t528;
    *(uint8_t*)0x7fff001fedfe = t529;
    *(uint8_t*)0x7fff001fedfd = t530;
    *(uint8_t*)0x7fff001fedfc = t531;
    *(uint8_t*)0x7fff001fedfb = t532;
    *(uint8_t*)0x7fff001fedfa = t533;
    *(uint8_t*)0x7fff001fedf9 = t534;
    *(uint64_t*)0x7fff001fedf8 = v3533;

    // 0x141131e94: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t535;
    *(uint8_t*)0x7fff001fec66 = t536;
    *(uint8_t*)0x7fff001fec65 = t537;
    *(uint8_t*)0x7fff001fec64 = t538;
    *(uint8_t*)0x7fff001fec63 = t539;
    *(uint8_t*)0x7fff001fec62 = t540;
    *(uint8_t*)0x7fff001fec61 = t541;
    *(uint64_t*)0x7fff001fec60 = v3546;

    // 0x141131ea2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3559;

    // 0x141131eb0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t542;
    *(uint8_t*)0x7fff001fec9e = t543;
    *(uint8_t*)0x7fff001fec9d = t544;
    *(uint8_t*)0x7fff001fec9c = t545;
    *(uint8_t*)0x7fff001fec9b = t546;
    *(uint8_t*)0x7fff001fec9a = t547;
    *(uint8_t*)0x7fff001fec99 = t548;
    *(uint64_t*)0x7fff001fec98 = v3572;

    // 0x141131ebe: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t549;
    *(uint8_t*)0x7fff001fec96 = t550;
    *(uint8_t*)0x7fff001fec95 = t551;
    *(uint8_t*)0x7fff001fec94 = t552;
    *(uint8_t*)0x7fff001fec93 = t553;
    *(uint8_t*)0x7fff001fec92 = t554;
    *(uint8_t*)0x7fff001fec91 = t555;
    *(uint64_t*)0x7fff001fec90 = v3585;

    // 0x141131ecc: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t556;
    *(uint8_t*)0x7fff001fec86 = t557;
    *(uint8_t*)0x7fff001fec85 = t558;
    *(uint8_t*)0x7fff001fec84 = t559;
    *(uint8_t*)0x7fff001fec83 = t560;
    *(uint8_t*)0x7fff001fec82 = t561;
    *(uint8_t*)0x7fff001fec81 = t562;
    *(uint64_t*)0x7fff001fec80 = v3598;

    // 0x141131eda: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3611;

    // 0x141131ee8: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3624;

    // 0x141131efe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3641;

    // 0x141131f26: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3682;

    // 0x141131f30: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xef;

    // 0x141131f38: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141131f47: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3752;

    // 0x141131f52: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3772;

    // 0x141131f5f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3750;

    // 0x141131f83: mov dword ptr [rbp - 0xa0], r9d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141131f92: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141131f98: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141131fe8: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113203b: cmp edi, edx
    *(bytes<0>*)<sym> = 0xffec7752;

    // 0x141132041: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffe84e00;

    // 0x14113207a: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x4;

    // 0x141132089: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411320c4: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffe5639;

    // 0x141132115: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = t563;
    *(uint8_t*)0x7fff001fec8e = t564;
    *(uint8_t*)0x7fff001fec8d = t565;
    *(uint8_t*)0x7fff001fec8c = t566;
    *(uint8_t*)0x7fff001fec8b = t567;
    *(uint8_t*)0x7fff001fec8a = t568;
    *(uint8_t*)0x7fff001fec89 = t569;
    *(uint64_t*)0x7fff001fec88 = v3637;

    // 0x14113216f: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4605;

    // 0x141132188: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t570;
    *(uint8_t*)0x7fff001fedce = t571;
    *(uint8_t*)0x7fff001fedcd = t572;
    *(uint8_t*)0x7fff001fedcc = t573;
    *(uint8_t*)0x7fff001fedcb = t574;
    *(uint8_t*)0x7fff001fedca = t575;
    *(uint8_t*)0x7fff001fedc9 = t576;
    *(uint64_t*)0x7fff001fedc8 = v4628;

    // 0x1411321d4: cmp rcx, r12
    *(bytes<0>*)<sym> = v4698;

    // 0x14113220c: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4784;

    // 0x141132248: cmp bl, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141132251: cmp bl, cl
    *(bytes<0>*)<sym> = 0x12;

    // 0x141132271: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4813;

    // 0x141132293: cmp edi, edx
    *(bytes<0>*)<sym> = 0xb9;

    // 0x14113229b: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411322f5: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x24;
    *(uint8_t*)0x7fff001fecaa = 0x8;
    *(uint8_t*)0x7fff001feca9 = 0xd3;
    *(uint64_t*)0x7fff001feca8 = v5131;

    // 0x141132301: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x1;
    *(uint8_t*)0x7fff001fed50 = 0x20;
    *(uint32_t*)0x7fff001fed50 = 0x120;

    // 0x14113230b: cmp esi, 1
    *(bytes<0>*)<sym> = 0x8d3b9;

    // 0x141132317: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x24;
    *(uint8_t*)0x7fff001fecb2 = 0x8;
    *(uint8_t*)0x7fff001fecb1 = 0xd3;
    *(uint64_t*)0x7fff001fecb0 = v5197;

    // 0x141132423: movzx esi, sil
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x141132494: and r15d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x1411324a8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t580;
    *(uint8_t*)0x7fff001fedbe = t581;
    *(uint8_t*)0x7fff001fedbd = t582;
    *(uint8_t*)0x7fff001fedbc = t583;
    *(uint8_t*)0x7fff001fedbb = t584;
    *(uint8_t*)0x7fff001fedba = t585;
    *(uint8_t*)0x7fff001fedb9 = t586;
    *(uint64_t*)0x7fff001fedb8 = v5654;

    // 0x1411324c5: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t587;
    *(uint8_t*)0x7fff001fecd6 = t588;
    *(uint8_t*)0x7fff001fecd5 = t589;
    *(uint8_t*)0x7fff001fecd4 = t590;
    *(uint8_t*)0x7fff001fecd3 = t591;
    *(uint8_t*)0x7fff001fecd2 = t592;
    *(uint8_t*)0x7fff001fecd1 = t593;
    *(uint64_t*)0x7fff001fecd0 = v5702;

    // 0x1411324d3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t594;
    *(uint8_t*)0x7fff001fecce = t595;
    *(uint8_t*)0x7fff001feccd = t596;
    *(uint8_t*)0x7fff001feccc = t597;
    *(uint8_t*)0x7fff001feccb = t598;
    *(uint8_t*)0x7fff001fecca = t599;
    *(uint8_t*)0x7fff001fecc9 = t600;
    *(uint64_t*)0x7fff001fecc8 = v5725;

    // 0x141132549: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x5;
    *(uint8_t*)0x7fff001fecd9 = 0x58;
    *(uint64_t*)0x7fff001fecd8 = v5850;

    // 0x1411325c0: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t601;
    *(uint8_t*)0x7fff001fecf6 = t602;
    *(uint8_t*)0x7fff001fecf5 = t603;
    *(uint8_t*)0x7fff001fecf4 = t604;
    *(uint8_t*)0x7fff001fecf3 = t605;
    *(uint8_t*)0x7fff001fecf2 = t606;
    *(uint8_t*)0x7fff001fecf1 = t607;
    *(uint64_t*)0x7fff001fecf0 = v5995;

    // 0x1411325cb: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t608;
    *(uint8_t*)0x7fff001fecee = t609;
    *(uint8_t*)0x7fff001feced = t610;
    *(uint8_t*)0x7fff001fecec = t611;
    *(uint8_t*)0x7fff001feceb = t612;
    *(uint8_t*)0x7fff001fecea = t613;
    *(uint8_t*)0x7fff001fece9 = t614;
    *(uint64_t*)0x7fff001fece8 = v6010;

    // 0x1411325d6: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x2;
    *(uint64_t*)0x7fff001fece0 = v6025;

    // 0x1411325ed: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t615;
    *(uint8_t*)0x7fff001fed86 = t616;
    *(uint8_t*)0x7fff001fed85 = t617;
    *(uint8_t*)0x7fff001fed84 = t618;
    *(uint8_t*)0x7fff001fed83 = t619;
    *(uint8_t*)0x7fff001fed82 = t620;
    *(uint8_t*)0x7fff001fed81 = t621;
    *(uint64_t*)0x7fff001fed80 = v5929;

    // 0x1411325f4: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t622;
    *(uint8_t*)0x7fff001fede6 = t623;
    *(uint8_t*)0x7fff001fede5 = t624;
    *(uint8_t*)0x7fff001fede4 = t625;
    *(uint8_t*)0x7fff001fede3 = t584;
    *(uint8_t*)0x7fff001fede2 = t585;
    *(uint8_t*)0x7fff001fede1 = t586;
    *(uint64_t*)0x7fff001fede0 = v5639;

    // 0x14113260b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113264c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113268c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141132699: and ebx, r15d
    *(bytes<0>*)<sym> = t626;

    // 0x14113269c: and ecx, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x1411326a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t628;
    *(uint8_t*)0x7fff001fee16 = t629;
    *(uint8_t*)0x7fff001fee15 = t630;
    *(uint8_t*)0x7fff001fee14 = t631;
    *(uint8_t*)0x7fff001fee13 = t632;
    *(uint8_t*)0x7fff001fee12 = t633;
    *(uint8_t*)0x7fff001fee11 = t634;
    *(uint64_t*)0x7fff001fee10 = v6269;

    // 0x1411326e7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t635;
    *(uint8_t*)0x7fff001fed8e = t636;
    *(uint8_t*)0x7fff001fed8d = t637;
    *(uint8_t*)0x7fff001fed8c = t638;
    *(uint8_t*)0x7fff001fed8b = t639;
    *(uint8_t*)0x7fff001fed8a = t640;
    *(uint8_t*)0x7fff001fed89 = t641;
    *(uint64_t*)0x7fff001fed88 = v6368;

    // 0x1411327b3: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t642;
    *(uint8_t*)0x7fff001fee2e = t643;
    *(uint8_t*)0x7fff001fee2d = t644;
    *(uint8_t*)0x7fff001fee2c = t645;
    *(uint8_t*)0x7fff001fee2b = t646;
    *(uint8_t*)0x7fff001fee2a = t647;
    *(uint8_t*)0x7fff001fee29 = t648;
    *(uint64_t*)0x7fff001fee28 = v6596;

    // 0x1411327f9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb2e3cde4c0889edd;

    // 0x141132809: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6699;

    // 0x14113283c: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xe6;
    *(uint8_t*)0x7fff001feca6 = 0x9a;
    *(uint8_t*)0x7fff001feca5 = 0x96;
    *(uint8_t*)0x7fff001feca4 = 0xfc;
    *(uint8_t*)0x7fff001feca3 = 0x85;
    *(uint8_t*)0x7fff001feca2 = 0xbc;
    *(uint8_t*)0x7fff001feca1 = 0x62;
    *(uint64_t*)0x7fff001feca0 = v6770;

    // 0x14113284d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t649;
    *(uint8_t*)0x7fff001fedb6 = t650;
    *(uint8_t*)0x7fff001fedb5 = t651;
    *(uint8_t*)0x7fff001fedb4 = t652;
    *(uint8_t*)0x7fff001fedb3 = t653;
    *(uint8_t*)0x7fff001fedb2 = t654;
    *(uint8_t*)0x7fff001fedb1 = t655;
    *(uint64_t*)0x7fff001fedb0 = v6790;

    // 0x141132955: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7100;

    // 0x1411329af: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x1e;
    *(uint8_t*)0x7fff001fecbe = 0xb2;
    *(uint8_t*)0x7fff001fecbd = 0x5a;
    *(uint8_t*)0x7fff001fecbc = 0x84;
    *(uint8_t*)0x7fff001fecbb = 0xd0;
    *(uint8_t*)0x7fff001fecba = 0xb2;
    *(uint8_t*)0x7fff001fecb9 = 0x40;
    *(uint64_t*)0x7fff001fecb8 = v7214;

    // 0x1411329cf: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7260;

    // 0x141132a9f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7493;

    // 0x141132ae9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9ba0a92d23e77bd2;

    // 0x141132b2c: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xfe;
    *(uint8_t*)0x7fff001fecc6 = 0x54;
    *(uint8_t*)0x7fff001fecc5 = 0xe9;
    *(uint8_t*)0x7fff001fecc4 = 0x5c;
    *(uint8_t*)0x7fff001fecc3 = 0xda;
    *(uint8_t*)0x7fff001fecc2 = 0x9c;
    *(uint8_t*)0x7fff001fecc1 = 0xb8;
    *(uint64_t*)0x7fff001fecc0 = v7665;

    // 0x141132b8f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t656;
    *(uint8_t*)0x7fff001fee2e = t657;
    *(uint8_t*)0x7fff001fee2d = t658;
    *(uint8_t*)0x7fff001fee2c = t659;
    *(uint8_t*)0x7fff001fee2b = t660;
    *(uint8_t*)0x7fff001fee2a = t661;
    *(uint8_t*)0x7fff001fee29 = t662;
    *(uint64_t*)0x7fff001fee28 = v7791;

    // 0x141132c03: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141132c0a: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x11f9cb4;

    // 0x141132c42: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141132c4f: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141132c61: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x18e9681;

    // 0x141132c97: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7767;

    // 0x141132ca8: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x84;
    *(uint8_t*)0x7fff001fedb6 = 0xb;
    *(uint8_t*)0x7fff001fedb5 = 0x1d;
    *(uint8_t*)0x7fff001fedb4 = 0x2d;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0x9c;
    *(uint64_t*)0x7fff001fedb0 = v8194;

    // 0x141132cef: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t663;
    *(uint8_t*)0x7fff001fedfe = t664;
    *(uint8_t*)0x7fff001fedfd = t665;
    *(uint8_t*)0x7fff001fedfc = t666;
    *(uint8_t*)0x7fff001fedfb = t667;
    *(uint8_t*)0x7fff001fedfa = t668;
    *(uint8_t*)0x7fff001fedf9 = t669;
    *(uint64_t*)0x7fff001fedf8 = v8351;

    // 0x141132d15: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x84;
    *(uint8_t*)0x7fff001fed7e = 0xb;
    *(uint8_t*)0x7fff001fed7d = 0x1d;
    *(uint8_t*)0x7fff001fed7c = 0x2d;
    *(uint8_t*)0x7fff001fed7b = 0x3;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0x9c;
    *(uint64_t*)0x7fff001fed78 = v8403;

    // 0x141132d1e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffdbf72c47;

    // 0x141132d24: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x172;

    // 0x141132d4c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x79;
    *(uint8_t*)0x7fff001fedae = 0x42;
    *(uint8_t*)0x7fff001fedad = 0x6a;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint8_t*)0x7fff001fedab = 0xc8;
    *(uint8_t*)0x7fff001fedaa = 0xf5;
    *(uint8_t*)0x7fff001feda9 = 0x1;
    *(uint64_t*)0x7fff001feda8 = v8480;

    // 0x141132d8a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x86;
    *(uint8_t*)0x7fff001fedbe = 0xbd;
    *(uint8_t*)0x7fff001fedbd = 0x95;
    *(uint8_t*)0x7fff001fedbc = 0x4f;
    *(uint8_t*)0x7fff001fedbb = 0x37;
    *(uint8_t*)0x7fff001fedba = 0xa;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v8539;

    // 0x141132dc1: mov r9d, edx
    *(bytes<0>*)<sym> = t670;

    // 0x141132dc4: xor r9d, eax
    *(bytes<0>*)<sym> = t671;

    // 0x141132dfa: lea edi, [r10 + rsi]
    *(bytes<0>*)<sym> = t672;

    // 0x141132e0c: mov edx, esi
    *(bytes<0>*)<sym> = t672;

    // 0x141132e1b: cmp bl, cl
    *(bytes<0>*)<sym> = t673;

    // 0x141132e24: cmp bl, dil
    *(bytes<0>*)<sym> = t673;

    // 0x141132e31: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8784;

    // 0x141132e52: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t674;
    *(uint8_t*)0x7fff001fed16 = t675;
    *(uint8_t*)0x7fff001fed15 = t676;
    *(uint8_t*)0x7fff001fed14 = t677;
    *(uint8_t*)0x7fff001fed13 = t678;
    *(uint8_t*)0x7fff001fed12 = t679;
    *(uint8_t*)0x7fff001fed11 = t680;
    *(uint64_t*)0x7fff001fed10 = v8813;

    // 0x141132e83: lea edi, [rcx + r14]
    *(bytes<0>*)<sym> = t681;

    // 0x141132e8a: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t682;

    // 0x141132e99: xor esi, 0x619654ea
    *(bytes<0>*)<sym> = t683;

    // 0x141132e9f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t684;
    *(uint8_t*)0x7fff001fed06 = t685;
    *(uint8_t*)0x7fff001fed05 = t686;
    *(uint8_t*)0x7fff001fed04 = t687;
    *(uint8_t*)0x7fff001fed03 = t688;
    *(uint8_t*)0x7fff001fed02 = t689;
    *(uint8_t*)0x7fff001fed01 = t690;
    *(uint64_t*)0x7fff001fed00 = v8900;

    // 0x141132ea6: add esi, 0xa3c7aca
    *(bytes<0>*)<sym> = t691;

    // 0x141132eac: shr esi, 0x15
    *(bytes<0>*)<sym> = t692;

    // 0x141132eaf: mov dword ptr [rbp - 0xdc], esi
    *(uint8_t*)0x7fff001fed57 = t693;
    *(uint8_t*)0x7fff001fed56 = t694;
    *(uint8_t*)0x7fff001fed55 = t695;
    *(uint8_t*)0x7fff001fed54 = t696;
    *(uint32_t*)0x7fff001fed54 = v8927;

    // 0x141132ec1: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t697;
    *(uint8_t*)0x7fff001fed0e = t698;
    *(uint8_t*)0x7fff001fed0d = t699;
    *(uint8_t*)0x7fff001fed0c = t700;
    *(uint8_t*)0x7fff001fed0b = t701;
    *(uint8_t*)0x7fff001fed0a = t702;
    *(uint8_t*)0x7fff001fed09 = t703;
    *(uint64_t*)0x7fff001fed08 = v8946;

    // 0x141132ece: xor r8d, 0x2e6eeb45
    *(bytes<0>*)<sym> = t704;

    // 0x141132ed5: lea esi, [r8 - 0x7b843d9f]
    *(bytes<0>*)<sym> = t705;

    // 0x141132ee4: and edi, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x141132ef8: cmp r10b, r14b
    *(bytes<0>*)<sym> = t707;

    // 0x141132efe: mov r14d, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x141132f04: cmp r11b, r10b
    *(bytes<0>*)<sym> = t709;

    // 0x141132f0c: cmp r11b, bl
    *(bytes<0>*)<sym> = t710;

    // 0x141132f24: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9104;

    // 0x141132f31: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9124;

    // 0x141132f67: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141132f6e: cmp ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141132fb2: add eax, 0x847bc261
    *(bytes<0>*)<sym> = t711;

    // 0x141132fb9: and ecx, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x141132fbf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t713;
    *(uint8_t*)0x7fff001fed96 = t714;
    *(uint8_t*)0x7fff001fed95 = t715;
    *(uint8_t*)0x7fff001fed94 = t716;
    *(uint8_t*)0x7fff001fed93 = t717;
    *(uint8_t*)0x7fff001fed92 = t718;
    *(uint8_t*)0x7fff001fed91 = t719;
    *(uint64_t*)0x7fff001fed90 = v9342;

    // 0x141132fc6: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t720;
    *(uint8_t*)0x7fff001fee06 = t721;
    *(uint8_t*)0x7fff001fee05 = t722;
    *(uint8_t*)0x7fff001fee04 = t723;
    *(uint8_t*)0x7fff001fee03 = t724;
    *(uint8_t*)0x7fff001fee02 = t725;
    *(uint8_t*)0x7fff001fee01 = t726;
    *(uint64_t*)0x7fff001fee00 = v8966;

    // 0x141132fd3: shr esi, 0x15
    *(bytes<0>*)<sym> = t727;

    // 0x141132fda: cmp r8d, edi
    *(bytes<0>*)<sym> = t728;

    // 0x141132fe0: mov r13d, edx
    *(bytes<0>*)<sym> = t729;

    // 0x141132fe3: shl r13d, 0x15
    *(bytes<0>*)<sym> = t730;

    // 0x141132fe7: or r13d, r8d
    *(bytes<0>*)<sym> = t731;

    // 0x141132fea: shr r13d, cl
    *(bytes<0>*)<sym> = t732;

    // 0x141132fed: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t733;

    // 0x141132ff1: and eax, r13d
    *(bytes<0>*)<sym> = t734;

    // 0x141132ff4: add eax, eax
    *(bytes<0>*)<sym> = t735;

    // 0x141132ff9: sub edi, eax
    *(bytes<0>*)<sym> = t736;

    // 0x141133002: and eax, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x141133027: shl r11d, cl
    *(bytes<0>*)<sym> = t738;

    // 0x14113302a: and ebx, r11d
    *(bytes<0>*)<sym> = t739;

    // 0x141133035: and esi, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x14113303c: and esi, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x141133041: shr r10d, 0x14
    *(bytes<0>*)<sym> = t742;

    // 0x141133048: and r9d, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x14113304b: imul r9d, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14113304f: mov dword ptr [rbp - 0x24], r9d
    *(uint8_t*)0x7fff001fee0f = t745;
    *(uint8_t*)0x7fff001fee0e = t746;
    *(uint8_t*)0x7fff001fee0d = t747;
    *(uint8_t*)0x7fff001fee0c = t748;
    *(uint32_t*)0x7fff001fee0c = v9589;

    // 0x141133059: mov dword ptr [rbp - 0xd8], r12d
    *(uint8_t*)0x7fff001fed5b = t749;
    *(uint8_t*)0x7fff001fed5a = t750;
    *(uint8_t*)0x7fff001fed59 = t751;
    *(uint8_t*)0x7fff001fed58 = t752;
    *(uint32_t*)0x7fff001fed58 = v9549;

    // 0x141133060: imul r8d, r12d
    *(bytes<0>*)<sym> = t753;

    // 0x141133064: shr eax, 0xa
    *(bytes<0>*)<sym> = t754;

    // 0x14113306a: imul r9d, r12d
    *(bytes<0>*)<sym> = t755;

    // 0x141133071: shl ecx, 0xa
    *(bytes<0>*)<sym> = t756;

    // 0x141133074: add ecx, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x14113307a: shr r12d, 0xa
    *(bytes<0>*)<sym> = t758;

    // 0x14113307e: imul r14d, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x141133082: mov dword ptr [rbp - 0xd0], r12d
    *(uint8_t*)0x7fff001fed63 = t760;
    *(uint8_t*)0x7fff001fed62 = t761;
    *(uint8_t*)0x7fff001fed61 = t762;
    *(uint8_t*)0x7fff001fed60 = t763;
    *(uint32_t*)0x7fff001fed60 = v9653;

    // 0x14113308f: shl ebx, 0xa
    *(bytes<0>*)<sym> = t764;

    // 0x141133092: add ebx, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x14113309c: and r14d, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x14113309f: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = t767;
    *(uint8_t*)0x7fff001fedf2 = t768;
    *(uint8_t*)0x7fff001fedf1 = t769;
    *(uint32_t*)0x7fff001fedf0 = v9698;

    // 0x1411330a3: and ecx, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x1411330a5: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t771;
    *(uint8_t*)0x7fff001feda2 = t772;
    *(uint8_t*)0x7fff001feda1 = t773;
    *(uint32_t*)0x7fff001feda0 = v9713;

    // 0x1411330ab: and ebx, edi
    *(bytes<0>*)<sym> = t774;

    // 0x1411330ad: add ebx, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x1411330b2: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t776;
    *(uint8_t*)0x7fff001fee0a = t777;
    *(uint8_t*)0x7fff001fee09 = t778;
    *(uint8_t*)0x7fff001fee08 = t779;
    *(uint32_t*)0x7fff001fee08 = v9470;

    // 0x1411330b5: sub r14d, ebx
    *(bytes<0>*)<sym> = t780;

    // 0x1411330b8: imul r10d, eax
    *(bytes<0>*)<sym> = t781;

    // 0x1411330c6: and ebx, eax
    *(bytes<0>*)<sym> = t782;

    // 0x1411330c8: and r15d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1411330cb: mov dword ptr [rbp - 0xcc], r15d
    *(uint8_t*)0x7fff001fed67 = t784;
    *(uint8_t*)0x7fff001fed66 = t785;
    *(uint8_t*)0x7fff001fed65 = t786;
    *(uint8_t*)0x7fff001fed64 = t787;
    *(uint32_t*)0x7fff001fed64 = v9782;

    // 0x1411330d5: and r15d, eax
    *(bytes<0>*)<sym> = t788;

    // 0x1411330d8: imul ecx, r12d
    *(bytes<0>*)<sym> = t789;

    // 0x1411330df: shr eax, 0x1e
    *(bytes<0>*)<sym> = t790;

    // 0x1411330e2: imul eax, edi
    *(bytes<0>*)<sym> = t791;

    // 0x1411330e5: shr esi, 0xa
    *(bytes<0>*)<sym> = t792;

    // 0x1411330e8: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = t793;
    *(uint8_t*)0x7fff001fed5e = t794;
    *(uint8_t*)0x7fff001fed5d = t795;
    *(uint8_t*)0x7fff001fed5c = t796;
    *(uint32_t*)0x7fff001fed5c = v9827;

    // 0x1411330ee: shr r9d, 0xa
    *(bytes<0>*)<sym> = t797;

    // 0x1411330f4: cmp r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t798;

    // 0x1411330fc: mov r8d, esi
    *(bytes<0>*)<sym> = t799;

    // 0x141133106: shr esi, 0x14
    *(bytes<0>*)<sym> = t800;

    // 0x141133109: lea esi, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t801;

    // 0x14113310f: shr r13d, 0x14
    *(bytes<0>*)<sym> = t802;

    // 0x141133113: and r13d, esi
    *(bytes<0>*)<sym> = t803;

    // 0x141133119: shr edi, 0x14
    *(bytes<0>*)<sym> = t804;

    // 0x14113311c: shr r12d, 0x15
    *(bytes<0>*)<sym> = t805;

    // 0x141133126: cmp esi, r15d
    *(bytes<0>*)<sym> = t806;

    // 0x14113312e: cmp esi, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x141133134: sub r12d, r13d
    *(bytes<0>*)<sym> = t808;

    // 0x141133137: lea r13d, [rdi + r12*2]
    *(bytes<0>*)<sym> = t809;

    // 0x141133140: and edx, r13d
    *(bytes<0>*)<sym> = t810;

    // 0x141133143: imul edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t811;

    // 0x14113314f: and edx, 0xfff
    *(bytes<0>*)<sym> = t812;

    // 0x141133157: shr esi, 0xa
    *(bytes<0>*)<sym> = t813;

    // 0x14113315a: imul esi, r11d
    *(bytes<0>*)<sym> = t814;

    // 0x14113315e: imul edx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t815;

    // 0x141133165: add eax, r10d
    *(bytes<0>*)<sym> = t816;

    // 0x141133168: add eax, edx
    *(bytes<0>*)<sym> = t817;

    // 0x14113316a: add eax, esi
    *(bytes<0>*)<sym> = t818;

    // 0x14113316c: add ecx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t819;

    // 0x14113316f: add ecx, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t820;

    // 0x141133175: add ecx, r9d
    *(bytes<0>*)<sym> = t821;

    // 0x141133178: shl eax, 0xa
    *(bytes<0>*)<sym> = t822;

    // 0x141133181: cmp edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t823;

    // 0x141133184: adc ecx, r8d
    *(bytes<0>*)<sym> = t824;

    // 0x141133187: add eax, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x141133189: add eax, ecx
    *(bytes<0>*)<sym> = t826;

    // 0x14113318d: shl ebx, 0x14
    *(bytes<0>*)<sym> = t827;

    // 0x141133190: or ebx, edx
    *(bytes<0>*)<sym> = t828;

    // 0x141133194: and eax, r13d
    *(bytes<0>*)<sym> = t829;

    // 0x141133197: add r14d, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x14113319d: add ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t831;

    // 0x1411331a6: and r8d, r9d
    *(bytes<0>*)<sym> = t832;

    // 0x1411331ac: and esi, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x1411331b9: shr edx, 1
    *(bytes<0>*)<sym> = t834;

    // 0x1411331bb: and ebx, r9d
    *(bytes<0>*)<sym> = t835;

    // 0x1411331c4: cmp ebx, esi
    *(bytes<0>*)<sym> = t836;

    // 0x1411331ca: cmp ebx, r8d
    *(bytes<0>*)<sym> = t837;

    // 0x1411331e3: sub edx, eax
    *(bytes<0>*)<sym> = t838;

    // 0x1411331e8: shl r8d, 0x15
    *(bytes<0>*)<sym> = t839;

    // 0x1411331ec: or r8d, esi
    *(bytes<0>*)<sym> = t840;

    // 0x1411331ef: shr r8d, cl
    *(bytes<0>*)<sym> = t841;

    // 0x141133200: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed6b = 0x24;
    *(uint8_t*)0x7fff001fed6a = 0x8;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint8_t*)0x7fff001fed68 = 0xba;
    *(uint32_t*)0x7fff001fed68 = 0x2408d3ba;

    // 0x141133218: mov qword ptr [r9 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v10300;

    // 0x14113321c: lea ecx, [r8 + r14]
    *(bytes<0>*)<sym> = t842;

    // 0x141133220: and r14d, r8d
    *(bytes<0>*)<sym> = t843;

    // 0x141133223: add r14d, r14d
    *(bytes<0>*)<sym> = t844;

    // 0x141133228: sub ecx, r14d
    *(bytes<0>*)<sym> = t845;

    // 0x14113322d: shr eax, 0x14
    *(bytes<0>*)<sym> = t846;

    // 0x141133230: lea edi, [rax + rdx*2]
    *(bytes<0>*)<sym> = t847;

    // 0x141133236: shr r8d, 0x14
    *(bytes<0>*)<sym> = t848;

    // 0x14113323a: and r8d, edi
    *(bytes<0>*)<sym> = t849;

    // 0x14113323d: and ebx, r10d
    *(bytes<0>*)<sym> = t850;

    // 0x141133240: shr eax, 0x15
    *(bytes<0>*)<sym> = t851;

    // 0x141133243: and ecx, r10d
    *(bytes<0>*)<sym> = t852;

    // 0x141133246: cmp ebx, ecx
    *(bytes<0>*)<sym> = t853;

    // 0x14113324d: cmp ebx, esi
    *(bytes<0>*)<sym> = t854;

    // 0x141133252: sub eax, r8d
    *(bytes<0>*)<sym> = t855;

    // 0x141133257: shl edx, 0x15
    *(bytes<0>*)<sym> = t856;

    // 0x14113325a: or edx, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x141133261: and eax, ecx
    *(bytes<0>*)<sym> = t858;

    // 0x14113329a: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t859;

    // 0x14113329d: add edx, 0xa3c7aca
    *(bytes<0>*)<sym> = t860;

    // 0x1411332a3: mov ecx, eax
    *(bytes<0>*)<sym> = t861;

    // 0x1411332ae: and ecx, edi
    *(bytes<0>*)<sym> = t862;

    // 0x1411332b2: and esi, edi
    *(bytes<0>*)<sym> = t863;

    // 0x1411332b4: cmp esi, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x1411332bf: shr ecx, 8
    *(bytes<0>*)<sym> = t865;

    // 0x1411332c7: and ecx, esi
    *(bytes<0>*)<sym> = t866;

    // 0x1411332ce: and esi, eax
    *(bytes<0>*)<sym> = t867;

    // 0x1411332d0: shr esi, 3
    *(bytes<0>*)<sym> = t868;

    // 0x1411332d3: or ecx, esi
    *(bytes<0>*)<sym> = t869;

    // 0x1411332d5: shl eax, 0xd
    *(bytes<0>*)<sym> = t870;

    // 0x1411332d8: or eax, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x1411332dc: shl ecx, 8
    *(bytes<0>*)<sym> = t872;

    // 0x1411332e4: and ecx, esi
    *(bytes<0>*)<sym> = t873;

    // 0x1411332eb: and eax, esi
    *(bytes<0>*)<sym> = t874;

    // 0x1411332ed: or eax, ecx
    *(bytes<0>*)<sym> = t875;

    // 0x1411332ef: shl edx, 0x18
    *(bytes<0>*)<sym> = t876;

    // 0x1411332f2: or edx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x1411332ff: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t878;
    *(uint8_t*)0x7fff001fee46 = t879;
    *(uint8_t*)0x7fff001fee45 = t880;
    *(uint8_t*)0x7fff001fee44 = t881;
    *(uint8_t*)0x7fff001fee43 = t882;
    *(uint8_t*)0x7fff001fee42 = t883;
    *(uint8_t*)0x7fff001fee41 = t884;
    *(uint64_t*)0x7fff001fee40 = v10708;

    // 0x14113330f: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x84;
    *(uint8_t*)0x7fff001fee4e = 0xb;
    *(uint8_t*)0x7fff001fee4d = 0x1d;
    *(uint8_t*)0x7fff001fee4c = 0x2d;
    *(uint8_t*)0x7fff001fee4b = 0x3;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0x9c;
    *(uint64_t*)0x7fff001fee48 = v10730;

    // 0x141133317: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t885;
    *(uint8_t*)0x7fff001fee76 = t886;
    *(uint8_t*)0x7fff001fee75 = t887;
    *(uint8_t*)0x7fff001fee74 = t888;
    *(uint8_t*)0x7fff001fee73 = t889;
    *(uint8_t*)0x7fff001fee72 = t890;
    *(uint8_t*)0x7fff001fee71 = t891;
    *(uint64_t*)0x7fff001fee70 = v10743;

    // 0x141133326: and edx, ecx
    *(bytes<0>*)<sym> = t892;

    // 0x14113332b: add edx, edx
    *(bytes<0>*)<sym> = t893;

    // 0x141133335: cmp rsi, rax
    *(bytes<0>*)<sym> = t894;

    // 0x14113333b: cmp rax, rcx
    *(bytes<0>*)<sym> = t895;

    // 0x14113333e: sbb edx, 0
    *(bytes<0>*)<sym> = t896;

    // 0x14113342b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11096;

    // 0x141133460: xor edi, 0xfd8938a8
    *(bytes<0>*)<sym> = t897;

    // 0x14113346d: add esi, edi
    *(bytes<0>*)<sym> = t898;

    // 0x14113346f: add esi, 0x6ee148d4
    *(bytes<0>*)<sym> = t899;

    // 0x141133475: add edi, 0x6ee148d4
    *(bytes<0>*)<sym> = t900;

    // 0x141133483: and ebx, r9d
    *(bytes<0>*)<sym> = t901;

    // 0x141133486: and esi, r9d
    *(bytes<0>*)<sym> = t902;

    // 0x141133489: shr edi, 0x15
    *(bytes<0>*)<sym> = t903;

    // 0x14113348c: cmp esi, ebx
    *(bytes<0>*)<sym> = t904;

    // 0x141133495: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t905;
    *(uint8_t*)0x7fff001fef2e = t906;
    *(uint8_t*)0x7fff001fef2d = t907;
    *(uint8_t*)0x7fff001fef2c = t908;
    *(uint8_t*)0x7fff001fef2b = t909;
    *(uint8_t*)0x7fff001fef2a = t910;
    *(uint8_t*)0x7fff001fef29 = t911;
    *(uint64_t*)0x7fff001fef28 = v11126;

    // 0x14113349c: shl edi, 0x15
    *(bytes<0>*)<sym> = t912;

    // 0x14113349f: or edi, esi
    *(bytes<0>*)<sym> = t913;

    // 0x1411336fa: cmp r11, r8
    *(bytes<0>*)<sym> = v11990;

    // 0x141133708: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t914;
    *(uint8_t*)0x7fff001fef36 = t915;
    *(uint8_t*)0x7fff001fef35 = t916;
    *(uint8_t*)0x7fff001fef34 = t917;
    *(uint8_t*)0x7fff001fef33 = t918;
    *(uint8_t*)0x7fff001fef32 = t919;
    *(uint8_t*)0x7fff001fef31 = t920;
    *(uint64_t*)0x7fff001fef30 = v11550;

    // 0x141133710: cmp r8, r9
    *(bytes<0>*)<sym> = v11994;

    // 0x141133717: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t921;
    *(uint8_t*)0x7fff001fef3e = t922;
    *(uint8_t*)0x7fff001fef3d = t923;
    *(uint8_t*)0x7fff001fef3c = t924;
    *(uint8_t*)0x7fff001fef3b = t925;
    *(uint8_t*)0x7fff001fef3a = t926;
    *(uint8_t*)0x7fff001fef39 = t927;
    *(uint64_t*)0x7fff001fef38 = v11690;

    // 0x141133769: cmp rbx, rax
    *(bytes<0>*)<sym> = v11992;

    // 0x141133770: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t928;
    *(uint8_t*)0x7fff001fef46 = t929;
    *(uint8_t*)0x7fff001fef45 = t930;
    *(uint8_t*)0x7fff001fef44 = t931;
    *(uint8_t*)0x7fff001fef43 = t932;
    *(uint8_t*)0x7fff001fef42 = t933;
    *(uint8_t*)0x7fff001fef41 = t934;
    *(uint64_t*)0x7fff001fef40 = v11830;

    // 0x141133778: cmp rax, r8
    *(bytes<0>*)<sym> = v12100;

    // 0x14113377f: mov qword ptr [r12 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11972;

    // 0x14113384b: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12444;

    // 0x141133931: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t935;
    *(uint8_t*)0x7fff001fefb6 = t936;
    *(uint8_t*)0x7fff001fefb5 = t937;
    *(uint8_t*)0x7fff001fefb4 = t938;
    *(uint8_t*)0x7fff001fefb3 = t939;
    *(uint8_t*)0x7fff001fefb2 = t940;
    *(uint8_t*)0x7fff001fefb1 = t941;
    *(uint64_t*)0x7fff001fefb0 = v12762;

    // 0x1411339fc: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t942;
    *(uint8_t*)0x7fff001fefde = t943;
    *(uint8_t*)0x7fff001fefdd = t944;
    *(uint8_t*)0x7fff001fefdc = t945;
    *(uint8_t*)0x7fff001fefdb = t946;
    *(uint8_t*)0x7fff001fefda = t947;
    *(uint8_t*)0x7fff001fefd9 = t948;
    *(uint64_t*)0x7fff001fefd8 = v12985;

    // 0x141133a25: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13020;

    // 0x1403acc52: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1403acc57;

    // 0x1403acc5f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x1403acc63;

    // 0x140055822: push r14
    *(uint8_t*)0x7fff001feff7 = t949;
    *(uint8_t*)0x7fff001feff6 = t950;
    *(uint8_t*)0x7fff001feff5 = t951;
    *(uint8_t*)0x7fff001feff4 = t952;
    *(uint8_t*)0x7fff001feff3 = t953;
    *(uint8_t*)0x7fff001feff2 = t954;
    *(uint8_t*)0x7fff001feff1 = t955;
    *(uint64_t*)0x7fff001feff0 = v13275;

    // 0x140055824: push rsi
    *(uint8_t*)0x7fff001fefef = t956;
    *(uint8_t*)0x7fff001fefee = t957;
    *(uint8_t*)0x7fff001fefed = t958;
    *(uint8_t*)0x7fff001fefec = t959;
    *(uint8_t*)0x7fff001fefeb = t960;
    *(uint8_t*)0x7fff001fefea = t961;
    *(uint8_t*)0x7fff001fefe9 = t962;
    *(uint64_t*)0x7fff001fefe8 = v13283;

    // 0x140055825: push rdi
    *(uint8_t*)0x7fff001fefe7 = t963;
    *(uint8_t*)0x7fff001fefe6 = t964;
    *(uint8_t*)0x7fff001fefe5 = t965;
    *(uint8_t*)0x7fff001fefe4 = t966;
    *(uint8_t*)0x7fff001fefe3 = t967;
    *(uint8_t*)0x7fff001fefe2 = t968;
    *(uint8_t*)0x7fff001fefe1 = t969;
    *(uint64_t*)0x7fff001fefe0 = v13315;

    // 0x140055826: push rbx
    *(uint8_t*)0x7fff001fefdf = t970;
    *(uint8_t*)0x7fff001fefde = t971;
    *(uint8_t*)0x7fff001fefdd = t972;
    *(uint8_t*)0x7fff001fefdc = t973;
    *(uint8_t*)0x7fff001fefdb = t974;
    *(uint8_t*)0x7fff001fefda = t975;
    *(uint8_t*)0x7fff001fefd9 = t976;
    *(uint64_t*)0x7fff001fefd8 = v13313;

    // 0x140055867: mov qword ptr [rsi], rax
    *(uint8_t*)0x7 = 0x84;
    *(uint8_t*)0x6 = 0xb;
    *(uint8_t*)0x5 = 0x1d;
    *(uint8_t*)0x4 = 0x2d;
    *(uint8_t*)0x3 = 0x3;
    *(uint8_t*)0x2 = 0x1f;
    *(uint8_t*)0x1 = 0x9c;
    *(uint64_t*)0x0 = v13399;

    // 0x1400558a2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = 0x1400558a4;

    // 0xc9c9b9521ca77dd8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t977;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t977;

    // 0xc9c9b9521ca77dda: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t978;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t978;

    // 0xc9c9b9521ca77ddc: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t979;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t979;

    // 0xc9c9b9521ca77dde: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t980;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t980;

    // 0xc9c9b9521ca77de0: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t981;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t981;

    // 0xc9c9b9521ca77de2: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t982;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t982;

    // 0xc9c9b9521ca77de4: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t983;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t983;

    // 0xc9c9b9521ca77de6: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t984;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t984;

    // 0xc9c9b9521ca77de8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t985;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t985;

    // 0xc9c9b9521ca77dea: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t986;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t986;

    // 0xc9c9b9521ca77dec: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t987;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t987;

    // 0xc9c9b9521ca77dee: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t988;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t988;

    // 0xc9c9b9521ca77df0: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t989;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t989;

    // 0xc9c9b9521ca77df2: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t990;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t990;

    // 0xc9c9b9521ca77df4: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t991;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t991;

    // 0xc9c9b9521ca77df6: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t992;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t992;

    // 0xc9c9b9521ca77df8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t993;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t993;

    // 0xc9c9b9521ca77dfa: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t994;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t994;

    // 0xc9c9b9521ca77dfc: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t995;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t995;

    // 0xc9c9b9521ca77dfe: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t996;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t996;

    // 0xc9c9b9521ca77e00: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t997;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t997;

    // 0xc9c9b9521ca77e02: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t998;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t998;

    // 0xc9c9b9521ca77e04: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t999;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t999;

    // 0xc9c9b9521ca77e06: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1000;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1000;

    // 0xc9c9b9521ca77e08: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1001;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1001;

    // 0xc9c9b9521ca77e0a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1002;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1002;

    // 0xc9c9b9521ca77e0c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1003;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1003;

    // 0xc9c9b9521ca77e0e: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1004;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1004;

    // 0xc9c9b9521ca77e10: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1005;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1005;

    // 0xc9c9b9521ca77e12: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1006;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1006;

    // 0xc9c9b9521ca77e14: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1007;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1007;

    // 0xc9c9b9521ca77e16: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1008;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1008;

    // 0xc9c9b9521ca77e18: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1009;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1009;

    // 0xc9c9b9521ca77e1a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1010;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1010;

    // 0xc9c9b9521ca77e1c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1011;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1011;

    // 0xc9c9b9521ca77e1e: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1012;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1012;

    // 0xc9c9b9521ca77e20: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1013;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1013;

    // 0xc9c9b9521ca77e22: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1014;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1014;

    // 0xc9c9b9521ca77e24: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1015;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1015;

    // 0xc9c9b9521ca77e26: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1016;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1016;

    // 0xc9c9b9521ca77e28: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1017;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t1017;
```

# Devirtualized pseudocode — chain bdll_18040b23c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040b23c` |
| seed | `0xac38770f929c7e4e` |
| insns_emulated | `4000` |
| expected_insns | `866` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a649f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1871 |
| raw mem_writes | 6389 |
| stmts after lifting | 4598 |
| constant-only writes before fold | 2545 |
| constant-only writes after fold  | 2545 |
| byte-stores coalesced | 271 |
| stmts killed by DCE | 1902 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff0c0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a64a1
```

## CSE common sub-expressions

```
    t1 = (v4472 ^ v4470)
    t2 = (v4474 * v4470)
    t3 = (v4485 >> 0x3c)
    t4 = (v4494 >> 0x20)
    t5 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
    t6 = (v4503 ^ v4481)
    t7 = (v4510 * v4470)
    t8 = (v4523 ^ v4521)
    t9 = (v4525 * v4521)
   t10 = (v4536 >> 0x3c)
   t11 = (v4545 >> 0x20)
   t12 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t13 = (v4554 ^ v4532)
   t14 = (v4561 * v4521)
   t15 = (v4517 ^ v4568)
   t16 = (v4579 ^ v4572)
   t17 = (v4590 ^ v4588)
   t18 = (v4592 * v4588)
   t19 = (v4603 >> 0x3c)
   t20 = (v4612 >> 0x20)
   t21 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t22 = (v4621 ^ v4599)
   t23 = (v4628 * v4588)
   t24 = (v4635 ^ v4568)
   t25 = (v4646 ^ v4639)
   t26 = (v4648 | v4581)
   t27 = concat(extract<63:8>(v4581), ((v4692 == 1) ? 0x1 : 0x0))
   t28 = (v4698 ^ v4696)
   t29 = (v4700 * v4696)
   t30 = (v4711 >> 0x3c)
   t31 = (v4722 >> 0x20)
   t32 = (v4724 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t33 = (v4731 ^ v4707)
   t34 = (v4738 * v4696)
   t35 = concat(0x0, (0x1 & ((v4692 == 1) ? 0x1 : 0x0)))
   t36 = (v4745 ^ v4568)
   t37 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t38 = (v4468 ^ v4782)
   t39 = (v4784 * v4782)
   t40 = (v4795 >> 0x3c)
   t41 = (v4804 >> 0x20)
   t42 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t43 = zext<?>(v4821)
   t44 = zext<?>(v4824)
   t45 = (v4813 ^ v4791)
   t46 = (v4843 * v4782)
   t47 = (v4850 ^ v4568)
   t48 = (v4854 - v4861)
   t49 = (v4877 + v4869)
   t50 = (v4879 * v4825)
   t51 = (v5065 ^ v5063)
   t52 = (v5067 * v5063)
   t53 = (v5078 >> 0x3c)
   t54 = (v5087 >> 0x20)
   t55 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
   t56 = (v5096 ^ v5074)
   t57 = (v5114 * v5063)
   t58 = (v5127 ^ v5125)
   t59 = (v5129 * v5125)
   t60 = (v5140 >> 0x3c)
   t61 = (v5149 >> 0x20)
   t62 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t63 = (v5158 ^ v5136)
   t64 = (v5165 * v5125)
   t65 = (v5121 ^ v5172)
   t66 = (v5183 ^ v5176)
   t67 = (v5207 ^ v5205)
   t68 = (v5209 * v5205)
   t69 = (v5220 >> 0x3c)
   t70 = (v5229 >> 0x20)
   t71 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t72 = (v5238 ^ v5216)
   t73 = (v5245 * v5205)
   t74 = (v5252 ^ v5172)
   t75 = (v5263 ^ v5256)
   t76 = concat(0x0, ((v5277 == 1) ? 0x1 : 0x0))
   t77 = (v5294 ^ v5292)
   t78 = (v5296 * v5292)
   t79 = (v5307 >> 0x3c)
   t80 = (v5316 >> 0x20)
   t81 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t82 = (v5325 ^ v5303)
   t83 = (v5332 * v5292)
   t84 = (v5339 ^ v5172)
   t85 = (v5350 ^ v5343)
   t86 = (v5272 | v5192)
   t87 = (v5359 | v5352)
   t88 = concat(0x0, ((v5371 == 0) ? 0x1 : 0x0))
   t89 = (v4887 + v4861)
   t90 = zext<?>(v5385)
   t91 = (v5404 - v5377)
   t92 = (v5406 * v5386)
   t93 = concat(extract<63:8>(v5309), 0x1)
   t94 = (v5516 - v5377)
   t95 = (v5518 - v5414)
   t96 = (v5534 + v5526)
   t97 = (v5414 + v5640)
   t98 = (v5644 + v5377)
   t99 = (v5633 - v5377)
  t100 = (v5654 - v5414)
  t101 = (v5662 - v5640)
  t102 = (v5678 - v5646)
  t103 = (v5670 - v5701)
  t104 = (v5713 + v5705)
  t105 = (v5646 + v4910)
  t106 = (v5723 + v5701)
  t107 = (v5739 + v5731)
  t108 = (v4923 - v5796)
  t109 = (v5798 - v5789)
  t110 = (v5814 + v5806)
  t111 = (v6003 - v5940)
  t112 = (v6005 + v6013)
  t113 = (v5352 | v5185)
  t114 = concat(0x0, ((v6035 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6109)
  t116 = (v6237 * v4825)
  t117 = (v6260 - v6262)
  t118 = (v6264 * v6272)
  t119 = (v6227 - v6245)
  t120 = (v6286 + v6278)
  t121 = (v6288 * v6272)
  t122 = (v6335 * v6262)
  t123 = (v6337 - v6274)
  t124 = (v6278 - v6300)
  t125 = (v6378 + v6370)
  t126 = (v6349 | v6317)
  t127 = (v6399 * v6015)
  t128 = (v6438 - v6401)
  t129 = (v6446 + v6454)
  t130 = (v6464 - v6401)
  t131 = (v6401 + v6436)
  t132 = (v6466 - v6484)
  t133 = (v6474 + v6484)
  t134 = (v6504 + v6496)
  t135 = (v6274 + v6262)
  t136 = (v6274 + v6351)
  t137 = -(v6543)
  t138 = (v6559 - v6262)
  t139 = (v6351 + v6541)
  t140 = (v6561 + v4990)
  t141 = (v6551 - v6585)
  t142 = (v6569 + v6585)
  t143 = (v6628 - v6630)
  t144 = (v6392 * v6632)
  t145 = (v6422 - v6630)
  t146 = (v6630 + v6640)
  t147 = (v6644 - v6640)
  t148 = (v6632 - v6640)
  t149 = (v6652 + v6676)
  t150 = (v6668 - v6676)
  t151 = (v6370 - v6388)
  t152 = (v6754 + v6746)
  t153 = (v6746 - v6764)
  t154 = (v6776 + v6768)
  t155 = (v6831 - v6833)
  t156 = (v6843 + v6833)
  t157 = (v7030 + v6245)
  t158 = (v7038 + v6296)
  t159 = (v7046 + v6388)
  t160 = (v7054 + v6764)
  t161 = (v7078 + v7070)
  t162 = (v7080 + v5764)
  t163 = (v7284 << 0x34)
  t164 = (v7349 | v7140)
  t165 = (v8255 & v8253)
  t166 = (0x38 + v8251)
  t167 = (v8277 >> 0x26)
  t168 = (v8275 & v8253)
  t169 = zext<?>(v8314)
  t170 = zext<?>(v8317)
  t171 = (v8318 << 0x26)
  t172 = (v8326 | v8299)
  t173 = (v8402 - v8333)
  t174 = (v8472 - v8333)
  t175 = (v8480 - v8414)
  t176 = (v8496 + v8488)
  t177 = (v8414 + v8333)
  t178 = (v8506 + v8508)
  t179 = (v8404 - v8414)
  t180 = (v8561 - v8508)
  t181 = (v8579 - v8577)
  t182 = (v8589 + v8577)
  t183 = zext<?>(v9166)
  t184 = (0x20 + v9213)
  t185 = (v9215 & v9217)
  t186 = zext<?>(v9236)
  t187 = zext<?>(v9239)
  t188 = (v9240 << 0x26)
  t189 = (v9248 | v9219)
  t190 = (v9264 - v9255)
  t191 = (0x40 + v9213)
  t192 = (v9284 & v9217)
  t193 = zext<?>(v9301)
  t194 = zext<?>(v9304)
  t195 = (v9305 << 0x26)
  t196 = (v9313 | v9286)
  t197 = (v9327 - v9320)
  t198 = zext<?>(v9341)
  t199 = (0x50 + v9213)
  t200 = (v9344 & v9217)
  t201 = zext<?>(v9361)
  t202 = (v9362 << 0x26)
  t203 = (v9370 | v9346)
  t204 = (v9384 - v9377)
  t205 = zext<?>(v9398)
  t206 = (v9412 - v9164)
  t207 = (v9424 - v9405)
  t208 = (v9434 + v9426)
  t209 = (v9405 + v9164)
  t210 = (v9448 + v9444)
  t211 = (v9416 - v9498)
  t212 = (v9513 + v9505)
  t213 = (v9498 + v9164)
  t214 = (v9527 + v9523)
  t215 = (v10891 ^ v10887)
  t216 = (v10893 * v10887)
  t217 = (v10904 >> 0x3c)
  t218 = (v10913 >> 0x20)
  t219 = (v10915 >> (zext<64>(extract<7:0>(v10906)) & 0x3f))
  t220 = (v10931 ^ v10929)
  t221 = (v10933 * v10929)
  t222 = (v10944 >> 0x3c)
  t223 = (v10953 >> 0x20)
  t224 = (v10955 >> (zext<64>(extract<7:0>(v10946)) & 0x3f))
  t225 = (v10922 ^ v10900)
  t226 = (v10969 * v10887)
  t227 = (v10962 ^ v10940)
  t228 = (v10980 * v10929)
  t229 = (v10976 ^ v10987)
  t230 = concat(0x9acdcc4e59d669, ((v11034 == 1) ? 0x1 : 0x0))
  t231 = (v11044 ^ v11042)
  t232 = (v11046 * v11042)
  t233 = (v11057 >> 0x3c)
  t234 = (v11066 >> 0x20)
  t235 = (v11068 >> (zext<64>(extract<7:0>(v11059)) & 0x3f))
  t236 = (v11075 ^ v11053)
  t237 = (v11082 * v11042)
  t238 = (v11089 ^ v10987)
  t239 = concat(extract<63:8>(v10900), ((v11108 == 1) ? 0x1 : 0x0))
  t240 = (v11118 ^ v11116)
  t241 = (v11120 * v11116)
  t242 = (v11131 >> 0x3c)
  t243 = (v11140 >> 0x20)
  t244 = (v11142 >> (zext<64>(extract<7:0>(v11133)) & 0x3f))
  t245 = (v11149 ^ v11127)
  t246 = (v11156 * v11116)
  t247 = (v11163 ^ v10987)
  t248 = concat(0xafc38038e7e55e, ((v11182 == 1) ? 0x1 : 0x0))
  t249 = (v10889 ^ v11190)
  t250 = (v11192 * v11190)
  t251 = (v11203 >> 0x3c)
  t252 = (v11212 >> 0x20)
  t253 = (v11214 >> (zext<64>(extract<7:0>(v11205)) & 0x3f))
  t254 = (v11221 ^ v11199)
  t255 = (v11228 * v11190)
  t256 = (v11235 ^ v10987)
  t257 = (v11257 - v10352)
  t258 = (v11259 - v10510)
  t259 = (v11267 - v11015)
  t260 = (v11291 + v11283)
  t261 = concat(extract<63:8>(v10900), (((v11108 == 1) ? 0x1 : 0x0) & ((v11034 == 1) ? 0x1 : 0x0)))
  t262 = concat(extract<63:8>(v10900), ((((v11108 == 1) ? 0x1 : 0x0) & ((v11034 == 1) ? 0x1 : 0x0)) & ((v11182 == 1) ? 0x1 : 0x0)))
  t263 = zext<?>(v11358)
  t264 = zext<?>(v11361)
  t265 = (v11293 * v11362)
  t266 = (v11335 + v11369)
  t267 = (v11570 | v11002)
  t268 = (v11554 * v11572)
  t269 = (v11562 + v11579)
  t270 = (v11593 - v9920)
  t271 = (v11595 + v11614)
  t272 = (v11624 & v9086)
  t273 = (v11633 - v11626)
  t274 = -(v11647)
  t275 = (v11635 - v11667)
  t276 = (v11486 - v11647)
  t277 = (v11694 + v11687)
  t278 = (v11647 + v11663)
  t279 = (v11702 - v11663)
  t280 = (v11746 + v11738)
  t281 = (v11748 * v11583)
  t282 = (v11767 + v11730)
  t283 = (v11807 * v11583)
  t284 = (v11815 + v11796)
  t285 = zext<?>(v11831)
  t286 = zext<?>(v11841)
  t287 = zext<?>(v11844)
  t288 = (v11852 >> 0x1f)
  t289 = (v11863 >> 0x1f)
  t290 = zext<?>(v11872)
  t291 = zext<?>(v11875)
  t292 = concat(0x0, (((~(v11892) & ~(v11896)) == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v11900)
  t294 = zext<?>(v11909)
  t295 = zext<?>(v11918)
  t296 = (v11910 << 0x1f)
  t297 = (v11845 | v11926)
  t298 = (v11940 >> 0x3e)
  t299 = (v11829 >> 0x3e)
  t300 = concat(extract<63:8>(v11949), (extract<7:0>(v11949) + extract<7:0>(v11942)))
  t301 = concat(extract<63:8>(v11974), (((~(v11966) & ~(v11970)) == 1) ? 0x1 : 0x0))
  t302 = concat(extract<63:8>(v11901), ((v12027 == 1) ? 0x1 : 0x0))
  t303 = concat(0x0, ((((~(v11892) & ~(v11896)) == 1) ? 0x1 : 0x0) & ((v12027 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, (((((~(v11892) & ~(v11896)) == 1) ? 0x1 : 0x0) & ((v12027 == 1) ? 0x1 : 0x0)) | (((~(v11966) & ~(v11970)) == 1) ? 0x1 : 0x0)))
  t305 = concat(0x0, ((((((~(v11892) & ~(v11896)) == 1) ? 0x1 : 0x0) & ((v12027 == 1) ? 0x1 : 0x0)) | (((~(v11966) & ~(v11970)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v11949) + extract<7:0>(v11942))))
  t306 = (v12053 & v11933)
  t307 = zext<?>(v12063)
  t308 = (v12064 << 0x3e)
  t309 = (v12055 + v12066)
  t310 = (v12083 + v11595)
  t311 = (v12073 + v12093)
  t312 = (v12101 - v12135)
  t313 = (v12117 - v12135)
  t314 = (v12125 + v12135)
  t315 = (v12169 * v12185)
  t316 = (v12177 + v12187)
  t317 = (v12221 * v12223)
  t318 = (v12264 * v12262)
  t319 = (v12266 + v12225)
  t320 = (v12258 * v12219)
  t321 = (v12282 * v12223)
  t322 = (v12223 * v12262)
  t323 = (v12284 + v9164)
  t324 = (v12292 + v12278)
  t325 = (v12288 + v12278)
  t326 = (v12270 + v12316)
  t327 = (v12308 - v12316)
  t328 = (v12336 * v12342)
  t329 = (v12351 + v12320)
  t330 = -(v12376)
  t331 = (v12376 >> 0x1c)
  t332 = (v12438 - v12431)
  t333 = (v12498 - v12431)
  t334 = (v12505 - v12473)
  t335 = (v12473 + v12431)
  t336 = (v12513 * v12349)
  t337 = (v12531 + v12521)
  t338 = (v12588 | v12529)
  t339 = (v12599 * v12592)
  t340 = (v12605 + v12601)
  t341 = (v12607 * v9112)
  t342 = (v12630 * v12592)
  t343 = (v12636 + v12632)
  t344 = (v12638 * v9125)
  t345 = (v12423 + v12431)
  t346 = (v12671 | v12678)
  t347 = (v12413 + v12694)
  t348 = -(v12694)
  t349 = (v12706 * v12687)
  t350 = (v12714 + v12698)
  t351 = zext<?>(v12726)
  t352 = extract<63:0>(v9398)
  t353 = -(v12729)
  t354 = extract<63:0>(v12726)
  t355 = -((v12741 + zext<?>(v12735)))
  t356 = concat(0x0, ((v11108 == 1) ? 0x1 : 0x0))
  t357 = concat(0x0, (((v11108 == 1) ? 0x1 : 0x0) & ((v11182 == 1) ? 0x1 : 0x0)))
  t358 = concat(0x0, ((((v11108 == 1) ? 0x1 : 0x0) & ((v11182 == 1) ? 0x1 : 0x0)) & ((v11034 == 1) ? 0x1 : 0x0)))
  t359 = zext<?>(v12910)
  t360 = zext<?>(v12913)
  t361 = zext<?>(v12921)
  t362 = (v12947 * v12940)
  t363 = (v12953 * v12733)
  t364 = extract<127:64>((zext<?>(v12953) * zext<?>(v12733)))
  t365 = (v12956 + v12949)
  t366 = (v12955 + v12729)
  t367 = ((v12960 + v12741) + zext<?>(v12970))
  t368 = (v13008 * v13010)
  t369 = (v13022 * v13016)
  t370 = (v13024 + v13012)
  t371 = (v13010 * v13020)
  t372 = (v13016 * v13006)
  t373 = (v13036 + v12488)
  t374 = (v13044 + v13040)
  t375 = (v13052 * v11583)
  t376 = (v13060 + v13028)
  t377 = zext<?>(v13072)
  t378 = extract<63:0>(v9341)
  t379 = -(v13075)
  t380 = extract<63:0>(v13072)
  t381 = -((v13087 + zext<?>(v13081)))
  t382 = (v13110 * v13079)
  t383 = extract<127:64>((zext<?>(v13110) * zext<?>(v13079)))
  t384 = (v13091 * v12940)
  t385 = (v13113 + v13117)
  t386 = (v13112 + v13075)
  t387 = ((v13121 + v13087) + zext<?>(v13131))
  t388 = (v13229 + v13227)
  t389 = (v13231 * v12678)
  t390 = (v13257 + v13265)
  t391 = (v13396 * v12678)
  t392 = (v13440 + v13404)
  t393 = (v13456 + v13448)
  t394 = (v13458 + v11386)
  t395 = zext<?>(v13548)
  t396 = zext<?>(v13559)
  t397 = (v13666 * v13664)
  t398 = (v13672 >> 0x20)
  t399 = (v13681 >> 0x3c)
  t400 = (v13674 >> (zext<64>(extract<7:0>(v13683)) & 0x3f))
  t401 = (v13690 ^ v13668)
  t402 = (v13699 * v13664)
  t403 = (v13706 ^ v13660)
  t404 = (v13697 << 0x27)
  t405 = (v13717 | v13528)
  t406 = (v13731 * v13710)
  t407 = (v13737 ^ v13660)
  t408 = (v13739 ^ v13733)
  t409 = (v13753 * v13710)
  t410 = (v13759 - v13755)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2050)
  t419 = extract<55:48>(v2050)
  t420 = extract<47:40>(v2050)
  t421 = extract<39:32>(v2050)
  t422 = extract<31:24>(v2050)
  t423 = extract<23:16>(v2050)
  t424 = extract<15:8>(v2050)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2048)
  t433 = extract<55:48>(v2048)
  t434 = extract<47:40>(v2048)
  t435 = extract<39:32>(v2048)
  t436 = extract<31:24>(v2048)
  t437 = extract<23:16>(v2048)
  t438 = extract<15:8>(v2048)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2055)
  t447 = extract<55:48>(v2055)
  t448 = extract<47:40>(v2055)
  t449 = extract<39:32>(v2055)
  t450 = extract<31:24>(v2055)
  t451 = extract<23:16>(v2055)
  t452 = extract<15:8>(v2055)
  t453 = extract<63:56>(v2054)
  t454 = extract<55:48>(v2054)
  t455 = extract<47:40>(v2054)
  t456 = extract<39:32>(v2054)
  t457 = extract<31:24>(v2054)
  t458 = extract<23:16>(v2054)
  t459 = extract<15:8>(v2054)
  t460 = extract<63:56>(v2051)
  t461 = extract<55:48>(v2051)
  t462 = extract<47:40>(v2051)
  t463 = extract<39:32>(v2051)
  t464 = extract<31:24>(v2051)
  t465 = extract<23:16>(v2051)
  t466 = extract<15:8>(v2051)
  t467 = extract<63:56>(v2247)
  t468 = extract<55:48>(v2247)
  t469 = extract<47:40>(v2247)
  t470 = extract<39:32>(v2247)
  t471 = extract<31:24>(v2247)
  t472 = extract<23:16>(v2247)
  t473 = extract<15:8>(v2247)
  t474 = extract<63:56>(v2058)
  t475 = extract<55:48>(v2058)
  t476 = extract<47:40>(v2058)
  t477 = extract<39:32>(v2058)
  t478 = extract<31:24>(v2058)
  t479 = extract<23:16>(v2058)
  t480 = extract<15:8>(v2058)
  t481 = extract<63:56>(v2053)
  t482 = extract<55:48>(v2053)
  t483 = extract<47:40>(v2053)
  t484 = extract<39:32>(v2053)
  t485 = extract<31:24>(v2053)
  t486 = extract<23:16>(v2053)
  t487 = extract<15:8>(v2053)
  t488 = extract<63:56>(v2057)
  t489 = extract<55:48>(v2057)
  t490 = extract<47:40>(v2057)
  t491 = extract<39:32>(v2057)
  t492 = extract<31:24>(v2057)
  t493 = extract<23:16>(v2057)
  t494 = extract<15:8>(v2057)
  t495 = (v4756 - v4763)
  t496 = (0x1 & ((v4692 == 1) ? 0x1 : 0x0))
  t497 = zext<?>(v4820)
  t498 = (extract<31:0>(v4780) & v4821)
  t499 = extract<63:56>(v4825)
  t500 = extract<55:48>(v4825)
  t501 = extract<47:40>(v4825)
  t502 = extract<39:32>(v4825)
  t503 = extract<31:24>(v4824)
  t504 = extract<23:16>(v4824)
  t505 = extract<15:8>(v4824)
  t506 = extract<63:56>(v4951)
  t507 = extract<55:48>(v4951)
  t508 = extract<47:40>(v4951)
  t509 = extract<39:32>(v4951)
  t510 = extract<31:24>(v4951)
  t511 = extract<23:16>(v4951)
  t512 = extract<15:8>(v4951)
  t513 = extract<63:56>(v4964)
  t514 = extract<55:48>(v4964)
  t515 = extract<47:40>(v4964)
  t516 = extract<39:32>(v4964)
  t517 = extract<31:24>(v4964)
  t518 = extract<23:16>(v4964)
  t519 = extract<15:8>(v4964)
  t520 = extract<63:56>(v4977)
  t521 = extract<55:48>(v4977)
  t522 = extract<47:40>(v4977)
  t523 = extract<39:32>(v4977)
  t524 = extract<31:24>(v4977)
  t525 = extract<23:16>(v4977)
  t526 = extract<15:8>(v4977)
  t527 = extract<63:56>(v4990)
  t528 = extract<55:48>(v4990)
  t529 = extract<47:40>(v4990)
  t530 = extract<39:32>(v4990)
  t531 = extract<31:24>(v4990)
  t532 = extract<23:16>(v4990)
  t533 = extract<15:8>(v4990)
  t534 = extract<63:56>(v5003)
  t535 = extract<55:48>(v5003)
  t536 = extract<47:40>(v5003)
  t537 = extract<39:32>(v5003)
  t538 = extract<31:24>(v5003)
  t539 = extract<23:16>(v5003)
  t540 = extract<15:8>(v5003)
  t541 = extract<63:56>(v5016)
  t542 = extract<55:48>(v5016)
  t543 = extract<47:40>(v5016)
  t544 = extract<39:32>(v5016)
  t545 = extract<31:24>(v5016)
  t546 = extract<23:16>(v5016)
  t547 = extract<15:8>(v5016)
  t548 = extract<63:56>(v5029)
  t549 = extract<55:48>(v5029)
  t550 = extract<47:40>(v5029)
  t551 = extract<39:32>(v5029)
  t552 = extract<31:24>(v5029)
  t553 = extract<23:16>(v5029)
  t554 = extract<15:8>(v5029)
  t555 = extract<63:56>(v5185)
  t556 = extract<55:48>(v5185)
  t557 = extract<47:40>(v5185)
  t558 = extract<39:32>(v5185)
  t559 = extract<31:24>(v5185)
  t560 = extract<23:16>(v5185)
  t561 = extract<15:8>(v5185)
  t562 = (extract<31:0>(v5375) & 0x1)
  t563 = extract<63:56>(v5386)
  t564 = extract<55:48>(v5386)
  t565 = extract<47:40>(v5386)
  t566 = extract<39:32>(v5386)
  t567 = extract<31:24>(v5385)
  t568 = extract<23:16>(v5385)
  t569 = extract<15:8>(v5385)
  t570 = extract<63:56>(v5764)
  t571 = extract<55:48>(v5764)
  t572 = extract<47:40>(v5764)
  t573 = extract<39:32>(v5764)
  t574 = extract<31:24>(v5764)
  t575 = extract<23:16>(v5764)
  t576 = extract<15:8>(v5764)
  t577 = extract<63:56>(v5772)
  t578 = extract<55:48>(v5772)
  t579 = extract<47:40>(v5772)
  t580 = extract<39:32>(v5772)
  t581 = extract<31:24>(v5772)
  t582 = extract<23:16>(v5772)
  t583 = extract<15:8>(v5772)
  t584 = (extract<31:0>(v6107) & extract<31:0>(v6105))
  t585 = extract<63:56>(v6245)
  t586 = extract<55:48>(v6245)
  t587 = extract<47:40>(v6245)
  t588 = extract<39:32>(v6245)
  t589 = extract<31:24>(v6245)
  t590 = extract<23:16>(v6245)
  t591 = extract<15:8>(v6245)
  t592 = extract<63:56>(v6296)
  t593 = extract<55:48>(v6296)
  t594 = extract<47:40>(v6296)
  t595 = extract<39:32>(v6296)
  t596 = extract<31:24>(v6296)
  t597 = extract<23:16>(v6296)
  t598 = extract<15:8>(v6296)
  t599 = extract<63:56>(v6317)
  t600 = extract<55:48>(v6317)
  t601 = extract<47:40>(v6317)
  t602 = extract<39:32>(v6317)
  t603 = extract<31:24>(v6109)
  t604 = extract<23:16>(v6109)
  t605 = extract<15:8>(v6109)
  t606 = extract<63:56>(v6520)
  t607 = extract<55:48>(v6520)
  t608 = extract<47:40>(v6520)
  t609 = extract<39:32>(v6520)
  t610 = extract<31:24>(v6520)
  t611 = extract<23:16>(v6520)
  t612 = extract<15:8>(v6520)
  t613 = extract<63:56>(v6609)
  t614 = extract<55:48>(v6609)
  t615 = extract<47:40>(v6609)
  t616 = extract<39:32>(v6609)
  t617 = extract<31:24>(v6609)
  t618 = extract<23:16>(v6609)
  t619 = extract<15:8>(v6609)
  t620 = extract<63:56>(v6700)
  t621 = extract<55:48>(v6700)
  t622 = extract<47:40>(v6700)
  t623 = extract<39:32>(v6700)
  t624 = extract<31:24>(v6700)
  t625 = extract<23:16>(v6700)
  t626 = extract<15:8>(v6700)
  t627 = extract<63:56>(v6847)
  t628 = extract<55:48>(v6847)
  t629 = extract<47:40>(v6847)
  t630 = extract<39:32>(v6847)
  t631 = extract<31:24>(v6847)
  t632 = extract<23:16>(v6847)
  t633 = extract<15:8>(v6847)
  t634 = extract<63:56>(v7146)
  t635 = extract<55:48>(v7146)
  t636 = extract<47:40>(v7146)
  t637 = extract<39:32>(v7146)
  t638 = extract<31:24>(v7146)
  t639 = extract<23:16>(v7146)
  t640 = extract<15:8>(v7146)
  t641 = extract<63:56>(v7150)
  t642 = extract<55:48>(v7150)
  t643 = extract<47:40>(v7150)
  t644 = extract<39:32>(v7150)
  t645 = extract<31:24>(v7150)
  t646 = extract<23:16>(v7150)
  t647 = extract<15:8>(v7150)
  t648 = extract<63:56>(v7166)
  t649 = extract<55:48>(v7166)
  t650 = extract<47:40>(v7166)
  t651 = extract<39:32>(v7166)
  t652 = extract<31:24>(v7166)
  t653 = extract<23:16>(v7166)
  t654 = extract<15:8>(v7166)
  t655 = extract<63:56>(v7158)
  t656 = extract<55:48>(v7158)
  t657 = extract<47:40>(v7158)
  t658 = extract<39:32>(v7158)
  t659 = extract<31:24>(v7158)
  t660 = extract<23:16>(v7158)
  t661 = extract<15:8>(v7158)
  t662 = extract<63:56>(v7458)
  t663 = extract<55:48>(v7458)
  t664 = extract<47:40>(v7458)
  t665 = extract<39:32>(v7458)
  t666 = extract<31:24>(v7458)
  t667 = extract<23:16>(v7458)
  t668 = extract<15:8>(v7458)
  t669 = extract<63:56>(v7582)
  t670 = extract<55:48>(v7582)
  t671 = extract<47:40>(v7582)
  t672 = extract<39:32>(v7582)
  t673 = extract<31:24>(v7582)
  t674 = extract<23:16>(v7582)
  t675 = extract<15:8>(v7582)
  t676 = extract<63:56>(v7499)
  t677 = extract<55:48>(v7499)
  t678 = extract<47:40>(v7499)
  t679 = extract<39:32>(v7499)
  t680 = extract<31:24>(v7499)
  t681 = extract<23:16>(v7499)
  t682 = extract<15:8>(v7499)
  t683 = extract<63:56>(v7442)
  t684 = extract<55:48>(v7442)
  t685 = extract<47:40>(v7442)
  t686 = extract<39:32>(v7442)
  t687 = extract<31:24>(v7442)
  t688 = extract<23:16>(v7442)
  t689 = extract<15:8>(v7442)
  t690 = extract<63:56>(v7444)
  t691 = extract<55:48>(v7444)
  t692 = extract<47:40>(v7444)
  t693 = extract<39:32>(v7444)
  t694 = extract<31:24>(v7444)
  t695 = extract<23:16>(v7444)
  t696 = extract<15:8>(v7444)
  t697 = extract<63:56>(v7514)
  t698 = extract<55:48>(v7514)
  t699 = extract<47:40>(v7514)
  t700 = extract<39:32>(v7514)
  t701 = extract<31:24>(v7514)
  t702 = extract<23:16>(v7514)
  t703 = extract<15:8>(v7514)
  t704 = extract<63:56>(v7511)
  t705 = extract<55:48>(v7511)
  t706 = extract<47:40>(v7511)
  t707 = extract<39:32>(v7511)
  t708 = extract<31:24>(v7511)
  t709 = extract<23:16>(v7511)
  t710 = extract<15:8>(v7511)
  t711 = extract<63:56>(v7709)
  t712 = extract<55:48>(v7709)
  t713 = extract<47:40>(v7709)
  t714 = extract<39:32>(v7709)
  t715 = extract<31:24>(v7709)
  t716 = extract<23:16>(v7709)
  t717 = extract<15:8>(v7709)
  t718 = extract<63:56>(v7706)
  t719 = extract<55:48>(v7706)
  t720 = extract<47:40>(v7706)
  t721 = extract<39:32>(v7706)
  t722 = extract<31:24>(v7706)
  t723 = extract<23:16>(v7706)
  t724 = extract<15:8>(v7706)
  t725 = extract<63:56>(v7505)
  t726 = extract<55:48>(v7505)
  t727 = extract<47:40>(v7505)
  t728 = extract<39:32>(v7505)
  t729 = extract<31:24>(v7505)
  t730 = extract<23:16>(v7505)
  t731 = extract<15:8>(v7505)
  t732 = extract<63:56>(v7170)
  t733 = extract<55:48>(v7170)
  t734 = extract<47:40>(v7170)
  t735 = extract<39:32>(v7170)
  t736 = extract<31:24>(v7170)
  t737 = extract<23:16>(v7170)
  t738 = extract<15:8>(v7170)
  t739 = extract<63:56>(v7870)
  t740 = extract<55:48>(v7870)
  t741 = extract<47:40>(v7870)
  t742 = extract<39:32>(v7870)
  t743 = extract<31:24>(v7870)
  t744 = extract<23:16>(v7870)
  t745 = extract<15:8>(v7870)
  t746 = extract<63:56>(v7180)
  t747 = extract<55:48>(v7180)
  t748 = extract<47:40>(v7180)
  t749 = extract<39:32>(v7180)
  t750 = extract<31:24>(v7180)
  t751 = extract<23:16>(v7180)
  t752 = extract<15:8>(v7180)
  t753 = extract<63:56>(v8257)
  t754 = extract<55:48>(v8257)
  t755 = extract<47:40>(v8257)
  t756 = extract<39:32>(v8257)
  t757 = extract<31:24>(v8257)
  t758 = extract<23:16>(v8257)
  t759 = extract<15:8>(v8257)
  t760 = extract<63:56>(v8251)
  t761 = extract<55:48>(v8251)
  t762 = extract<47:40>(v8251)
  t763 = extract<39:32>(v8251)
  t764 = extract<31:24>(v8251)
  t765 = extract<23:16>(v8251)
  t766 = extract<15:8>(v8251)
  t767 = (v8299 - 0x38)
  t768 = extract<31:0>(v8292)
  t769 = (v8314 + zext<?>(v8308))
  t770 = extract<63:56>(v9060)
  t771 = extract<55:48>(v9060)
  t772 = extract<47:40>(v9060)
  t773 = extract<39:32>(v9060)
  t774 = extract<31:24>(v9060)
  t775 = extract<23:16>(v9060)
  t776 = extract<15:8>(v9060)
  t777 = extract<63:56>(v9073)
  t778 = extract<55:48>(v9073)
  t779 = extract<47:40>(v9073)
  t780 = extract<39:32>(v9073)
  t781 = extract<31:24>(v9073)
  t782 = extract<23:16>(v9073)
  t783 = extract<15:8>(v9073)
  t784 = extract<63:56>(v9086)
  t785 = extract<55:48>(v9086)
  t786 = extract<47:40>(v9086)
  t787 = extract<39:32>(v9086)
  t788 = extract<31:24>(v9086)
  t789 = extract<23:16>(v9086)
  t790 = extract<15:8>(v9086)
  t791 = extract<63:56>(v9112)
  t792 = extract<55:48>(v9112)
  t793 = extract<47:40>(v9112)
  t794 = extract<39:32>(v9112)
  t795 = extract<31:24>(v9112)
  t796 = extract<23:16>(v9112)
  t797 = extract<15:8>(v9112)
  t798 = extract<63:56>(v9125)
  t799 = extract<55:48>(v9125)
  t800 = extract<47:40>(v9125)
  t801 = extract<39:32>(v9125)
  t802 = extract<31:24>(v9125)
  t803 = extract<23:16>(v9125)
  t804 = extract<15:8>(v9125)
  t805 = extract<31:0>(v7180)
  t806 = extract<63:56>(v8635)
  t807 = extract<55:48>(v8635)
  t808 = extract<47:40>(v8635)
  t809 = extract<39:32>(v8635)
  t810 = extract<31:24>(v8635)
  t811 = extract<23:16>(v8635)
  t812 = extract<15:8>(v8635)
  t813 = (v9219 - v9226)
  t814 = (v9236 + zext<?>(v9230))
  t815 = (v9286 - 0x40)
  t816 = (v9301 + zext<?>(v9295))
  t817 = concat(v3528, v3529, v3530, v3531, v3532, v3533, v3534, v3535, v9203, v9204, v9205, v9206, v9207, v9208, v9209, v9281)
  t818 = (v9346 - v9226)
  t819 = (extract<31:0>(v8292) + zext<?>(v9355))
  t820 = extract<63:56>(v9164)
  t821 = extract<55:48>(v9164)
  t822 = extract<47:40>(v9164)
  t823 = extract<39:32>(v9164)
  t824 = extract<31:24>(v9164)
  t825 = extract<23:16>(v9164)
  t826 = extract<15:8>(v9164)
  t827 = extract<31:24>(v10174)
  t828 = extract<23:16>(v10174)
  t829 = extract<15:8>(v10174)
  t830 = extract<31:0>(v10174)
  t831 = (v11019 - v11026)
  t832 = ((v11034 == 1) ? 0x1 : 0x0)
  t833 = (v11093 - v11100)
  t834 = ((v11108 == 1) ? 0x1 : 0x0)
  t835 = (v11167 - v11174)
  t836 = ((v11182 == 1) ? 0x1 : 0x0)
  t837 = extract<63:56>(v11239)
  t838 = extract<55:48>(v11239)
  t839 = extract<47:40>(v11239)
  t840 = extract<39:32>(v11239)
  t841 = extract<31:24>(v11239)
  t842 = extract<23:16>(v11239)
  t843 = extract<15:8>(v11239)
  t844 = ((((v11108 == 1) ? 0x1 : 0x0) & ((v11034 == 1) ? 0x1 : 0x0)) & ((v11182 == 1) ? 0x1 : 0x0))
  t845 = zext<?>(v11357)
  t846 = (v11358 & 0x1)
  t847 = extract<63:56>(v11362)
  t848 = extract<55:48>(v11362)
  t849 = extract<47:40>(v11362)
  t850 = extract<39:32>(v11362)
  t851 = extract<31:24>(v11361)
  t852 = extract<23:16>(v11361)
  t853 = extract<15:8>(v11361)
  t854 = extract<63:56>(v11386)
  t855 = extract<55:48>(v11386)
  t856 = extract<47:40>(v11386)
  t857 = extract<39:32>(v11386)
  t858 = extract<31:24>(v11386)
  t859 = extract<23:16>(v11386)
  t860 = extract<15:8>(v11386)
  t861 = extract<63:56>(v11595)
  t862 = extract<55:48>(v11595)
  t863 = extract<47:40>(v11595)
  t864 = extract<39:32>(v11595)
  t865 = extract<31:24>(v11595)
  t866 = extract<23:16>(v11595)
  t867 = extract<15:8>(v11595)
  t868 = extract<63:56>(v11583)
  t869 = extract<55:48>(v11583)
  t870 = extract<47:40>(v11583)
  t871 = extract<39:32>(v11583)
  t872 = extract<31:24>(v11583)
  t873 = extract<23:16>(v11583)
  t874 = extract<15:8>(v11583)
  t875 = (extract<31:0>(v11622) & 0x7fffffff)
  t876 = extract<31:0>((v11839 + v11829))
  t877 = (v11841 & 0x7fffffff)
  t878 = extract<31:0>(v11865)
  t879 = (v11872 & 0x7fffffff)
  t880 = (v11831 - v11844)
  t881 = (extract<31:0>(v11856) + extract<31:0>(v11898))
  t882 = (extract<31:0>(v11865) + v11900)
  t883 = (0x7fffffff & v11909)
  t884 = (v11875 - v11918)
  t885 = extract<63:56>(v11974)
  t886 = extract<55:48>(v11974)
  t887 = extract<47:40>(v11974)
  t888 = extract<39:32>(v11974)
  t889 = extract<31:24>(v11974)
  t890 = extract<23:16>(v11974)
  t891 = extract<15:8>(v11974)
  t892 = extract<63:56>(v11819)
  t893 = extract<55:48>(v11819)
  t894 = extract<47:40>(v11819)
  t895 = extract<39:32>(v11819)
  t896 = extract<31:24>(v11819)
  t897 = extract<23:16>(v11819)
  t898 = extract<15:8>(v11819)
  t899 = extract<63:56>(v11585)
  t900 = extract<55:48>(v11585)
  t901 = extract<47:40>(v11585)
  t902 = extract<39:32>(v11585)
  t903 = extract<31:24>(v11585)
  t904 = extract<23:16>(v11585)
  t905 = extract<15:8>(v11585)
  t906 = extract<63:56>(v11771)
  t907 = extract<55:48>(v11771)
  t908 = extract<47:40>(v11771)
  t909 = extract<39:32>(v11771)
  t910 = extract<31:24>(v11771)
  t911 = extract<23:16>(v11771)
  t912 = extract<15:8>(v11771)
  t913 = (v11900 & 0x7fffffff)
  t914 = ((((((~(v11892) & ~(v11896)) == 1) ? 0x1 : 0x0) & ((v12027 == 1) ? 0x1 : 0x0)) | (((~(v11966) & ~(v11970)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v11949) + extract<7:0>(v11942)))
  t915 = zext<?>(v12062)
  t916 = extract<63:56>(v12191)
  t917 = extract<55:48>(v12191)
  t918 = extract<47:40>(v12191)
  t919 = extract<39:32>(v12191)
  t920 = extract<31:24>(v12191)
  t921 = extract<23:16>(v12191)
  t922 = extract<15:8>(v12191)
  t923 = extract<63:56>(v12355)
  t924 = extract<55:48>(v12355)
  t925 = extract<47:40>(v12355)
  t926 = extract<39:32>(v12355)
  t927 = extract<31:24>(v12355)
  t928 = extract<23:16>(v12355)
  t929 = extract<15:8>(v12355)
  t930 = extract<63:56>(v12535)
  t931 = extract<55:48>(v12535)
  t932 = extract<47:40>(v12535)
  t933 = extract<39:32>(v12535)
  t934 = extract<31:24>(v12535)
  t935 = extract<23:16>(v12535)
  t936 = extract<15:8>(v12535)
  t937 = extract<63:56>(v12615)
  t938 = extract<55:48>(v12615)
  t939 = extract<47:40>(v12615)
  t940 = extract<39:32>(v12615)
  t941 = extract<31:24>(v12615)
  t942 = extract<23:16>(v12615)
  t943 = extract<15:8>(v12615)
  t944 = extract<63:56>(v12646)
  t945 = extract<55:48>(v12646)
  t946 = extract<47:40>(v12646)
  t947 = extract<39:32>(v12646)
  t948 = extract<31:24>(v12646)
  t949 = extract<23:16>(v12646)
  t950 = extract<15:8>(v12646)
  t951 = concat(extract<31:0>((v9398 >> 0x60)), extract<31:0>((v9398 >> 0x40)), extract<31:0>((v9398 >> 0x60)), extract<31:0>((v9398 >> 0x40)))
  t952 = extract<63:56>(v12718)
  t953 = extract<55:48>(v12718)
  t954 = extract<47:40>(v12718)
  t955 = extract<39:32>(v12718)
  t956 = extract<31:24>(v12718)
  t957 = extract<23:16>(v12718)
  t958 = extract<15:8>(v12718)
  t959 = ((((v11108 == 1) ? 0x1 : 0x0) & ((v11182 == 1) ? 0x1 : 0x0)) & ((v11034 == 1) ? 0x1 : 0x0))
  t960 = zext<?>(v12909)
  t961 = (v12910 & 0x1)
  t962 = (v12913 | 0x1)
  t963 = extract<63:56>(v12968)
  t964 = extract<55:48>(v12968)
  t965 = extract<47:40>(v12968)
  t966 = extract<39:32>(v12968)
  t967 = extract<31:24>(v12968)
  t968 = extract<23:16>(v12968)
  t969 = extract<15:8>(v12968)
  t970 = extract<63:56>(v12976)
  t971 = extract<55:48>(v12976)
  t972 = extract<47:40>(v12976)
  t973 = extract<39:32>(v12976)
  t974 = extract<31:24>(v12976)
  t975 = extract<23:16>(v12976)
  t976 = extract<15:8>(v12976)
  t977 = concat(extract<31:0>((v9341 >> 0x60)), extract<31:0>((v9341 >> 0x40)), extract<31:0>((v9341 >> 0x60)), extract<31:0>((v9341 >> 0x40)))
  t978 = extract<63:56>(v13064)
  t979 = extract<55:48>(v13064)
  t980 = extract<47:40>(v13064)
  t981 = extract<39:32>(v13064)
  t982 = extract<31:24>(v13064)
  t983 = extract<23:16>(v13064)
  t984 = extract<15:8>(v13064)
  t985 = extract<63:56>(v13129)
  t986 = extract<55:48>(v13129)
  t987 = extract<47:40>(v13129)
  t988 = extract<39:32>(v13129)
  t989 = extract<31:24>(v13129)
  t990 = extract<23:16>(v13129)
  t991 = extract<15:8>(v13129)
  t992 = extract<63:56>(v13137)
  t993 = extract<55:48>(v13137)
  t994 = extract<47:40>(v13137)
  t995 = extract<39:32>(v13137)
  t996 = extract<31:24>(v13137)
  t997 = extract<23:16>(v13137)
  t998 = extract<15:8>(v13137)
  t999 = extract<63:56>(v13269)
  t1000 = extract<55:48>(v13269)
  t1001 = extract<47:40>(v13269)
  t1002 = extract<39:32>(v13269)
  t1003 = extract<31:24>(v13269)
  t1004 = extract<23:16>(v13269)
  t1005 = extract<15:8>(v13269)
  t1006 = concat(v12996, v12997, v12998, v12999, v13000, v13001, v13002, v13003, v12985, v12986, v12987, v12988, v12989, v12990, v12991, v12992)
  t1007 = concat(v13157, v13158, v13159, v13160, v13161, v13162, v13163, v13164, v13146, v13147, v13148, v13149, v13150, v13151, v13152, v13153)
  t1008 = extract<63:56>(v13522)
  t1009 = extract<55:48>(v13522)
  t1010 = extract<47:40>(v13522)
  t1011 = extract<39:32>(v13522)
  t1012 = extract<31:24>(v13522)
  t1013 = extract<23:16>(v13522)
  t1014 = extract<15:8>(v13522)
  t1015 = extract<63:56>(v13526)
  t1016 = extract<55:48>(v13526)
  t1017 = extract<47:40>(v13526)
  t1018 = extract<39:32>(v13526)
  t1019 = extract<31:24>(v13526)
  t1020 = extract<23:16>(v13526)
  t1021 = extract<15:8>(v13526)
  t1022 = extract<63:56>(v13542)
  t1023 = extract<55:48>(v13542)
  t1024 = extract<47:40>(v13542)
  t1025 = extract<39:32>(v13542)
  t1026 = extract<31:24>(v13542)
  t1027 = extract<23:16>(v13542)
  t1028 = extract<15:8>(v13542)
  t1029 = extract<63:56>(v13500)
  t1030 = extract<55:48>(v13500)
  t1031 = extract<47:40>(v13500)
  t1032 = extract<39:32>(v13500)
  t1033 = extract<31:24>(v13500)
  t1034 = extract<23:16>(v13500)
  t1035 = extract<15:8>(v13500)
  t1036 = extract<63:56>(v13557)
  t1037 = extract<55:48>(v13557)
  t1038 = extract<47:40>(v13557)
  t1039 = extract<39:32>(v13557)
  t1040 = extract<31:24>(v13557)
  t1041 = extract<23:16>(v13557)
  t1042 = extract<15:8>(v13557)
  t1043 = extract<63:56>(v13534)
  t1044 = extract<55:48>(v13534)
  t1045 = extract<47:40>(v13534)
  t1046 = extract<39:32>(v13534)
  t1047 = extract<31:24>(v13534)
  t1048 = extract<23:16>(v13534)
  t1049 = extract<15:8>(v13534)
  t1050 = extract<7:0>(v13755)
  t1051 = (0x2 * extract<7:0>(v13755))
  t1052 = (0x3 * extract<7:0>(v13755))
  t1053 = (0x4 * extract<7:0>(v13755))
  t1054 = (0x5 * extract<7:0>(v13755))
  t1055 = (0x6 * extract<7:0>(v13755))
  t1056 = (0x7 * extract<7:0>(v13755))
  t1057 = (0x8 * extract<7:0>(v13755))
  t1058 = (0x9 * extract<7:0>(v13755))
  t1059 = (0xa * extract<7:0>(v13755))
  t1060 = (0xb * extract<7:0>(v13755))
  t1061 = (0xc * extract<7:0>(v13755))
  t1062 = (0xd * extract<7:0>(v13755))
  t1063 = (0xe * extract<7:0>(v13755))
  t1064 = (0xf * extract<7:0>(v13755))
  t1065 = (0x10 * extract<7:0>(v13755))
  t1066 = (0x11 * extract<7:0>(v13755))
  t1067 = (0x12 * extract<7:0>(v13755))
  t1068 = (0x13 * extract<7:0>(v13755))
  t1069 = (0x14 * extract<7:0>(v13755))
  t1070 = (0x15 * extract<7:0>(v13755))
  t1071 = (0x16 * extract<7:0>(v13755))
  t1072 = (0x17 * extract<7:0>(v13755))
  t1073 = (0x18 * extract<7:0>(v13755))
  t1074 = (0x19 * extract<7:0>(v13755))
  t1075 = (0x1a * extract<7:0>(v13755))
  t1076 = (0x1b * extract<7:0>(v13755))
  t1077 = (0x1c * extract<7:0>(v13755))
  t1078 = (0x1d * extract<7:0>(v13755))
  t1079 = (0x1e * extract<7:0>(v13755))
  t1080 = (0x1f * extract<7:0>(v13755))
  t1081 = (0x20 * extract<7:0>(v13755))
  t1082 = (0x21 * extract<7:0>(v13755))
  t1083 = (0x22 * extract<7:0>(v13755))
  t1084 = (0x23 * extract<7:0>(v13755))
  t1085 = (0x24 * extract<7:0>(v13755))
  t1086 = (0x25 * extract<7:0>(v13755))
  t1087 = (0x26 * extract<7:0>(v13755))
  t1088 = (0x27 * extract<7:0>(v13755))
  t1089 = (0x28 * extract<7:0>(v13755))
  t1090 = (0x29 * extract<7:0>(v13755))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181503837: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813b624a: mov rbp, rsp
    rbp = v2770;

    // 0x1813b6258: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1813b6264: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1813b626c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1813b6297: mov rbx, rdx
    rbx = v2851;

    // 0x1813b62cd: mov r10, rcx
    r10 = v2917;

    // 0x1813b62da: mov rdx, r9
    rdx = v2816;

    // 0x1813b62dd: xor rdx, rax
    rdx = v2927;

    // 0x1813b62e4: mov rcx, rdx
    rcx = v2938;

    // 0x1813b62eb: mov r14, rdx
    r14 = v2938;

    // 0x1813b62ff: mov rdi, r9
    rdi = v2816;

    // 0x1813b6302: xor rdi, rsi
    rdi = v2967;

    // 0x1813b6309: mov rcx, rdi
    rcx = v2978;

    // 0x1813b6310: mov r8, rdi
    r8 = v2978;

    // 0x1813b6342: mov rsi, r9
    rsi = v2816;

    // 0x1813b6345: xor rsi, rax
    rsi = v3045;

    // 0x1813b634c: mov rcx, rsi
    rcx = v3056;

    // 0x1813b6353: mov rdi, rsi
    rdi = v3056;

    // 0x1813b6360: imul r10, rbx
    r10 = v2925;

    // 0x1813b638e: mov rsi, r9
    rsi = v2816;

    // 0x1813b6391: xor rsi, rdx
    rsi = v3143;

    // 0x1813b6398: mov rcx, rsi
    rcx = v3154;

    // 0x1813b639f: mov rdi, rsi
    rdi = v3154;

    // 0x1813b63f1: mov rsi, rax
    rsi = v3263;

    // 0x1813b63f4: mov r8, rax
    r8 = v3263;

    // 0x1813b63f7: xor rsi, rdx
    rsi = v3265;

    // 0x1813b63fe: mov rcx, rsi
    rcx = v3278;

    // 0x1813b6405: mov rax, rsi
    rax = v3278;

    // 0x1813b641c: mov rdi, r8
    rdi = v3269;

    // 0x1813b641f: xor rdi, rsi
    rdi = v3314;

    // 0x1813b6426: mov rcx, rdi
    rcx = v3325;

    // 0x1813b642d: mov r11, rdi
    r11 = v3325;

    // 0x1813b6475: mov rdx, r8
    rdx = v3269;

    // 0x1813b6478: xor rdx, rax
    rdx = v3416;

    // 0x1813b647f: mov rcx, rdx
    rcx = v3438;

    // 0x1813b6486: mov rsi, rdx
    rsi = v3438;

    // 0x1813b64b7: mov r15, rax
    r15 = v3523;

    // 0x1813b64cb: mov rdx, r8
    rdx = v3269;

    // 0x1813b64ce: xor rdx, rax
    rdx = v3538;

    // 0x1813b64d5: mov rcx, rdx
    rcx = v3549;

    // 0x1813b64dc: mov rsi, rdx
    rsi = v3549;

    // 0x1813b651e: mov r12, r9
    r12 = v2816;

    // 0x1813b6521: mov rsi, r9
    rsi = v2816;

    // 0x1813b6524: xor rsi, rdx
    rsi = v3646;

    // 0x1813b652b: mov rcx, rsi
    rcx = v3659;

    // 0x1813b6532: mov rax, rsi
    rax = v3659;

    // 0x1813b6549: mov r8, r9
    r8 = v2816;

    // 0x1813b654c: xor r8, rsi
    r8 = v3695;

    // 0x1813b6553: mov rcx, r8
    rcx = v3706;

    // 0x1813b655a: mov r11, r8
    r11 = v3706;

    // 0x1813b6595: mov rdx, r9
    rdx = v2816;

    // 0x1813b6598: xor rdx, rax
    rdx = v3783;

    // 0x1813b659f: mov rcx, rdx
    rcx = v3794;

    // 0x1813b65a6: mov rsi, rdx
    rsi = v3794;

    // 0x1813b65de: mov rdx, r9
    rdx = v2816;

    // 0x1813b65e8: xor rdx, rax
    rdx = v3868;

    // 0x1813b65ef: mov rcx, rdx
    rcx = v3890;

    // 0x1813b65f6: mov rsi, rdx
    rsi = v3890;

    // 0x1813b65fd: shr rsi, cl
    rsi = v3905;

    // 0x1813b661c: mov rdx, rcx
    rdx = v3954;

    // 0x1813b6623: mov r11, qword ptr [rbp - 0x18]
    r11 = v2818;

    // 0x1813b662a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2851;

    // 0x1813b6630: or rax, qword ptr [rbp - 0x80]
    rax = v3975;

    // 0x1813b6634: mov rcx, r15
    rcx = v3525;

    // 0x1813b6637: or rcx, rax
    rcx = v3982;

    // 0x1813b663a: or r10, r13
    r10 = v3403;

    // 0x1813b663d: or r10, rcx
    r10 = v3991;

    // 0x1813b6647: mov r13, rsi
    r13 = v3973;

    // 0x1813b664f: or rsi, r10
    rsi = v4005;

    // 0x1813b665c: imul r9, rsi
    r9 = v4046;

    // 0x1813b666a: mov rax, rsi
    rax = v4039;

    // 0x1813b666d: mul rcx
    rax = v4052;

    // 0x1813b6670: mov r8, rax
    r8 = v4056;

    // 0x1813b6673: mov rcx, rdx
    rcx = v4057;

    // 0x1813b6676: add rcx, r9
    rcx = v4048;

    // 0x1813b6683: mov rax, rsi
    rax = v4039;

    // 0x1813b6686: mul rdx
    rax = v4073;

    // 0x1813b6689: mov r10, rax
    r10 = v4077;

    // 0x1813b668c: mov r9, rdx
    r9 = v4078;

    // 0x1813b6699: imul rax, rsi
    rax = v4086;

    // 0x1813b669d: add r9, rax
    r9 = v4088;

    // 0x1813b66aa: imul rbx, rsi
    rbx = v4100;

    // 0x1813b66b8: mov rax, rsi
    rax = v4039;

    // 0x1813b66bb: mul rdx
    rax = v4106;

    // 0x1813b66be: add rdx, rbx
    rdx = v4102;

    // 0x1813b66ce: mov rdi, rax
    rdi = v4125;

    // 0x1813b66f9: mov rbx, rax
    rbx = v4169;

    // 0x1813b6724: mov r15, rax
    r15 = v4213;

    // 0x1813b675d: xor r12, r8
    r12 = v4272;

    // 0x1813b6764: mov rcx, r12
    rcx = v4281;

    // 0x1813b676b: mov r10, r12
    r10 = v4281;

    // 0x1813b6790: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x1813b67d1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3215;

    // 0x1813b67d9: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1813b67e5: imul rsi, r13
    rsi = v4312;

    // 0x1813b6809: mov rax, r11
    rax = v3969;

    // 0x1813b680f: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1813b6821: mov r10, r8
    r10 = v4468;

    // 0x1813b6824: xor r10, r9
    r10 = t1;

    // 0x1813b6827: imul r10, r9
    r10 = t2;

    // 0x1813b682b: mov rcx, r10
    rcx = v4481;

    // 0x1813b682e: shr rcx, 0x3c
    rcx = t3;

    // 0x1813b6832: mov r11, r10
    r11 = v4481;

    // 0x1813b6835: shr r11, 0x20
    r11 = t4;

    // 0x1813b6839: shr r11, cl
    r11 = t5;

    // 0x1813b683c: xor r11, r10
    r11 = t6;

    // 0x1813b683f: imul r11, r9
    r11 = t7;

    // 0x1813b684d: mov r14, r8
    r14 = v4468;

    // 0x1813b6850: xor r14, r10
    r14 = t8;

    // 0x1813b6853: imul r14, r10
    r14 = t9;

    // 0x1813b6857: mov rcx, r14
    rcx = v4532;

    // 0x1813b685a: shr rcx, 0x3c
    rcx = t10;

    // 0x1813b685e: mov r9, r14
    r9 = v4532;

    // 0x1813b6861: shr r9, 0x20
    r9 = t11;

    // 0x1813b6865: shr r9, cl
    r9 = t12;

    // 0x1813b6868: xor r9, r14
    r9 = t13;

    // 0x1813b686b: imul r9, r10
    r9 = t14;

    // 0x1813b686f: xor r11, r9
    r11 = t15;

    // 0x1813b687c: xor r10, r11
    r10 = t16;

    // 0x1813b6889: mov r14, r8
    r14 = v4468;

    // 0x1813b688c: xor r14, r11
    r14 = t17;

    // 0x1813b688f: imul r14, r11
    r14 = t18;

    // 0x1813b6893: mov rcx, r14
    rcx = v4599;

    // 0x1813b6896: shr rcx, 0x3c
    rcx = t19;

    // 0x1813b689a: mov r15, r14
    r15 = v4599;

    // 0x1813b689d: shr r15, 0x20
    r15 = t20;

    // 0x1813b68a1: shr r15, cl
    r15 = t21;

    // 0x1813b68a4: xor r15, r14
    r15 = t22;

    // 0x1813b68a7: imul r15, r11
    r15 = t23;

    // 0x1813b68ab: xor r15, r9
    r15 = t24;

    // 0x1813b68b8: xor rcx, r15
    rcx = t25;

    // 0x1813b68cb: sub r14, rdx
    r14 = v4673;

    // 0x1813b68ce: imul r14, rax
    r14 = v4675;

    // 0x1813b68d2: or rcx, r10
    rcx = t26;

    // 0x1813b68d5: sete r10b
    r10 = t27;

    // 0x1813b68e3: mov r15, r8
    r15 = v4468;

    // 0x1813b68e6: xor r15, r11
    r15 = t28;

    // 0x1813b68e9: imul r15, r11
    r15 = t29;

    // 0x1813b68ed: mov rcx, r15
    rcx = v4707;

    // 0x1813b68f0: shr rcx, 0x3c
    rcx = t30;

    // 0x1813b68f4: mov rax, r12
    rax = v4349;

    // 0x1813b68f7: mov r12, r15
    r12 = v4707;

    // 0x1813b68fa: shr r12, 0x20
    r12 = t31;

    // 0x1813b68fe: shr r12, cl
    r12 = t32;

    // 0x1813b6901: xor r12, r15
    r12 = t33;

    // 0x1813b6904: imul r12, r11
    r12 = t34;

    // 0x1813b6908: and bl, r10b
    rbx = t35;

    // 0x1813b690b: xor r12, r9
    r12 = t36;

    // 0x1813b691d: sete dil
    rdi = t37;

    // 0x1813b692b: xor r8, r10
    r8 = t38;

    // 0x1813b692e: imul r8, r10
    r8 = t39;

    // 0x1813b6932: mov rcx, r8
    rcx = v4791;

    // 0x1813b6935: shr rcx, 0x3c
    rcx = t40;

    // 0x1813b6939: mov r11, r8
    r11 = v4791;

    // 0x1813b693c: shr r11, 0x20
    r11 = t41;

    // 0x1813b6940: shr r11, cl
    r11 = t42;

    // 0x1813b6943: movzx ecx, bl
    rcx = t43;

    // 0x1813b6946: and edi, ecx
    rdi = t44;

    // 0x1813b694f: xor r11, r8
    r11 = t45;

    // 0x1813b6952: imul r11, r10
    r11 = t46;

    // 0x1813b6956: xor r11, r9
    r11 = t47;

    // 0x1813b6959: add r14, rdx
    r14 = v4683;

    // 0x1813b695c: sub r11, r14
    r11 = t48;

    // 0x1813b6969: add r9, r11
    r9 = t49;

    // 0x1813b696c: imul r9, rdi
    r9 = t50;

    // 0x1813b697d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2818;

    // 0x1813b6984: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1813b698e: mov r8, qword ptr [rax + 8]
    r8 = v2059;

    // 0x1813b69a8: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x1813b69b3: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x1813b69be: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x1813b69cc: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x1813b69da: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x1813b69e8: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x1813b69f3: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x1813b6a16: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3092;

    // 0x1813b6a2c: mov r15, r8
    r15 = v4923;

    // 0x1813b6a2f: xor r15, rbx
    r15 = t51;

    // 0x1813b6a32: imul r15, rbx
    r15 = t52;

    // 0x1813b6a36: mov rcx, r15
    rcx = v5074;

    // 0x1813b6a39: shr rcx, 0x3c
    rcx = t53;

    // 0x1813b6a3d: mov r10, r15
    r10 = v5074;

    // 0x1813b6a40: shr r10, 0x20
    r10 = t54;

    // 0x1813b6a44: shr r10, cl
    r10 = t55;

    // 0x1813b6a4b: xor r10, r15
    r10 = t56;

    // 0x1813b6a4e: imul r10, rbx
    r10 = t57;

    // 0x1813b6a5c: mov rbx, r8
    rbx = v4923;

    // 0x1813b6a5f: xor rbx, r11
    rbx = t58;

    // 0x1813b6a62: imul rbx, r11
    rbx = t59;

    // 0x1813b6a66: mov rcx, rbx
    rcx = v5136;

    // 0x1813b6a69: shr rcx, 0x3c
    rcx = t60;

    // 0x1813b6a6d: mov rsi, rbx
    rsi = v5136;

    // 0x1813b6a70: shr rsi, 0x20
    rsi = t61;

    // 0x1813b6a74: shr rsi, cl
    rsi = t62;

    // 0x1813b6a77: xor rsi, rbx
    rsi = t63;

    // 0x1813b6a7a: imul rsi, r11
    rsi = t64;

    // 0x1813b6a7e: xor r10, rsi
    r10 = t65;

    // 0x1813b6a8b: xor rax, r10
    rax = t66;

    // 0x1813b6a8e: mov rdi, rax
    rdi = v5185;

    // 0x1813b6aa2: mov r11, r8
    r11 = v4923;

    // 0x1813b6aa5: xor r11, r10
    r11 = t67;

    // 0x1813b6aa8: imul r11, r10
    r11 = t68;

    // 0x1813b6aac: mov rcx, r11
    rcx = v5216;

    // 0x1813b6aaf: shr rcx, 0x3c
    rcx = t69;

    // 0x1813b6ab3: mov rbx, r11
    rbx = v5216;

    // 0x1813b6ab6: shr rbx, 0x20
    rbx = t70;

    // 0x1813b6aba: shr rbx, cl
    rbx = t71;

    // 0x1813b6abd: xor rbx, r11
    rbx = t72;

    // 0x1813b6ac0: imul rbx, r10
    rbx = t73;

    // 0x1813b6ac4: xor rbx, rsi
    rbx = t74;

    // 0x1813b6ad3: xor r11, rbx
    r11 = t75;

    // 0x1813b6ad6: sete al
    rax = t76;

    // 0x1813b6ae7: mov rbx, r8
    rbx = v4923;

    // 0x1813b6aea: xor rbx, r10
    rbx = t77;

    // 0x1813b6aed: imul rbx, r10
    rbx = t78;

    // 0x1813b6af1: mov rcx, rbx
    rcx = v5303;

    // 0x1813b6af4: shr rcx, 0x3c
    rcx = t79;

    // 0x1813b6af8: mov r15, rbx
    r15 = v5303;

    // 0x1813b6afb: shr r15, 0x20
    r15 = t80;

    // 0x1813b6aff: shr r15, cl
    r15 = t81;

    // 0x1813b6b02: xor r15, rbx
    r15 = t82;

    // 0x1813b6b05: imul r15, r10
    r15 = t83;

    // 0x1813b6b09: xor r15, rsi
    r15 = t84;

    // 0x1813b6b16: xor r10, r15
    r10 = t85;

    // 0x1813b6b19: or r11, rdi
    r11 = t86;

    // 0x1813b6b1c: or r11, r10
    r11 = t87;

    // 0x1813b6b24: setne al
    rax = t88;

    // 0x1813b6b27: add r9, r14
    r9 = t89;

    // 0x1813b6b2a: and eax, r13d
    rax = t90;

    // 0x1813b6b3e: sub rsi, r9
    rsi = t91;

    // 0x1813b6b41: imul rsi, rax
    rsi = t92;

    // 0x1813b6b45: mov rax, qword ptr [rbp - 0x118]
    rax = v3505;

    // 0x1813b6b4c: or rax, qword ptr [rbp - 0x40]
    rax = v3385;

    // 0x1813b6b50: sete cl
    rcx = t93;

    // 0x1813b6b64: mov rax, qword ptr [rbp - 0x120]
    rax = v3269;

    // 0x1813b6b6b: xor rax, r11
    rax = v5438;

    // 0x1813b6b72: mov rcx, rax
    rcx = v5449;

    // 0x1813b6b79: mov r13, rax
    r13 = v5449;

    // 0x1813b6b83: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3620;

    // 0x1813b6b98: mov rcx, r13
    rcx = v5509;

    // 0x1813b6b9b: sub rcx, r9
    rcx = t94;

    // 0x1813b6b9e: sub rcx, rsi
    rcx = t95;

    // 0x1813b6bab: add r11, rcx
    r11 = t96;

    // 0x1813b6bb9: mov rax, qword ptr [rbp - 0x20]
    rax = v2851;

    // 0x1813b6bc4: mov r12, qword ptr [rbp - 0x70]
    r12 = v3954;

    // 0x1813b6bd5: mov rax, qword ptr [rbp - 0xa0]
    rax = v2816;

    // 0x1813b6bdc: xor rax, r14
    rax = v5582;

    // 0x1813b6be3: mov rcx, rax
    rcx = v5593;

    // 0x1813b6bea: mov r15, rax
    r15 = v5593;

    // 0x1813b6c02: imul r11, rdi
    r11 = v5536;

    // 0x1813b6c06: lea rax, [rsi + r11]
    rax = t97;

    // 0x1813b6c0a: add rax, r9
    rax = t98;

    // 0x1813b6c0d: sub r15, r9
    r15 = t99;

    // 0x1813b6c10: sub r15, rsi
    r15 = t100;

    // 0x1813b6c13: sub r15, r11
    r15 = t101;

    // 0x1813b6c20: sub rcx, rax
    rcx = t102;

    // 0x1813b6c2a: imul rcx, rsi
    rcx = v5680;

    // 0x1813b6c2e: sub r15, rcx
    r15 = t103;

    // 0x1813b6c3b: add rsi, r15
    rsi = t104;

    // 0x1813b6c3e: add rax, qword ptr [rbp - 0x90]
    rax = t105;

    // 0x1813b6c45: add rax, rcx
    rax = t106;

    // 0x1813b6c52: add rcx, rax
    rcx = t107;

    // 0x1813b6c5d: add rcx, rsi
    rcx = v5741;

    // 0x1813b6c60: mov r14, rcx
    r14 = v5764;

    // 0x1813b6c71: mov r11, rdx
    r11 = v4900;

    // 0x1813b6c77: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2803;

    // 0x1813b6c7b: sub r8, rdi
    r8 = t108;

    // 0x1813b6c7e: sub r8, rax
    r8 = t109;

    // 0x1813b6c8b: add rsi, r8
    rsi = t110;

    // 0x1813b6c9e: mov r15, rcx
    r15 = v5834;

    // 0x1813b6ca5: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4236;

    // 0x1813b6cac: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4925;

    // 0x1813b6cb7: mov rax, qword ptr [rbp - 0xd0]
    rax = v4213;

    // 0x1813b6cc1: mov rcx, rax
    rcx = v5865;

    // 0x1813b6cc4: mov r8, rdx
    r8 = v5866;

    // 0x1813b6cc7: add r8, r9
    r8 = v5859;

    // 0x1813b6cca: add r8, qword ptr [rbp - 0xd8]
    r8 = v4353;

    // 0x1813b6cd1: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4192;

    // 0x1813b6cd8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4938;

    // 0x1813b6ce3: mov rax, qword ptr [rbp - 0xe0]
    rax = v4169;

    // 0x1813b6ced: add rdx, r9
    rdx = v5894;

    // 0x1813b6cf0: add rdx, qword ptr [rbp - 0xe8]
    rdx = v4370;

    // 0x1813b6d01: mov r9, r11
    r9 = v5787;

    // 0x1813b6d0a: mov r11, rbx
    r11 = v5932;

    // 0x1813b6d1f: or rdi, r12
    rdi = v5575;

    // 0x1813b6d2a: add rsi, r15
    rsi = v5842;

    // 0x1813b6d2d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4951;

    // 0x1813b6d34: sub rbx, r11
    rbx = t111;

    // 0x1813b6d41: add rbx, r11
    rbx = t112;

    // 0x1813b6d46: or r10, qword ptr [rbp - 0xa8]
    r10 = t113;

    // 0x1813b6d4d: mov r10, qword ptr [rbp - 0x68]
    r10 = v2673;

    // 0x1813b6d68: sete dil
    rdi = t114;

    // 0x1813b6d6c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5279;

    // 0x1813b6d70: and edx, edi
    rdx = t115;

    // 0x1813b6d9a: mov rax, qword ptr [rbp - 0x30]
    rax = v3215;

    // 0x1813b6dac: sub rsi, r11
    rsi = v6152;

    // 0x1813b6daf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4655;

    // 0x1813b6db3: imul rsi, rcx
    rsi = v6154;

    // 0x1813b6dbb: sub r13, r11
    r13 = v5509;

    // 0x1813b6dce: mov rdi, rsi
    rdi = v6197;

    // 0x1813b6de9: add r13, r8
    r13 = v6213;

    // 0x1813b6dec: imul r13, rcx
    r13 = v6215;

    // 0x1813b6e00: imul rcx, qword ptr [rbp - 0x110]
    rcx = t116;

    // 0x1813b6e0c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5016;

    // 0x1813b6e10: mov r12, qword ptr [rbp - 0x108]
    r12 = v4964;

    // 0x1813b6e17: sub rsi, r12
    rsi = t117;

    // 0x1813b6e1a: mov rax, qword ptr [rbp - 0xc8]
    rax = v5386;

    // 0x1813b6e21: imul rsi, rax
    rsi = t118;

    // 0x1813b6e25: sub r8, rcx
    r8 = t119;

    // 0x1813b6e32: add rcx, r8
    rcx = t120;

    // 0x1813b6e35: imul rcx, rax
    rcx = t121;

    // 0x1813b6e39: mov r10, rcx
    r10 = v6296;

    // 0x1813b6e43: mov rax, rdx
    rax = v6110;

    // 0x1813b6e46: or rax, qword ptr [rbp - 0x80]
    rax = v6315;

    // 0x1813b6e58: imul rdx, r12
    rdx = t122;

    // 0x1813b6e5c: sub rdx, rsi
    rdx = t123;

    // 0x1813b6e5f: mov r9, qword ptr [rbp - 0x78]
    r9 = v5480;

    // 0x1813b6e63: imul rdx, r9
    rdx = v6341;

    // 0x1813b6e67: imul rdi, r9
    rdi = v6205;

    // 0x1813b6e6f: sub r8, r10
    r8 = t124;

    // 0x1813b6e7c: add r15, r8
    r15 = t125;

    // 0x1813b6e7f: imul r15, r9
    r15 = v6380;

    // 0x1813b6e83: or r9, rax
    r9 = t126;

    // 0x1813b6e86: mov rdi, r9
    rdi = v6392;

    // 0x1813b6e89: imul rdi, rbx
    rdi = t127;

    // 0x1813b6e93: mov rax, qword ptr [rbp - 0x38]
    rax = v5834;

    // 0x1813b6e9d: mov r10, qword ptr [rbp - 0x58]
    r10 = v5932;

    // 0x1813b6ea4: sub rax, rdi
    rax = t128;

    // 0x1813b6eb1: add rax, rcx
    rax = t129;

    // 0x1813b6eb4: mov rcx, rbx
    rcx = v6015;

    // 0x1813b6eb7: sub rcx, rdi
    rcx = t130;

    // 0x1813b6eba: add rdi, r10
    rdi = t131;

    // 0x1813b6ebd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5688;

    // 0x1813b6ec1: imul rax, rbx
    rax = v6456;

    // 0x1813b6ec5: sub rcx, rax
    rcx = t132;

    // 0x1813b6ec8: add rdi, rax
    rdi = t133;

    // 0x1813b6ed5: add rax, rdi
    rax = t134;

    // 0x1813b6ed8: mov r10, qword ptr [rbp - 0x70]
    r10 = v5575;

    // 0x1813b6ee0: add rax, rcx
    rax = v6506;

    // 0x1813b6ee3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2673;

    // 0x1813b6eeb: lea rax, [rsi + r12]
    rax = t135;

    // 0x1813b6eef: add rsi, rdx
    rsi = t136;

    // 0x1813b6ef2: neg rsi
    rsi = t137;

    // 0x1813b6ef5: mov rcx, rsi
    rcx = v6551;

    // 0x1813b6ef8: sub rcx, r12
    rcx = t138;

    // 0x1813b6efb: add rdx, rax
    rdx = t139;

    // 0x1813b6efe: add rcx, qword ptr [rbp - 0x98]
    rcx = t140;

    // 0x1813b6f05: imul rcx, rbx
    rcx = v6577;

    // 0x1813b6f09: sub rsi, rcx
    rsi = t141;

    // 0x1813b6f0c: add rdx, rcx
    rdx = t142;

    // 0x1813b6f13: add rdx, rsi
    rdx = v6597;

    // 0x1813b6f1a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4977;

    // 0x1813b6f21: mov rax, qword ptr [rbp - 0x128]
    rax = v5029;

    // 0x1813b6f28: sub rsi, rax
    rsi = t143;

    // 0x1813b6f2b: imul r9, rsi
    r9 = t144;

    // 0x1813b6f2f: sub r14, rax
    r14 = t145;

    // 0x1813b6f32: add rax, r9
    rax = t146;

    // 0x1813b6f35: sub r14, r9
    r14 = t147;

    // 0x1813b6f38: sub rsi, r9
    rsi = t148;

    // 0x1813b6f3b: imul r14, rbx
    r14 = v6660;

    // 0x1813b6f3f: add rax, r14
    rax = t149;

    // 0x1813b6f42: sub rsi, r14
    rsi = t150;

    // 0x1813b6f49: add rsi, rax
    rsi = v6680;

    // 0x1813b6f4c: mov r9, rdi
    r9 = v6528;

    // 0x1813b6f56: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3633;

    // 0x1813b6f63: mov rax, qword ptr [rbp - 0x178]
    rax = v3523;

    // 0x1813b6f6f: sub r8, r15
    r8 = t151;

    // 0x1813b6f7c: add rcx, r8
    rcx = t152;

    // 0x1813b6f7f: imul rcx, rbx
    rcx = v6756;

    // 0x1813b6f83: sub r8, rcx
    r8 = t153;

    // 0x1813b6f90: add rdi, r8
    rdi = t154;

    // 0x1813b6f96: mov r8, qword ptr [rbp - 0x10]
    r8 = v6317;

    // 0x1813b6fa2: or rax, r10
    rax = v6804;

    // 0x1813b6fa9: or r10, rbx
    r10 = v6482;

    // 0x1813b6fac: or r8, r10
    r8 = v6817;

    // 0x1813b6faf: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4990;

    // 0x1813b6fb6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5016;

    // 0x1813b6fba: sub rdx, rsi
    rdx = t155;

    // 0x1813b6fbd: imul r8, rdx
    r8 = v6835;

    // 0x1813b6fc1: add r8, rsi
    r8 = t156;

    // 0x1813b6fcb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2816;

    // 0x1813b6fd2: mov r8, qword ptr [rbp - 0x138]
    r8 = v5003;

    // 0x1813b6fd9: sub r8, rsi
    r8 = v6868;

    // 0x1813b6fe1: add r8, rsi
    r8 = v6866;

    // 0x1813b6ff5: imul rdx, rax
    rdx = v6901;

    // 0x1813b7011: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4148;

    // 0x1813b7018: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5042;

    // 0x1813b7023: mov rax, qword ptr [rbp - 0x148]
    rax = v4125;

    // 0x1813b702d: add rdx, rsi
    rdx = v6936;

    // 0x1813b7030: add rdx, qword ptr [rbp - 0x150]
    rdx = v4387;

    // 0x1813b7045: add r11, qword ptr [rbp - 0x90]
    r11 = v4910;

    // 0x1813b706f: add r13, qword ptr [rbp - 0x30]
    r13 = t157;

    // 0x1813b7073: add r13, qword ptr [rbp - 0x48]
    r13 = t158;

    // 0x1813b7077: add r13, r15
    r13 = t159;

    // 0x1813b707a: add r13, rcx
    r13 = t160;

    // 0x1813b707d: add r13, rdi
    r13 = v7062;

    // 0x1813b708a: add rax, r13
    rax = t161;

    // 0x1813b708d: add rax, qword ptr [rbp - 0x20]
    rax = t162;

    // 0x1813b7091: mov r12, r9
    r12 = v6708;

    // 0x1813b709b: pop rbp
    rbp = v2057;

    // 0x180407038: mov rsp, r12
    rsp = v7096;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5995;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6520;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6609;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6700;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6847;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6882;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6917;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v7152;

    // 0x1800117f0: mov rbx, r8
    rbx = v7130;

    // 0x1800117f3: mov rdi, rcx
    rdi = v7138;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v5059;

    // 0x18001181c: mov r15, rax
    r15 = v7288;

    // 0x180011823: mov r8, r15
    r8 = v7298;

    // 0x18001182a: mov rcx, r15
    rcx = v7298;

    // 0x180011848: xor r8, r15
    r8 = v7320;

    // 0x18001184f: xor r8, rax
    r8 = v7338;

    // 0x180011852: shl rbx, 0x34
    rbx = t163;

    // 0x180011856: or rbx, rdx
    rbx = t164;

    // 0x180011871: xor r11, rdx
    r11 = v7369;

    // 0x180011881: xor rcx, r10
    rcx = v7290;

    // 0x18001188f: mov r8, rsi
    r8 = v7282;

    // 0x180011898: mov rcx, rbx
    rcx = v7356;

    // 0x18001189b: mov rdx, rdi
    rdx = v7286;

    // 0x180291f30: mov rax, rcx
    rax = v7442;

    // 0x180011976: pop rbx
    rbx = v7158;

    // 0x180011977: pop rdi
    rdi = v7124;

    // 0x180011978: pop rsi
    rsi = v7166;

    // 0x180011979: pop r12
    r12 = v7160;

    // 0x18001197b: pop r14
    r14 = v7150;

    // 0x18001197d: pop r15
    r15 = v7146;

    // 0x180390143: pop rax
    rax = v7458;

    // 0x18039025e: pop rbx
    rbx = v7499;

    // 0x18039025f: pop rax
    rax = v7582;

    // 0x1803901b4: pop rax
    rax = v7709;

    // 0x180ee487a: mov rax, qword ptr [r12]
    rax = v8136;

    // 0x181661735: mov rbp, rsp
    rbp = v8229;

    // 0x18166173f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v7170;

    // 0x181661751: mov rax, rcx
    rax = v8251;

    // 0x181661754: and rax, rdx
    rax = t165;

    // 0x18166175b: lea rax, [rcx + 0x38]
    rax = t166;

    // 0x18166175f: mov r10, rcx
    r10 = v8251;

    // 0x181661762: mov rbx, rcx
    rbx = v8251;

    // 0x181661769: shr r10, 0x26
    r10 = t167;

    // 0x18166176d: and rax, rdx
    rax = t168;

    // 0x181661774: mov ecx, r10d
    rcx = t169;

    // 0x181661777: adc ecx, 0
    rcx = t170;

    // 0x18166177a: shl rcx, 0x26
    rcx = t171;

    // 0x18166177e: or rcx, rax
    rcx = t172;

    // 0x181661781: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8190;

    // 0x1816617bf: sub rsi, rcx
    rsi = t173;

    // 0x1816617c2: mov rdx, rsi
    rdx = v8404;

    // 0x1816617c5: imul rdx, r8
    rdx = v8412;

    // 0x1816617e8: mov r11, rdi
    r11 = v8340;

    // 0x1816617ef: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v7857;

    // 0x1816617fe: sub r8, rcx
    r8 = t174;

    // 0x181661801: sub r8, rdx
    r8 = t175;

    // 0x18166180e: add r9, r8
    r9 = t176;

    // 0x181661811: lea r13, [rdx + rcx]
    r13 = t177;

    // 0x181661815: imul r9, rax
    r9 = v8498;

    // 0x18166181d: add r13, r9
    r13 = t178;

    // 0x181661838: sub rsi, rdx
    rsi = t179;

    // 0x18166183b: sub rsi, r9
    rsi = t180;

    // 0x18166183e: mov r9, qword ptr [r12 + 0x190]
    r9 = v7460;

    // 0x181661846: mov r8, rbx
    r8 = v8279;

    // 0x181661849: sub r8, r9
    r8 = t181;

    // 0x18166184c: imul r8, rax
    r8 = v8581;

    // 0x181661850: mov rdx, qword ptr [r12 + 8]
    rdx = v7502;

    // 0x18166185f: mov r15, rdx
    r15 = v8593;

    // 0x181661869: mov rcx, r15
    rcx = v8606;

    // 0x181661870: mov rbx, r15
    rbx = v8606;

    // 0x18166187a: add r8, r9
    r8 = t182;

    // 0x18166188e: mov r15, rdx
    r15 = v8593;

    // 0x181661898: mov rcx, r15
    rcx = v8665;

    // 0x18166189f: mov r9, r15
    r9 = v8665;

    // 0x1816618b6: mov r15, rdx
    r15 = v8593;

    // 0x1816618c4: mov rcx, r15
    rcx = v8723;

    // 0x1816618cb: mov rax, r15
    rax = v8723;

    // 0x1816618f1: mov rcx, rdx
    rcx = v8776;

    // 0x1816618f8: mov r15, rdx
    r15 = v8776;

    // 0x181661909: imul rsi, r14
    rsi = v8569;

    // 0x1816619aa: add rax, qword ptr [r12 + 0x50]
    rax = v7693;

    // 0x1816619b6: mov rax, qword ptr [r12]
    rax = v8169;

    // 0x1816619c1: mov rax, qword ptr [r12 + 0x38]
    rax = v7435;

    // 0x1816619cd: mov rax, qword ptr [r12 + 0x78]
    rax = v7442;

    // 0x1816619d9: mov rax, qword ptr [r12 + 0x80]
    rax = v7444;

    // 0x1816619e5: mov rax, qword ptr [r12 + 0xb8]
    rax = v7511;

    // 0x1816619f1: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v7474;

    // 0x181661a00: mov rax, qword ptr [r12 + 0xf0]
    rax = v7706;

    // 0x181661a0f: mov rax, qword ptr [r12 + 0x120]
    rax = v7505;

    // 0x181661a3c: mov r9, qword ptr [r12 + 0x170]
    r9 = v7870;

    // 0x181661a44: mov eax, dword ptr [r12 + 0x178]
    rax = t183;

    // 0x181661a71: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8251;

    // 0x181661a75: lea rax, [rsi + 0x20]
    rax = t184;

    // 0x181661a83: and rax, r11
    rax = t185;

    // 0x181661a86: mov r8, qword ptr [rbp - 0x10]
    r8 = v8257;

    // 0x181661a8d: mov ecx, r10d
    rcx = t186;

    // 0x181661a90: adc ecx, 0
    rcx = t187;

    // 0x181661a93: shl rcx, 0x26
    rcx = t188;

    // 0x181661a97: or rcx, rax
    rcx = t189;

    // 0x181661aa1: mov rax, rdi
    rax = v9262;

    // 0x181661aa4: sub rax, rcx
    rax = t190;

    // 0x181661aa7: mov r13, qword ptr [rbp - 0x38]
    r13 = v8389;

    // 0x181661aab: imul rax, r13
    rax = v9266;

    // 0x181661ab2: lea rax, [rsi + 0x40]
    rax = t191;

    // 0x181661ab6: and rax, r11
    rax = t192;

    // 0x181661abd: mov ecx, r10d
    rcx = t193;

    // 0x181661ac0: adc ecx, 0
    rcx = t194;

    // 0x181661ac3: shl rcx, 0x26
    rcx = t195;

    // 0x181661ac7: or rcx, rax
    rcx = t196;

    // 0x181661aca: mov rax, rdi
    rax = v9262;

    // 0x181661acd: sub rax, rcx
    rax = t197;

    // 0x181661ad0: imul rax, r13
    rax = v9329;

    // 0x181661ad4: movdqu xmm0, xmmword ptr [rax + rcx]
    zmm0 = t198;

    // 0x181661ad9: lea rax, [rsi + 0x50]
    rax = t199;

    // 0x181661add: and rax, r11
    rax = t200;

    // 0x181661ae3: adc r10d, 0
    r10 = t201;

    // 0x181661ae7: shl r10, 0x26
    r10 = t202;

    // 0x181661aeb: or r10, rax
    r10 = t203;

    // 0x181661aee: mov rax, rdi
    rax = v9262;

    // 0x181661af1: sub rax, r10
    rax = t204;

    // 0x181661af4: imul rax, r13
    rax = v9386;

    // 0x181661af8: movdqu xmm1, xmmword ptr [rax + r10]
    zmm1 = t205;

    // 0x181661b08: mov r14, qword ptr [rbp - 0x18]
    r14 = v8340;

    // 0x181661b0f: mov rcx, rdi
    rcx = v9262;

    // 0x181661b12: mov r8, rdi
    r8 = v9262;

    // 0x181661b15: sub rcx, r9
    rcx = t206;

    // 0x181661b18: mov rdx, rcx
    rdx = v9416;

    // 0x181661b1b: sub rdx, rax
    rdx = t207;

    // 0x181661b28: add rsi, rdx
    rsi = t208;

    // 0x181661b2b: imul rsi, r13
    rsi = v9436;

    // 0x181661b2f: add rax, r9
    rax = t209;

    // 0x181661b36: add rax, rsi
    rax = t210;

    // 0x181661b55: sub rcx, rdi
    rcx = t211;

    // 0x181661b62: add rax, rcx
    rax = t212;

    // 0x181661b65: imul rax, r13
    rax = v9515;

    // 0x181661b69: add rdi, r9
    rdi = t213;

    // 0x181661b6c: add rdi, rax
    rdi = t214;

    // 0x181661b7c: mov rsi, r8
    rsi = v9414;

    // 0x181661b7f: mov r10, r8
    r10 = v9414;

    // 0x181661b82: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8459;

    // 0x181661b89: mov rax, r10
    rax = v9558;

    // 0x181661b9c: mov rax, qword ptr [rbp - 0x20]
    rax = v8359;

    // 0x181661ba0: mov r8, qword ptr [rbp - 0x70]
    r8 = v8435;

    // 0x181661ba4: or rax, r8
    rax = v9588;

    // 0x181661ba7: imul rcx, rax
    rcx = v9578;

    // 0x181661bce: imul r10, rax
    r10 = v9636;

    // 0x181661bdf: mov rcx, rdx
    rcx = v9556;

    // 0x181661c05: imul rdx, r8
    rdx = v9677;

    // 0x181661c2a: mov rax, qword ptr [rbp - 0x50]
    rax = v8593;

    // 0x181661c2e: mov rdx, rax
    rdx = v9745;

    // 0x181661c38: mov rcx, rdx
    rcx = v9756;

    // 0x181661c3f: mov r8, rdx
    r8 = v9756;

    // 0x181661c4c: mov r11, r8
    r11 = v9785;

    // 0x181661c59: mov r14, rax
    r14 = v9745;

    // 0x181661c5c: mov rdx, rax
    rdx = v9745;

    // 0x181661c66: mov rcx, r14
    rcx = v9807;

    // 0x181661c6d: mov r8, r14
    r8 = v9807;

    // 0x181661c96: mov rsi, rdx
    rsi = v9798;

    // 0x181661ca0: mov rcx, rdx
    rcx = v9880;

    // 0x181661ca7: mov rbx, rdx
    rbx = v9880;

    // 0x181661cd0: mov r9, rax
    r9 = v9941;

    // 0x181661cda: imul r12, qword ptr [rbp - 0x68]
    r12 = v9735;

    // 0x181661cf4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8389;

    // 0x181661d05: sub rdx, rax
    rdx = v9989;

    // 0x181661d12: imul rdx, rcx
    rdx = v9991;

    // 0x181661d34: mov r13, rsi
    r13 = v9871;

    // 0x181661d3e: mov rcx, r13
    rcx = v10048;

    // 0x181661d45: mov r14, r13
    r14 = v10048;

    // 0x181661d87: mov rbx, rsi
    rbx = v9871;

    // 0x181661d91: mov rcx, rbx
    rcx = v10143;

    // 0x181661d98: mov r14, rbx
    r14 = v10143;

    // 0x181661dac: mov r11, qword ptr [rbp - 0x30]
    r11 = v9164;

    // 0x181661db4: mov ecx, dword ptr [rbp - 0x28]
    rcx = t183;

    // 0x181661deb: mov rcx, rsi
    rcx = v10235;

    // 0x181661df2: mov rbx, rsi
    rbx = v10235;

    // 0x181661dfc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9706;

    // 0x181661e0e: add rdx, rax
    rdx = v10012;

    // 0x181661e38: add rsi, rdx
    rsi = v10286;

    // 0x181661e45: mov rdi, r11
    rdi = v10266;

    // 0x181661e48: mov r8, r11
    r8 = v10266;

    // 0x181661e4b: xor r8, rax
    r8 = v10360;

    // 0x181661e52: mov rcx, r8
    rcx = v10373;

    // 0x181661e59: mov rdx, r8
    rdx = v10373;

    // 0x181661e70: mov r9, r11
    r9 = v10266;

    // 0x181661e73: xor r9, r8
    r9 = v10409;

    // 0x181661e7a: mov rcx, r9
    rcx = v10420;

    // 0x181661e81: mov r10, r9
    r10 = v10420;

    // 0x181661e96: mov rax, qword ptr [rbp - 0x70]
    rax = v8435;

    // 0x181661e9c: mov r11, qword ptr [rbp - 0x18]
    r11 = v8340;

    // 0x181661ea3: mov r8, rsi
    r8 = v10352;

    // 0x181661ebd: imul r12, rcx
    r12 = v10489;

    // 0x181661ed8: mov r15, r9
    r15 = v10538;

    // 0x181661eec: mov r10, rdi
    r10 = v10362;

    // 0x181661eef: xor r10, r9
    r10 = v10553;

    // 0x181661ef6: mov rcx, r10
    rcx = v10564;

    // 0x181661efd: mov rbx, r10
    rbx = v10564;

    // 0x181661f30: mov r10, rdi
    r10 = v10362;

    // 0x181661f3a: xor r10, r9
    r10 = v10627;

    // 0x181661f41: mov rcx, r10
    rcx = v10649;

    // 0x181661f48: mov r14, r10
    r14 = v10649;

    // 0x181661f89: mov r10, rdi
    r10 = v10362;

    // 0x181661f8c: xor r10, r9
    r10 = v10740;

    // 0x181661f93: mov rcx, r10
    rcx = v10751;

    // 0x181661f9a: mov rax, r10
    rax = v10751;

    // 0x181661fb5: mov rcx, r8
    rcx = v10479;

    // 0x181661fdc: sub r8, r9
    r8 = v10861;

    // 0x181661ff6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9086;

    // 0x181661ffa: mov r14, rdi
    r14 = v10889;

    // 0x181661ffd: xor r14, r10
    r14 = t215;

    // 0x181662000: imul r14, r10
    r14 = t216;

    // 0x181662004: mov rcx, r14
    rcx = v10900;

    // 0x181662007: shr rcx, 0x3c
    rcx = t217;

    // 0x18166200b: mov r8, r14
    r8 = v10900;

    // 0x18166200e: shr r8, 0x20
    r8 = t218;

    // 0x181662012: shr r8, cl
    r8 = t219;

    // 0x18166201f: mov rbx, rdi
    rbx = v10889;

    // 0x181662022: xor rbx, r13
    rbx = t220;

    // 0x181662025: imul rbx, r13
    rbx = t221;

    // 0x181662029: mov rcx, rbx
    rcx = v10940;

    // 0x18166202c: shr rcx, 0x3c
    rcx = t222;

    // 0x181662030: mov rax, rbx
    rax = v10940;

    // 0x181662033: shr rax, 0x20
    rax = t223;

    // 0x181662037: shr rax, cl
    rax = t224;

    // 0x18166203a: xor r8, r14
    r8 = t225;

    // 0x18166203d: imul r8, r10
    r8 = t226;

    // 0x181662041: xor rax, rbx
    rax = t227;

    // 0x181662044: imul rax, r13
    rax = t228;

    // 0x181662048: mov r15, qword ptr [rbp - 0x68]
    r15 = v8548;

    // 0x181662059: imul rdx, rcx
    rdx = v10879;

    // 0x18166205d: xor r8, rax
    r8 = t229;

    // 0x18166206d: sete r13b
    r13 = t230;

    // 0x18166207f: mov r10, rdi
    r10 = v10889;

    // 0x181662082: xor r10, r8
    r10 = t231;

    // 0x181662085: imul r10, r8
    r10 = t232;

    // 0x181662089: mov rcx, r10
    rcx = v11053;

    // 0x18166208c: shr rcx, 0x3c
    rcx = t233;

    // 0x181662090: mov rbx, r10
    rbx = v11053;

    // 0x181662093: shr rbx, 0x20
    rbx = t234;

    // 0x181662097: shr rbx, cl
    rbx = t235;

    // 0x18166209a: xor rbx, r10
    rbx = t236;

    // 0x18166209d: imul rbx, r8
    rbx = t237;

    // 0x1816620a1: xor rbx, rax
    rbx = t238;

    // 0x1816620b1: sete r14b
    r14 = t239;

    // 0x1816620c3: mov r10, rdi
    r10 = v10889;

    // 0x1816620c6: xor r10, r8
    r10 = t240;

    // 0x1816620c9: imul r10, r8
    r10 = t241;

    // 0x1816620cd: mov rcx, r10
    rcx = v11127;

    // 0x1816620d0: shr rcx, 0x3c
    rcx = t242;

    // 0x1816620d4: mov rbx, r10
    rbx = v11127;

    // 0x1816620d7: shr rbx, 0x20
    rbx = t243;

    // 0x1816620db: shr rbx, cl
    rbx = t244;

    // 0x1816620de: xor rbx, r10
    rbx = t245;

    // 0x1816620e1: imul rbx, r8
    rbx = t246;

    // 0x1816620e5: xor rbx, rax
    rbx = t247;

    // 0x1816620f5: sete r11b
    r11 = t248;

    // 0x181662107: xor rdi, r8
    rdi = t249;

    // 0x18166210a: imul rdi, r8
    rdi = t250;

    // 0x18166210e: mov rcx, rdi
    rcx = v11199;

    // 0x181662111: shr rcx, 0x3c
    rcx = t251;

    // 0x181662115: mov rbx, rdi
    rbx = v11199;

    // 0x181662118: shr rbx, 0x20
    rbx = t252;

    // 0x18166211c: shr rbx, cl
    rbx = t253;

    // 0x18166211f: xor rbx, rdi
    rbx = t254;

    // 0x181662122: imul rbx, r8
    rbx = t255;

    // 0x181662126: xor rbx, rax
    rbx = t256;

    // 0x181662130: mov rax, rbx
    rax = v11239;

    // 0x181662133: sub rax, rsi
    rax = t257;

    // 0x181662136: sub rax, r12
    rax = t258;

    // 0x181662139: sub rax, rdx
    rax = t259;

    // 0x18166213c: sub rax, r9
    rax = v11275;

    // 0x181662149: add rcx, rax
    rcx = t260;

    // 0x181662156: add rsi, r9
    rsi = v11309;

    // 0x181662169: and r14b, r13b
    r14 = t261;

    // 0x18166216c: and r14b, r11b
    r14 = t262;

    // 0x18166216f: movzx eax, r14b
    rax = t263;

    // 0x181662173: and eax, r15d
    rax = t264;

    // 0x181662176: imul rcx, rax
    rcx = t265;

    // 0x18166217a: mov r10, rax
    r10 = v11362;

    // 0x181662184: add rdx, rcx
    rdx = t266;

    // 0x18166218e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8340;

    // 0x18166219c: or rax, qword ptr [rbp - 0x20]
    rax = v8359;

    // 0x1816621a0: mov rcx, rax
    rcx = v11420;

    // 0x1816621c4: mov r15, qword ptr [rbp - 0x50]
    r15 = v8593;

    // 0x1816621c8: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9047;

    // 0x1816621d2: or rcx, qword ptr [rbp - 0x28]
    rcx = v10330;

    // 0x1816621d6: mov rax, rcx
    rax = v11471;

    // 0x1816621dd: lea rdx, [r15 + rax]
    rdx = v11459;

    // 0x1816621e1: mov r14, qword ptr [rbp - 0x58]
    r14 = v8459;

    // 0x1816621e5: mov rdi, r14
    rdi = v11486;

    // 0x1816621ee: mov r11, qword ptr [rbp - 0x48]
    r11 = v10497;

    // 0x1816621f2: imul r8, r11
    r8 = v11498;

    // 0x1816621f6: add rax, r8
    rax = v11508;

    // 0x1816621ff: mov r9, qword ptr [rbp - 0x40]
    r9 = v10839;

    // 0x181662207: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v10362;

    // 0x18166220e: mov rax, rbx
    rax = v11542;

    // 0x181662214: sub rax, rsi
    rax = v11546;

    // 0x181662217: add r8, rsi
    r8 = v11528;

    // 0x18166221a: mov rdx, r10
    rdx = v11373;

    // 0x18166221d: or rdx, qword ptr [rbp - 0x10]
    rdx = t267;

    // 0x181662221: imul rax, rdx
    rax = t268;

    // 0x181662225: mov r12, rdx
    r12 = v11572;

    // 0x181662228: add r8, rax
    r8 = t269;

    // 0x18166222b: mov rax, qword ptr [rbp - 0x80]
    rax = v9073;

    // 0x18166222f: sub rax, qword ptr [rbp - 0xa0]
    rax = t270;

    // 0x181662244: lea r10, [rax + rdx]
    r10 = t271;

    // 0x18166224c: mov r13, qword ptr [rbp - 0x78]
    r13 = v8251;

    // 0x181662250: mov rax, r13
    rax = v11622;

    // 0x181662253: and rax, qword ptr [rbp - 0x60]
    rax = t272;

    // 0x181662257: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9060;

    // 0x18166225e: sub rdi, rax
    rdi = t273;

    // 0x181662265: add rax, rcx
    rax = v11626;

    // 0x181662268: sub rbx, rax
    rbx = t274;

    // 0x18166226b: imul rbx, r11
    rbx = v11655;

    // 0x18166226f: add rcx, rbx
    rcx = v11663;

    // 0x181662272: sub rdi, rcx
    rdi = t275;

    // 0x18166227f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8340;

    // 0x181662286: sub r14, rax
    r14 = t276;

    // 0x181662289: add r14, rcx
    r14 = t277;

    // 0x18166228c: add rax, rbx
    rax = t278;

    // 0x18166228f: sub r14, rbx
    r14 = t279;

    // 0x181662296: add rax, rdi
    rax = v11710;

    // 0x181662299: sub r14, rdi
    r14 = v11718;

    // 0x1816622a6: add rdi, r14
    rdi = t280;

    // 0x1816622ad: imul rdi, r12
    rdi = t281;

    // 0x1816622b1: add rdi, rax
    rdi = t282;

    // 0x1816622bc: mov rax, r15
    rax = v11459;

    // 0x1816622c2: mov rbx, r15
    rbx = v11798;

    // 0x1816622c8: imul rbx, r12
    rbx = t283;

    // 0x1816622cc: add rbx, rax
    rbx = t284;

    // 0x1816622d4: mov r14, r13
    r14 = v11622;

    // 0x1816622d7: and r13d, esi
    r13 = t285;

    // 0x1816622da: mov rax, qword ptr [rbp - 0x30]
    rax = v9164;

    // 0x1816622de: lea r9d, [rax + r14]
    r9 = t286;

    // 0x1816622e2: and r9d, esi
    r9 = t287;

    // 0x1816622e5: mov rcx, rax
    rcx = v11839;

    // 0x1816622e8: mov r12, rax
    r12 = v11839;

    // 0x1816622eb: shr rcx, 0x1f
    rcx = t288;

    // 0x1816622ef: mov rax, r14
    rax = v11829;

    // 0x1816622f2: shr rax, 0x1f
    rax = t289;

    // 0x1816622f6: mov r11d, eax
    r11 = t290;

    // 0x1816622f9: and r11d, esi
    r11 = t291;

    // 0x181662301: seta dl
    rdx = t292;

    // 0x181662304: add ecx, edx
    rcx = t293;

    // 0x181662306: add eax, ecx
    rax = t294;

    // 0x181662308: and esi, eax
    rsi = t295;

    // 0x18166230a: shl rax, 0x1f
    rax = t296;

    // 0x18166230e: or r9, rax
    r9 = t297;

    // 0x181662311: mov rax, r12
    rax = v11854;

    // 0x181662314: shr rax, 0x3e
    rax = t298;

    // 0x181662318: shr r14, 0x3e
    r14 = t299;

    // 0x18166231c: add r14b, al
    r14 = t300;

    // 0x181662322: mov r12, qword ptr [rbp - 0xe0]
    r12 = v8132;

    // 0x181662329: mov rax, qword ptr [rbp - 0xb0]
    rax = v11386;

    // 0x181662343: seta al
    rax = t301;

    // 0x18166234c: sete cl
    rcx = t302;

    // 0x18166234f: and dl, cl
    rdx = t303;

    // 0x181662351: or dl, al
    rdx = t304;

    // 0x181662353: add dl, r14b
    rdx = t305;

    // 0x181662360: and rcx, r9
    rcx = t306;

    // 0x181662363: movzx eax, dl
    rax = t307;

    // 0x181662366: shl rax, 0x3e
    rax = t308;

    // 0x18166236a: add rcx, rax
    rcx = t309;

    // 0x181662377: sub rdx, r10
    rdx = v12081;

    // 0x18166237a: mov rax, rdx
    rax = v12083;

    // 0x181662384: add rdx, qword ptr [rbp - 0x80]
    rdx = t310;

    // 0x181662388: add rcx, rax
    rcx = t311;

    // 0x18166238e: add r10, qword ptr [rbp - 0xe8]
    r10 = v9941;

    // 0x181662395: mov r13, qword ptr [rbp - 0x48]
    r13 = v10497;

    // 0x181662399: imul rcx, r13
    rcx = v12109;

    // 0x18166239d: sub rdx, rcx
    rdx = t312;

    // 0x1816623a0: sub rax, rcx
    rax = t313;

    // 0x1816623a3: add r10, rcx
    r10 = t314;

    // 0x1816623a6: mov r9, qword ptr [rbp - 0x40]
    r9 = v10839;

    // 0x1816623ae: sub rax, rdx
    rax = v12147;

    // 0x1816623b1: add r10, rdx
    r10 = v12155;

    // 0x1816623b4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11583;

    // 0x1816623b8: imul rax, rbx
    rax = t315;

    // 0x1816623bc: add r10, rax
    r10 = t316;

    // 0x1816623c7: mov r10, qword ptr [rbp - 0x120]
    r10 = v8911;

    // 0x1816623e3: mov r8, qword ptr [rbp - 0x60]
    r8 = v9086;

    // 0x1816623e7: imul rsi, r8
    rsi = t317;

    // 0x1816623eb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8865;

    // 0x1816623f2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9999;

    // 0x1816623f9: or rcx, r11
    rcx = v12229;

    // 0x1816623ff: mov r15, r10
    r15 = v12212;

    // 0x181662402: mov r14, qword ptr [rbp - 0x28]
    r14 = v10330;

    // 0x181662406: or rcx, r14
    rcx = v12240;

    // 0x181662409: imul rcx, r8
    rcx = v12223;

    // 0x181662417: mov rax, rcx
    rax = v12258;

    // 0x18166241a: imul rax, rdi
    rax = t318;

    // 0x18166241e: add rax, rsi
    rax = t319;

    // 0x181662421: imul rcx, rdx
    rcx = t320;

    // 0x181662429: imul rdx, r8
    rdx = t321;

    // 0x18166242d: imul r8, rdi
    r8 = t322;

    // 0x181662431: add rdx, qword ptr [rbp - 0x30]
    rdx = t323;

    // 0x181662435: add rdx, rcx
    rdx = t324;

    // 0x181662438: add r8, rcx
    r8 = t325;

    // 0x18166243b: imul rdx, r13
    rdx = v12300;

    // 0x18166243f: add rax, rdx
    rax = t326;

    // 0x181662442: sub r8, rdx
    r8 = t327;

    // 0x181662445: mov rdx, r8
    rdx = v12328;

    // 0x181662448: mov rcx, r9
    rcx = v12163;

    // 0x18166244b: mov r8, r9
    r8 = v12163;

    // 0x18166244e: or rcx, rbx
    rcx = v12185;

    // 0x181662451: mov r10, rbx
    r10 = v12185;

    // 0x181662454: imul rdx, rcx
    rdx = t328;

    // 0x181662458: add rdx, rax
    rdx = t329;

    // 0x181662463: mov rax, qword ptr [rbp - 0x88]
    rax = v8980;

    // 0x18166246a: mov r9, qword ptr [rbp - 0x78]
    r9 = v8251;

    // 0x18166248e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8340;

    // 0x18166249a: add rsi, r9
    rsi = v12376;

    // 0x18166249d: mov rdi, rdx
    rdi = v12390;

    // 0x1816624a0: sub rdi, r9
    rdi = t330;

    // 0x1816624a3: shr r9, cl
    r9 = t331;

    // 0x1816624a6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9099;

    // 0x1816624ad: sub rcx, r9
    rcx = t332;

    // 0x1816624b0: mov rax, r8
    rax = v12340;

    // 0x1816624b3: or rax, r14
    rax = v12249;

    // 0x1816624b6: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11420;

    // 0x1816624bd: or r14, r13
    r14 = v12133;

    // 0x1816624c0: or r14, rax
    r14 = v12459;

    // 0x1816624c3: imul r14, rcx
    r14 = v12440;

    // 0x1816624e1: mov r8, qword ptr [rbp - 0x50]
    r8 = v8593;

    // 0x1816624e8: sub r8, r9
    r8 = t333;

    // 0x1816624eb: sub r8, r14
    r8 = t334;

    // 0x1816624ee: add r14, r9
    r14 = t335;

    // 0x1816624f1: mov rcx, r10
    rcx = v12349;

    // 0x1816624f4: imul r8, r10
    r8 = t336;

    // 0x1816624f8: add r8, r14
    r8 = t337;

    // 0x181662503: mov r10, r15
    r10 = v12247;

    // 0x18166250d: mov r15, r11
    r15 = v12231;

    // 0x181662510: mov r8, r11
    r8 = v12231;

    // 0x181662516: or r10, r8
    r10 = v12556;

    // 0x181662519: or r10, rax
    r10 = v12574;

    // 0x18166251c: mov r8, r10
    r8 = v12581;

    // 0x18166251f: mov r14, r10
    r14 = v12581;

    // 0x181662522: or r8, rcx
    r8 = t338;

    // 0x18166252f: imul r10, r8
    r10 = t339;

    // 0x18166253d: add r11, r10
    r11 = t340;

    // 0x181662540: imul r11, qword ptr [rbp - 0x138]
    r11 = t341;

    // 0x18166255a: imul r10, r8
    r10 = t342;

    // 0x181662568: add r8, r10
    r8 = t343;

    // 0x18166256b: imul r8, qword ptr [rbp - 0x140]
    r8 = t344;

    // 0x18166257b: add rdi, r9
    rdi = t345;

    // 0x18166257e: mov r8, r13
    r8 = v12133;

    // 0x181662585: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11362;

    // 0x18166258c: or r8, r13
    r8 = t346;

    // 0x18166258f: or r8, rax
    r8 = v12680;

    // 0x181662592: imul rdi, r15
    rdi = v12661;

    // 0x181662596: add rsi, rdi
    rsi = t347;

    // 0x181662599: sub rdx, rdi
    rdx = t348;

    // 0x18166259c: imul rdx, r8
    rdx = t349;

    // 0x1816625a0: add rdx, rsi
    rdx = t350;

    // 0x1816625a3: pshufd xmm2, xmm1, 0xee
    zmm2 = t351;

    // 0x1816625a8: movq rsi, xmm1
    rsi = t352;

    // 0x1816625ad: mov r10, qword ptr [rbp - 0x148]
    r10 = v9151;

    // 0x1816625b4: sub r10, rsi
    r10 = t353;

    // 0x1816625b7: movq rdi, xmm2
    rdi = t354;

    // 0x1816625bc: mov r11, qword ptr [rbp - 0x150]
    r11 = v9138;

    // 0x1816625c3: sbb r11, rdi
    r11 = t355;

    // 0x1816625d7: mov r9, qword ptr [rbp - 0x18]
    r9 = v8340;

    // 0x1816625e1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8435;

    // 0x1816625e9: mov r15, qword ptr [rbp - 0x38]
    r15 = v8389;

    // 0x1816625f2: mov rdx, r9
    rdx = v12773;

    // 0x1816625f5: mov r8, qword ptr [rbp - 0x68]
    r8 = v8548;

    // 0x181662629: mov dl, byte ptr [rbp - 3]
    rdx = t356;

    // 0x18166262c: and dl, byte ptr [rbp - 2]
    rdx = t357;

    // 0x18166262f: and dl, byte ptr [rbp - 4]
    rdx = t358;

    // 0x181662632: movzx edx, dl
    rdx = t359;

    // 0x181662635: and edx, r8d
    rdx = t360;

    // 0x181662638: or edx, eax
    rdx = t361;

    // 0x18166263d: mov r9, qword ptr [rbp - 0x100]
    r9 = v10538;

    // 0x181662647: or r9d, edx
    r9 = t361;

    // 0x18166264a: mov r8, r11
    r8 = v12745;

    // 0x18166264d: imul r8, r9
    r8 = t362;

    // 0x181662651: mov rax, r9
    rax = v12940;

    // 0x181662654: mul r10
    rax = t363;
    rdx = t364;

    // 0x181662657: add rdx, r8
    rdx = t365;

    // 0x18166265a: add rax, rsi
    rax = t366;

    // 0x18166265d: adc rdx, rdi
    rdx = t367;

    // 0x18166267e: mov r8, qword ptr [rbp - 0x30]
    r8 = v9164;

    // 0x181662682: imul rdx, r8
    rdx = t368;

    // 0x181662686: imul r14, r8
    r14 = v13010;

    // 0x181662698: imul rdi, r14
    rdi = t369;

    // 0x18166269c: add rdi, rdx
    rdi = t370;

    // 0x18166269f: imul r8, rsi
    r8 = t371;

    // 0x1816626a3: imul r14, rax
    r14 = t372;

    // 0x1816626a7: add r8, rbx
    r8 = t373;

    // 0x1816626aa: add r8, r14
    r8 = t374;

    // 0x1816626ad: imul r8, qword ptr [rbp - 0x20]
    r8 = t375;

    // 0x1816626b2: add r8, rdi
    r8 = t376;

    // 0x1816626b5: pshufd xmm1, xmm0, 0xee
    zmm1 = t377;

    // 0x1816626ba: movq rcx, xmm0
    rcx = t378;

    // 0x1816626bf: mov rdx, qword ptr [rbp - 0x158]
    rdx = v9189;

    // 0x1816626c6: sub rdx, rcx
    rdx = t379;

    // 0x1816626c9: movq rsi, xmm1
    rsi = t380;

    // 0x1816626ce: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9176;

    // 0x1816626d5: sbb rdi, rsi
    rdi = t381;

    // 0x1816626e0: mov rax, r9
    rax = v12940;

    // 0x1816626e3: mul rdx
    rax = t382;
    rdx = t383;

    // 0x1816626e6: imul rdi, r9
    rdi = t384;

    // 0x1816626ea: add rdx, rdi
    rdx = t385;

    // 0x1816626ed: add rax, rcx
    rax = t386;

    // 0x1816626f0: adc rdx, rsi
    rdx = t387;

    // 0x181662714: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8980;

    // 0x18166271f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10791;

    // 0x181662726: sub rdx, rax
    rdx = v13183;

    // 0x181662736: mov r8, qword ptr [rbp - 0x40]
    r8 = v10839;

    // 0x18166273e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11239;

    // 0x181662745: sub rdx, rax
    rdx = v13209;

    // 0x181662748: sub rdx, rcx
    rdx = v13211;

    // 0x18166274b: mov rdi, rdx
    rdi = v13219;

    // 0x181662758: add rdx, rdi
    rdx = t388;

    // 0x18166275b: add rax, qword ptr [rbp - 0xc0]
    rax = v9034;

    // 0x181662762: add rax, rcx
    rax = v13239;

    // 0x181662772: imul rdx, r13
    rdx = t389;

    // 0x181662776: add rcx, rdx
    rcx = t390;

    // 0x181662799: add rax, rcx
    rax = v13294;

    // 0x18166279c: imul rax, qword ptr [rbp - 0xa8]
    rax = v13296;

    // 0x1816627b9: sub rcx, rdx
    rcx = v13308;

    // 0x1816627c9: imul rsi, qword ptr [rbp - 0x48]
    rsi = v13340;

    // 0x1816627e2: sub rcx, rdi
    rcx = v13352;

    // 0x1816627f2: imul r8, qword ptr [rbp - 0x10]
    r8 = v13384;

    // 0x1816627fa: imul rcx, r13
    rcx = t391;

    // 0x181662805: add rax, rdx
    rax = v13408;

    // 0x18166280b: add rax, rdi
    rax = v13424;

    // 0x181662811: add rax, rcx
    rax = t392;

    // 0x18166281e: add rcx, rax
    rcx = t393;

    // 0x181662821: add rcx, qword ptr [rbp - 0xb0]
    rcx = t394;

    // 0x18166282f: pop rbp
    rbp = v7180;

    // 0x1803d5bc8: mov rsp, r12
    rsp = v11972;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11819;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11585;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11771;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12191;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7371;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7514;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12355;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12535;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12615;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7508;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12646;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12718;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t395;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13064;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7180;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t396;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7460;

    // 0x18012540a: mov rdi, r8
    rdi = v13506;

    // 0x18012540d: mov rsi, rcx
    rsi = v13514;

    // 0x18012541a: mov r10, r8
    r10 = v13506;

    // 0x18012541d: imul r10, rax
    r10 = t397;

    // 0x180125421: mov rbx, r10
    rbx = v13668;

    // 0x180125424: shr rbx, 0x20
    rbx = t398;

    // 0x180125428: mov rcx, r10
    rcx = v13668;

    // 0x18012542b: shr rcx, 0x3c
    rcx = t399;

    // 0x18012542f: shr rbx, cl
    rbx = t400;

    // 0x180125432: mov r8, rdx
    r8 = v13516;

    // 0x180125435: xor rbx, r10
    rbx = t401;

    // 0x180125438: imul rbx, rax
    rbx = t402;

    // 0x18012543c: xor rbx, rdi
    rbx = t403;

    // 0x18012543f: shl r8, 0x27
    r8 = t404;

    // 0x180125443: or r8, r9
    r8 = t405;

    // 0x180125450: imul rax, rbx
    rax = t406;

    // 0x18012545e: xor rcx, rdi
    rcx = t407;

    // 0x180125461: xor rcx, rax
    rcx = t408;

    // 0x18012546e: imul rax, rbx
    rax = t409;

    // 0x180125479: sub r9, rax
    r9 = t410;

    // 0x18012547c: mov rdx, rsi
    rdx = v13662;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t418;
    *(uint8_t*)0x7fff001fee7e = t419;
    *(uint8_t*)0x7fff001fee7d = t420;
    *(uint8_t*)0x7fff001fee7c = t421;
    *(uint8_t*)0x7fff001fee7b = t422;
    *(uint8_t*)0x7fff001fee7a = t423;
    *(uint8_t*)0x7fff001fee79 = t424;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t432;
    *(uint8_t*)0x7fff001feebe = t433;
    *(uint8_t*)0x7fff001feebd = t434;
    *(uint8_t*)0x7fff001feebc = t435;
    *(uint8_t*)0x7fff001feebb = t436;
    *(uint8_t*)0x7fff001feeba = t437;
    *(uint8_t*)0x7fff001feeb9 = t438;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t439;
    *(uint8_t*)0x7fff001feec6 = t440;
    *(uint8_t*)0x7fff001feec5 = t441;
    *(uint8_t*)0x7fff001feec4 = t442;
    *(uint8_t*)0x7fff001feec3 = t443;
    *(uint8_t*)0x7fff001feec2 = t444;
    *(uint8_t*)0x7fff001feec1 = t445;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t446;
    *(uint8_t*)0x7fff001feee6 = t447;
    *(uint8_t*)0x7fff001feee5 = t448;
    *(uint8_t*)0x7fff001feee4 = t449;
    *(uint8_t*)0x7fff001feee3 = t450;
    *(uint8_t*)0x7fff001feee2 = t451;
    *(uint8_t*)0x7fff001feee1 = t452;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t453;
    *(uint8_t*)0x7fff001feefe = t454;
    *(uint8_t*)0x7fff001feefd = t455;
    *(uint8_t*)0x7fff001feefc = t456;
    *(uint8_t*)0x7fff001feefb = t457;
    *(uint8_t*)0x7fff001feefa = t458;
    *(uint8_t*)0x7fff001feef9 = t459;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t460;
    *(uint8_t*)0x7fff001fef0e = t461;
    *(uint8_t*)0x7fff001fef0d = t462;
    *(uint8_t*)0x7fff001fef0c = t463;
    *(uint8_t*)0x7fff001fef0b = t464;
    *(uint8_t*)0x7fff001fef0a = t465;
    *(uint8_t*)0x7fff001fef09 = t466;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t481;
    *(uint8_t*)0x7fff001fef7e = t482;
    *(uint8_t*)0x7fff001fef7d = t483;
    *(uint8_t*)0x7fff001fef7c = t484;
    *(uint8_t*)0x7fff001fef7b = t485;
    *(uint8_t*)0x7fff001fef7a = t486;
    *(uint8_t*)0x7fff001fef79 = t487;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t488;
    *(uint8_t*)0x7fff001fefbe = t489;
    *(uint8_t*)0x7fff001fefbd = t490;
    *(uint8_t*)0x7fff001fefbc = t491;
    *(uint8_t*)0x7fff001fefbb = t492;
    *(uint8_t*)0x7fff001fefba = t493;
    *(uint8_t*)0x7fff001fefb9 = t494;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18040b253: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181503848: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181503859: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813b6249: push rbp
    *(uint8_t*)0x7fff001fee37 = t488;
    *(uint8_t*)0x7fff001fee36 = t489;
    *(uint8_t*)0x7fff001fee35 = t490;
    *(uint8_t*)0x7fff001fee34 = t491;
    *(uint8_t*)0x7fff001fee33 = t492;
    *(uint8_t*)0x7fff001fee32 = t493;
    *(uint8_t*)0x7fff001fee31 = t494;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813b6254: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1813b6260: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2803;

    // 0x1813b627e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26b9b6795725143d;

    // 0x1813b6291: cmp r11, rax
    *(bytes<0>*)<sym> = 0x26b9b6795725143e;

    // 0x1813b629a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x1813b62ab: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1813b62b9: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2888;

    // 0x1813b6364: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3092;

    // 0x1813b63bd: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb9bb1807af32890f;

    // 0x1813b63ca: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x1813b63da: cmp r11, rax
    *(bytes<0>*)<sym> = 0x546175bc28294c29;

    // 0x1813b63e0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3250;

    // 0x1813b6455: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3385;

    // 0x1813b645d: mov qword ptr [rbp - 0x168], r13
    *(uint64_t*)0x7fff001fecc8 = v3403;

    // 0x1813b646e: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v3269;

    // 0x1813b649a: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3365;

    // 0x1813b64ad: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3505;

    // 0x1813b64ba: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v3523;

    // 0x1813b64ff: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b6505: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3620;

    // 0x1813b650d: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3633;

    // 0x1813b657e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x116dda649b54d44f;

    // 0x1813b6585: mov dword ptr [rbp - 0x84], edi
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1813b65ba: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v3746;

    // 0x1813b65cb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd81ee1504c5cf897;

    // 0x1813b65e1: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2816;

    // 0x1813b6616: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x583212ecad235969;

    // 0x1813b661f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3954;

    // 0x1813b66d1: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v4125;

    // 0x1813b66e5: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4148;

    // 0x1813b66fc: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4169;

    // 0x1813b6710: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4192;

    // 0x1813b6727: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4213;

    // 0x1813b673b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4236;

    // 0x1813b678c: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4331;

    // 0x1813b679d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4353;

    // 0x1813b67ad: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4370;

    // 0x1813b67c0: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4387;

    // 0x1813b67de: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4410;

    // 0x1813b6806: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x86a12fd8721ccf0a;

    // 0x1813b68bd: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4655;

    // 0x1813b691a: cmp r12, rcx
    *(bytes<0>*)<sym> = t495;

    // 0x1813b6943: movzx ecx, bl
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x1813b6946: and edi, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1813b6948: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t499;
    *(uint8_t*)0x7fff001fed26 = t500;
    *(uint8_t*)0x7fff001fed25 = t501;
    *(uint8_t*)0x7fff001fed24 = t502;
    *(uint8_t*)0x7fff001fed23 = t503;
    *(uint8_t*)0x7fff001fed22 = t504;
    *(uint8_t*)0x7fff001fed21 = t505;
    *(uint64_t*)0x7fff001fed20 = v4825;

    // 0x1813b6981: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x546175bc28294c2a;

    // 0x1813b6987: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4910;

    // 0x1813b6996: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4925;

    // 0x1813b69a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4938;

    // 0x1813b69ac: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v4951;

    // 0x1813b69b7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t513;
    *(uint8_t*)0x7fff001fed2e = t514;
    *(uint8_t*)0x7fff001fed2d = t515;
    *(uint8_t*)0x7fff001fed2c = t516;
    *(uint8_t*)0x7fff001fed2b = t517;
    *(uint8_t*)0x7fff001fed2a = t518;
    *(uint8_t*)0x7fff001fed29 = t519;
    *(uint64_t*)0x7fff001fed28 = v4964;

    // 0x1813b69c5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t520;
    *(uint8_t*)0x7fff001fed06 = t521;
    *(uint8_t*)0x7fff001fed05 = t522;
    *(uint8_t*)0x7fff001fed04 = t523;
    *(uint8_t*)0x7fff001fed03 = t524;
    *(uint8_t*)0x7fff001fed02 = t525;
    *(uint8_t*)0x7fff001fed01 = t526;
    *(uint64_t*)0x7fff001fed00 = v4977;

    // 0x1813b69d3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t527;
    *(uint8_t*)0x7fff001fed9e = t528;
    *(uint8_t*)0x7fff001fed9d = t529;
    *(uint8_t*)0x7fff001fed9c = t530;
    *(uint8_t*)0x7fff001fed9b = t531;
    *(uint8_t*)0x7fff001fed9a = t532;
    *(uint8_t*)0x7fff001fed99 = t533;
    *(uint64_t*)0x7fff001fed98 = v4990;

    // 0x1813b69e1: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t534;
    *(uint8_t*)0x7fff001fecfe = t535;
    *(uint8_t*)0x7fff001fecfd = t536;
    *(uint8_t*)0x7fff001fecfc = t537;
    *(uint8_t*)0x7fff001fecfb = t538;
    *(uint8_t*)0x7fff001fecfa = t539;
    *(uint8_t*)0x7fff001fecf9 = t540;
    *(uint64_t*)0x7fff001fecf8 = v5003;

    // 0x1813b69ef: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t541;
    *(uint8_t*)0x7fff001fee0e = t542;
    *(uint8_t*)0x7fff001fee0d = t543;
    *(uint8_t*)0x7fff001fee0c = t544;
    *(uint8_t*)0x7fff001fee0b = t545;
    *(uint8_t*)0x7fff001fee0a = t546;
    *(uint8_t*)0x7fff001fee09 = t547;
    *(uint64_t*)0x7fff001fee08 = v5016;

    // 0x1813b69fa: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t548;
    *(uint8_t*)0x7fff001fed0e = t549;
    *(uint8_t*)0x7fff001fed0d = t550;
    *(uint8_t*)0x7fff001fed0c = t551;
    *(uint8_t*)0x7fff001fed0b = t552;
    *(uint8_t*)0x7fff001fed0a = t553;
    *(uint8_t*)0x7fff001fed09 = t554;
    *(uint64_t*)0x7fff001fed08 = v5029;

    // 0x1813b6a08: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5042;

    // 0x1813b6a47: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5059;

    // 0x1813b6a91: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t555;
    *(uint8_t*)0x7fff001fed8e = t556;
    *(uint8_t*)0x7fff001fed8d = t557;
    *(uint8_t*)0x7fff001fed8c = t558;
    *(uint8_t*)0x7fff001fed8b = t559;
    *(uint8_t*)0x7fff001fed8a = t560;
    *(uint8_t*)0x7fff001fed89 = t561;
    *(uint64_t*)0x7fff001fed88 = v5185;

    // 0x1813b6ad9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5279;

    // 0x1813b6b2a: and eax, r13d
    *(bytes<0>*)<sym> = t562;

    // 0x1813b6b2d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v5386;

    // 0x1813b6b89: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5480;

    // 0x1813b6c26: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5688;

    // 0x1813b6c59: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v5575;

    // 0x1813b6c63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t570;
    *(uint8_t*)0x7fff001fee16 = t571;
    *(uint8_t*)0x7fff001fee15 = t572;
    *(uint8_t*)0x7fff001fee14 = t573;
    *(uint8_t*)0x7fff001fee13 = t574;
    *(uint8_t*)0x7fff001fee12 = t575;
    *(uint8_t*)0x7fff001fee11 = t576;
    *(uint64_t*)0x7fff001fee10 = v5764;

    // 0x1813b6ca1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5834;

    // 0x1813b6d0d: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5932;

    // 0x1813b6d22: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5973;

    // 0x1813b6d51: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = t577;
    *(uint8_t*)0x7fff001fee46 = t578;
    *(uint8_t*)0x7fff001fee45 = t579;
    *(uint8_t*)0x7fff001fee44 = t580;
    *(uint8_t*)0x7fff001fee43 = t581;
    *(uint8_t*)0x7fff001fee42 = t582;
    *(uint8_t*)0x7fff001fee41 = t583;
    *(uint64_t*)0x7fff001fee40 = v5772;

    // 0x1813b6d54: mov qword ptr [r10 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v5995;

    // 0x1813b6d58: mov qword ptr [r10 + 0x20], r8
    *(uint64_t*)0x7fff001fee60 = v5882;

    // 0x1813b6d5c: mov qword ptr [r10 + 0x18], rcx
    *(uint64_t*)0x7fff001fee58 = v5870;

    // 0x1813b6d60: mov qword ptr [r10 + 0x28], rax
    *(uint64_t*)0x7fff001fee68 = v5900;

    // 0x1813b6d64: mov qword ptr [r10 + 0x30], rdx
    *(uint64_t*)0x7fff001fee70 = v5913;

    // 0x1813b6d70: and edx, edi
    *(bytes<0>*)<sym> = t584;

    // 0x1813b6db7: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6164;

    // 0x1813b6e08: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t585;
    *(uint8_t*)0x7fff001fee06 = t586;
    *(uint8_t*)0x7fff001fee05 = t587;
    *(uint8_t*)0x7fff001fee04 = t588;
    *(uint8_t*)0x7fff001fee03 = t589;
    *(uint8_t*)0x7fff001fee02 = t590;
    *(uint8_t*)0x7fff001fee01 = t591;
    *(uint64_t*)0x7fff001fee00 = v6245;

    // 0x1813b6e3c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t592;
    *(uint8_t*)0x7fff001fedee = t593;
    *(uint8_t*)0x7fff001feded = t594;
    *(uint8_t*)0x7fff001fedec = t595;
    *(uint8_t*)0x7fff001fedeb = t596;
    *(uint8_t*)0x7fff001fedea = t597;
    *(uint8_t*)0x7fff001fede9 = t598;
    *(uint64_t*)0x7fff001fede8 = v6296;

    // 0x1813b6e4a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v6317;

    // 0x1813b6e6b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x1813b6ee7: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t606;
    *(uint8_t*)0x7fff001fee7e = t607;
    *(uint8_t*)0x7fff001fee7d = t608;
    *(uint8_t*)0x7fff001fee7c = t609;
    *(uint8_t*)0x7fff001fee7b = t610;
    *(uint8_t*)0x7fff001fee7a = t611;
    *(uint8_t*)0x7fff001fee79 = t612;
    *(uint64_t*)0x7fff001fee78 = v6520;

    // 0x1813b6f16: mov qword ptr [rdi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t613;
    *(uint8_t*)0x7fff001feebe = t614;
    *(uint8_t*)0x7fff001feebd = t615;
    *(uint8_t*)0x7fff001feebc = t616;
    *(uint8_t*)0x7fff001feebb = t617;
    *(uint8_t*)0x7fff001feeba = t618;
    *(uint8_t*)0x7fff001feeb9 = t619;
    *(uint64_t*)0x7fff001feeb8 = v6609;

    // 0x1813b6f4f: mov qword ptr [rdi + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t620;
    *(uint8_t*)0x7fff001feec6 = t621;
    *(uint8_t*)0x7fff001feec5 = t622;
    *(uint8_t*)0x7fff001feec4 = t623;
    *(uint8_t*)0x7fff001feec3 = t624;
    *(uint8_t*)0x7fff001feec2 = t625;
    *(uint8_t*)0x7fff001feec1 = t626;
    *(uint64_t*)0x7fff001feec0 = v6700;

    // 0x1813b6fc4: mov qword ptr [r9 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t627;
    *(uint8_t*)0x7fff001feefe = t628;
    *(uint8_t*)0x7fff001feefd = t629;
    *(uint8_t*)0x7fff001feefc = t630;
    *(uint8_t*)0x7fff001feefb = t631;
    *(uint8_t*)0x7fff001feefa = t632;
    *(uint8_t*)0x7fff001feef9 = t633;
    *(uint64_t*)0x7fff001feef8 = v6847;

    // 0x1813b6fe4: mov qword ptr [r9 + 0xc8], r8
    *(uint64_t*)0x7fff001fef08 = v6882;

    // 0x1813b700a: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6917;

    // 0x1813b7037: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6955;

    // 0x1813b703e: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6942;

    // 0x1813b7061: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7011;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t634;
    *(uint8_t*)0x7fff001feff6 = t635;
    *(uint8_t*)0x7fff001feff5 = t636;
    *(uint8_t*)0x7fff001feff4 = t637;
    *(uint8_t*)0x7fff001feff3 = t638;
    *(uint8_t*)0x7fff001feff2 = t639;
    *(uint8_t*)0x7fff001feff1 = t640;
    *(uint64_t*)0x7fff001feff0 = v7146;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v7150;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v7160;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t648;
    *(uint8_t*)0x7fff001fefde = t649;
    *(uint8_t*)0x7fff001fefdd = t650;
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint64_t*)0x7fff001fefd8 = v7166;

    // 0x1800117e7: push rdi
    *(uint64_t*)0x7fff001fefd0 = v7124;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t655;
    *(uint8_t*)0x7fff001fefce = t656;
    *(uint8_t*)0x7fff001fefcd = t657;
    *(uint8_t*)0x7fff001fefcc = t658;
    *(uint8_t*)0x7fff001fefcb = t659;
    *(uint8_t*)0x7fff001fefca = t660;
    *(uint8_t*)0x7fff001fefc9 = t661;
    *(uint64_t*)0x7fff001fefc8 = v7158;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x2e48bbe28f5e03db;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v7282;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff0ff = 0xf5;
    *(uint8_t*)0x7fff001ff0fe = 0xfc;
    *(uint8_t*)0x7fff001ff0fd = 0xf7;
    *(uint8_t*)0x7fff001ff0fc = 0x3d;
    *(uint8_t*)0x7fff001ff0fb = 0xcf;
    *(uint8_t*)0x7fff001ff0fa = 0x12;
    *(uint8_t*)0x7fff001ff0f9 = 0xff;
    *(uint64_t*)0x7fff001ff0f8 = v7402;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint16_t*)0x7fff001ff0e0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fee48 = v7502;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t662;
    *(uint8_t*)0x7fff001fee36 = t663;
    *(uint8_t*)0x7fff001fee35 = t664;
    *(uint8_t*)0x7fff001fee34 = t665;
    *(uint8_t*)0x7fff001fee33 = t666;
    *(uint8_t*)0x7fff001fee32 = t667;
    *(uint8_t*)0x7fff001fee31 = t668;
    *(uint64_t*)0x7fff001fee30 = v7458;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7568;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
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
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v7435;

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
    *(uint8_t*)0x7fff001fee2f = t669;
    *(uint8_t*)0x7fff001fee2e = t670;
    *(uint8_t*)0x7fff001fee2d = t671;
    *(uint8_t*)0x7fff001fee2c = t672;
    *(uint8_t*)0x7fff001fee2b = t673;
    *(uint8_t*)0x7fff001fee2a = t674;
    *(uint8_t*)0x7fff001fee29 = t675;
    *(uint64_t*)0x7fff001fee28 = v7582;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t676;
    *(uint8_t*)0x7fff001fee26 = t677;
    *(uint8_t*)0x7fff001fee25 = t678;
    *(uint8_t*)0x7fff001fee24 = t679;
    *(uint8_t*)0x7fff001fee23 = t680;
    *(uint8_t*)0x7fff001fee22 = t681;
    *(uint8_t*)0x7fff001fee21 = t682;
    *(uint64_t*)0x7fff001fee20 = v7499;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7693;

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
    *(uint8_t*)0x7fff001feebf = t683;
    *(uint8_t*)0x7fff001feebe = t684;
    *(uint8_t*)0x7fff001feebd = t685;
    *(uint8_t*)0x7fff001feebc = t686;
    *(uint8_t*)0x7fff001feebb = t687;
    *(uint8_t*)0x7fff001feeba = t688;
    *(uint8_t*)0x7fff001feeb9 = t689;
    *(uint64_t*)0x7fff001feeb8 = v7442;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t690;
    *(uint8_t*)0x7fff001feec6 = t691;
    *(uint8_t*)0x7fff001feec5 = t692;
    *(uint8_t*)0x7fff001feec4 = t693;
    *(uint8_t*)0x7fff001feec3 = t694;
    *(uint8_t*)0x7fff001feec2 = t695;
    *(uint8_t*)0x7fff001feec1 = t696;
    *(uint64_t*)0x7fff001feec0 = v7444;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v7371;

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
    *(uint8_t*)0x7fff001feee7 = t697;
    *(uint8_t*)0x7fff001feee6 = t698;
    *(uint8_t*)0x7fff001feee5 = t699;
    *(uint8_t*)0x7fff001feee4 = t700;
    *(uint8_t*)0x7fff001feee3 = t701;
    *(uint8_t*)0x7fff001feee2 = t702;
    *(uint8_t*)0x7fff001feee1 = t703;
    *(uint64_t*)0x7fff001feee0 = v7514;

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
    *(uint8_t*)0x7fff001feeff = t704;
    *(uint8_t*)0x7fff001feefe = t705;
    *(uint8_t*)0x7fff001feefd = t706;
    *(uint8_t*)0x7fff001feefc = t707;
    *(uint8_t*)0x7fff001feefb = t708;
    *(uint8_t*)0x7fff001feefa = t709;
    *(uint8_t*)0x7fff001feef9 = t710;
    *(uint64_t*)0x7fff001feef8 = v7511;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t711;
    *(uint8_t*)0x7fff001fee36 = t712;
    *(uint8_t*)0x7fff001fee35 = t713;
    *(uint8_t*)0x7fff001fee34 = t714;
    *(uint8_t*)0x7fff001fee33 = t715;
    *(uint8_t*)0x7fff001fee32 = t716;
    *(uint8_t*)0x7fff001fee31 = t717;
    *(uint64_t*)0x7fff001fee30 = v7709;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7857;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v7474;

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
    *(uint8_t*)0x7fff001fef37 = t718;
    *(uint8_t*)0x7fff001fef36 = t719;
    *(uint8_t*)0x7fff001fef35 = t720;
    *(uint8_t*)0x7fff001fef34 = t721;
    *(uint8_t*)0x7fff001fef33 = t722;
    *(uint8_t*)0x7fff001fef32 = t723;
    *(uint8_t*)0x7fff001fef31 = t724;
    *(uint64_t*)0x7fff001fef30 = v7706;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7508;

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
    *(uint8_t*)0x7fff001fef67 = t725;
    *(uint8_t*)0x7fff001fef66 = t726;
    *(uint8_t*)0x7fff001fef65 = t727;
    *(uint8_t*)0x7fff001fef64 = t728;
    *(uint8_t*)0x7fff001fef63 = t729;
    *(uint8_t*)0x7fff001fef62 = t730;
    *(uint8_t*)0x7fff001fef61 = t731;
    *(uint64_t*)0x7fff001fef60 = v7505;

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
    *(uint8_t*)0x7fff001fef7f = t732;
    *(uint8_t*)0x7fff001fef7e = t733;
    *(uint8_t*)0x7fff001fef7d = t734;
    *(uint8_t*)0x7fff001fef7c = t735;
    *(uint8_t*)0x7fff001fef7b = t736;
    *(uint8_t*)0x7fff001fef7a = t737;
    *(uint8_t*)0x7fff001fef79 = t738;
    *(uint64_t*)0x7fff001fef78 = v7170;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefb7 = t739;
    *(uint8_t*)0x7fff001fefb6 = t740;
    *(uint8_t*)0x7fff001fefb5 = t741;
    *(uint8_t*)0x7fff001fefb4 = t742;
    *(uint8_t*)0x7fff001fefb3 = t743;
    *(uint8_t*)0x7fff001fefb2 = t744;
    *(uint8_t*)0x7fff001fefb1 = t745;
    *(uint64_t*)0x7fff001fefb0 = v7870;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t746;
    *(uint8_t*)0x7fff001fefbe = t747;
    *(uint8_t*)0x7fff001fefbd = t748;
    *(uint8_t*)0x7fff001fefbc = t749;
    *(uint8_t*)0x7fff001fefbb = t750;
    *(uint8_t*)0x7fff001fefba = t751;
    *(uint8_t*)0x7fff001fefb9 = t752;
    *(uint64_t*)0x7fff001fefb8 = v7180;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7460;

    // 0x180407064: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8136;

    // 0x180ee488b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8169;

    // 0x180ee489c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8190;

    // 0x181661734: push rbp
    *(uint8_t*)0x7fff001fee37 = t746;
    *(uint8_t*)0x7fff001fee36 = t747;
    *(uint8_t*)0x7fff001fee35 = t748;
    *(uint8_t*)0x7fff001fee34 = t749;
    *(uint8_t*)0x7fff001fee33 = t750;
    *(uint8_t*)0x7fff001fee32 = t751;
    *(uint8_t*)0x7fff001fee31 = t752;
    *(uint64_t*)0x7fff001fee30 = v7180;

    // 0x181661757: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t753;
    *(uint8_t*)0x7fff001fee26 = t754;
    *(uint8_t*)0x7fff001fee25 = t755;
    *(uint8_t*)0x7fff001fee24 = t756;
    *(uint8_t*)0x7fff001fee23 = t757;
    *(uint8_t*)0x7fff001fee22 = t758;
    *(uint8_t*)0x7fff001fee21 = t759;
    *(uint64_t*)0x7fff001fee20 = v8257;

    // 0x181661765: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t760;
    *(uint8_t*)0x7fff001fedbe = t761;
    *(uint8_t*)0x7fff001fedbd = t762;
    *(uint8_t*)0x7fff001fedbc = t763;
    *(uint8_t*)0x7fff001fedbb = t764;
    *(uint8_t*)0x7fff001fedba = t765;
    *(uint8_t*)0x7fff001fedb9 = t766;
    *(uint64_t*)0x7fff001fedb8 = v8251;

    // 0x181661770: cmp rax, 0x38
    *(bytes<0>*)<sym> = t767;

    // 0x181661774: mov ecx, r10d
    *(bytes<0>*)<sym> = t768;

    // 0x181661777: adc ecx, 0
    *(bytes<0>*)<sym> = t769;

    // 0x181661795: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x821170c31c47e297;

    // 0x18166179c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8359;

    // 0x1816617ad: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x821170c31c47e298;

    // 0x1816617b4: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8389;

    // 0x1816617d5: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x118385c28d0436f4;

    // 0x1816617eb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xaf;
    *(uint8_t*)0x7fff001fee1e = 0xc3;
    *(uint8_t*)0x7fff001fee1d = 0x80;
    *(uint8_t*)0x7fff001fee1c = 0x38;
    *(uint8_t*)0x7fff001fee1b = 0xe7;
    *(uint8_t*)0x7fff001fee1a = 0xe5;
    *(uint8_t*)0x7fff001fee19 = 0x5e;
    *(uint64_t*)0x7fff001fee18 = v8340;

    // 0x1816617f7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v8459;

    // 0x181661819: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8435;

    // 0x18166182d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb6b05824be13012;

    // 0x181661834: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8548;

    // 0x1816618b9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v8593;

    // 0x181661925: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1e7aca6196da04e;

    // 0x18166192c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8865;

    // 0x181661936: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18166194c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x39472cfe83b82a52;

    // 0x181661953: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8911;

    // 0x18166195e: mov dword ptr [rbp - 0x94], r11d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181661971: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb786e6daa7df4078;

    // 0x181661977: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8950;

    // 0x18166198e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8980;

    // 0x1816619a3: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v8132;

    // 0x1816619af: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v9015;

    // 0x1816619ba: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0x58;
    *(uint8_t*)0x7fff001fed75 = 0xdb;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0x89;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0xef;
    *(uint64_t*)0x7fff001fed70 = v9034;

    // 0x1816619c6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9047;

    // 0x1816619d2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t770;
    *(uint8_t*)0x7fff001fed2e = t771;
    *(uint8_t*)0x7fff001fed2d = t772;
    *(uint8_t*)0x7fff001fed2c = t773;
    *(uint8_t*)0x7fff001fed2b = t774;
    *(uint8_t*)0x7fff001fed2a = t775;
    *(uint8_t*)0x7fff001fed29 = t776;
    *(uint64_t*)0x7fff001fed28 = v9060;

    // 0x1816619e1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t777;
    *(uint8_t*)0x7fff001fedb6 = t778;
    *(uint8_t*)0x7fff001fedb5 = t779;
    *(uint8_t*)0x7fff001fedb4 = t780;
    *(uint8_t*)0x7fff001fedb3 = t781;
    *(uint8_t*)0x7fff001fedb2 = t782;
    *(uint8_t*)0x7fff001fedb1 = t783;
    *(uint64_t*)0x7fff001fedb0 = v9073;

    // 0x1816619ed: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t784;
    *(uint8_t*)0x7fff001fedd6 = t785;
    *(uint8_t*)0x7fff001fedd5 = t786;
    *(uint8_t*)0x7fff001fedd4 = t787;
    *(uint8_t*)0x7fff001fedd3 = t788;
    *(uint8_t*)0x7fff001fedd2 = t789;
    *(uint8_t*)0x7fff001fedd1 = t790;
    *(uint64_t*)0x7fff001fedd0 = v9086;

    // 0x1816619f9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x80;
    *(uint8_t*)0x7fff001fed02 = 0x29;
    *(uint8_t*)0x7fff001fed01 = 0x1f;
    *(uint64_t*)0x7fff001fed00 = v9099;

    // 0x181661a08: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t791;
    *(uint8_t*)0x7fff001fecfe = t792;
    *(uint8_t*)0x7fff001fecfd = t793;
    *(uint8_t*)0x7fff001fecfc = t794;
    *(uint8_t*)0x7fff001fecfb = t795;
    *(uint8_t*)0x7fff001fecfa = t796;
    *(uint8_t*)0x7fff001fecf9 = t797;
    *(uint64_t*)0x7fff001fecf8 = v9112;

    // 0x181661a17: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t798;
    *(uint8_t*)0x7fff001fecf6 = t799;
    *(uint8_t*)0x7fff001fecf5 = t800;
    *(uint8_t*)0x7fff001fecf4 = t801;
    *(uint8_t*)0x7fff001fecf3 = t802;
    *(uint8_t*)0x7fff001fecf2 = t803;
    *(uint8_t*)0x7fff001fecf1 = t804;
    *(uint64_t*)0x7fff001fecf0 = v9125;

    // 0x181661a26: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9138;

    // 0x181661a35: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9151;

    // 0x181661a44: mov eax, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t805;

    // 0x181661a4c: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t750;
    *(uint8_t*)0x7fff001fee0a = t751;
    *(uint8_t*)0x7fff001fee09 = t752;
    *(uint32_t*)0x7fff001fee08 = v9166;

    // 0x181661a57: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9176;

    // 0x181661a66: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9189;

    // 0x181661a6d: mov qword ptr [rsi + r13], r8
    *(uint8_t*)0x7fff001fecb7 = t806;
    *(uint8_t*)0x7fff001fecb6 = t807;
    *(uint8_t*)0x7fff001fecb5 = t808;
    *(uint8_t*)0x7fff001fecb4 = t809;
    *(uint8_t*)0x7fff001fecb3 = t810;
    *(uint8_t*)0x7fff001fecb2 = t811;
    *(uint8_t*)0x7fff001fecb1 = t812;
    *(uint64_t*)0x7fff001fecb0 = v8635;

    // 0x181661a8a: cmp rax, r8
    *(bytes<0>*)<sym> = t813;

    // 0x181661a8d: mov ecx, r10d
    *(bytes<0>*)<sym> = t768;

    // 0x181661a90: adc ecx, 0
    *(bytes<0>*)<sym> = t814;

    // 0x181661ab9: cmp rax, 0x40
    *(bytes<0>*)<sym> = t815;

    // 0x181661abd: mov ecx, r10d
    *(bytes<0>*)<sym> = t768;

    // 0x181661ac0: adc ecx, 0
    *(bytes<0>*)<sym> = t816;

    // 0x181661ad4: movdqu xmm0, xmmword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t817;

    // 0x181661ae0: cmp rax, r8
    *(bytes<0>*)<sym> = t818;

    // 0x181661ae3: adc r10d, 0
    *(bytes<0>*)<sym> = t819;

    // 0x181661af8: movdqu xmm1, xmmword ptr [rax + r10]
    *(bytes<0>*)<sym> = t817;

    // 0x181661b32: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t820;
    *(uint8_t*)0x7fff001fee06 = t821;
    *(uint8_t*)0x7fff001fee05 = t822;
    *(uint8_t*)0x7fff001fee04 = t823;
    *(uint8_t*)0x7fff001fee03 = t824;
    *(uint8_t*)0x7fff001fee02 = t825;
    *(uint8_t*)0x7fff001fee01 = t826;
    *(uint64_t*)0x7fff001fee00 = v9164;

    // 0x181661b43: movdqu xmmword ptr [rdx + rax], xmm1
    *(uint8_t*)0x7fff001fecbf = v3528;
    *(uint8_t*)0x7fff001fecbe = v3529;
    *(uint8_t*)0x7fff001fecbd = v3530;
    *(uint8_t*)0x7fff001fecbc = v3531;
    *(uint8_t*)0x7fff001fecbb = v3532;
    *(uint8_t*)0x7fff001fecba = v3533;
    *(uint8_t*)0x7fff001fecb9 = v3534;
    *(uint8_t*)0x7fff001fecb7 = v9203;
    *(uint8_t*)0x7fff001fecb6 = v9204;
    *(uint8_t*)0x7fff001fecb5 = v9205;
    *(uint8_t*)0x7fff001fecb4 = v9206;
    *(uint8_t*)0x7fff001fecb3 = v9207;
    *(uint8_t*)0x7fff001fecb2 = v9208;
    *(uint8_t*)0x7fff001fecb1 = v9209;
    *(uint128_t*)0x7fff001fecb0 = v9398;

    // 0x181661c0c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9706;

    // 0x181661c7e: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x14;
    *(uint8_t*)0x7fff001fed0e = 0x7b;
    *(uint8_t*)0x7fff001fed0d = 0xb1;
    *(uint8_t*)0x7fff001fed0c = 0x55;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0xb0;
    *(uint8_t*)0x7fff001fed09 = 0x63;
    *(uint64_t*)0x7fff001fed08 = v9840;

    // 0x181661cbc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0xd0;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0xd1;
    *(uint8_t*)0x7fff001fed92 = 0xfc;
    *(uint8_t*)0x7fff001fed91 = 0x74;
    *(uint64_t*)0x7fff001fed90 = v9920;

    // 0x181661cd3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x28;
    *(uint8_t*)0x7fff001fed4e = 0x93;
    *(uint8_t*)0x7fff001fed4d = 0x3e;
    *(uint8_t*)0x7fff001fed4c = 0x29;
    *(uint8_t*)0x7fff001fed4b = 0x72;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x1f;
    *(uint64_t*)0x7fff001fed48 = v9941;

    // 0x181661d0b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9999;

    // 0x181661d23: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x70391b8a4b3ed3f7;

    // 0x181661d26: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181661d59: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = v3528;
    *(uint8_t*)0x7fff001fecbe = v3529;
    *(uint8_t*)0x7fff001fecbd = v3530;
    *(uint8_t*)0x7fff001fecbc = v3531;
    *(uint8_t*)0x7fff001fecbb = v3532;
    *(uint8_t*)0x7fff001fecba = v3533;
    *(uint8_t*)0x7fff001fecb9 = v3534;
    *(uint8_t*)0x7fff001fecb7 = v9203;
    *(uint8_t*)0x7fff001fecb6 = v9204;
    *(uint8_t*)0x7fff001fecb5 = v9205;
    *(uint8_t*)0x7fff001fecb4 = v9206;
    *(uint8_t*)0x7fff001fecb3 = v9207;
    *(uint8_t*)0x7fff001fecb2 = v9208;
    *(uint8_t*)0x7fff001fecb1 = v9209;
    *(uint128_t*)0x7fff001fecb0 = v9341;

    // 0x181661d72: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdb7b0ff688ba7571;

    // 0x181661d79: mov byte ptr [rbp - 7], r13b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x181661db0: mov dword ptr [rcx + r15], r11d
    *(uint8_t*)0x7fff001fecb3 = t827;
    *(uint8_t*)0x7fff001fecb2 = t828;
    *(uint8_t*)0x7fff001fecb1 = t829;
    *(uint32_t*)0x7fff001fecb0 = t830;

    // 0x181661db7: mov dword ptr [r10 + r9], ecx
    *(uint8_t*)0x7fff001fecb3 = t750;
    *(uint8_t*)0x7fff001fecb2 = t751;
    *(uint8_t*)0x7fff001fecb1 = t752;
    *(uint32_t*)0x7fff001fecb0 = v9166;

    // 0x181661dcf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdf846f953def09f0;

    // 0x181661dd6: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181661e30: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10330;

    // 0x181661eb9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10497;

    // 0x181661ed1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x665178198dd26a33;

    // 0x181661edb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10538;

    // 0x181661f1b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1eccd375d1529767;

    // 0x181661f22: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181661f33: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10362;

    // 0x181661f70: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6b0ee35b44bddf37;

    // 0x181661f79: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x181661fae: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xeb;
    *(uint8_t*)0x7fff001fed26 = 0xea;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0x71;
    *(uint8_t*)0x7fff001fed23 = 0x4e;
    *(uint8_t*)0x7fff001fed22 = 0x54;
    *(uint8_t*)0x7fff001fed21 = 0x69;
    *(uint64_t*)0x7fff001fed20 = v10791;

    // 0x181661fd1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10839;

    // 0x181662055: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11002;

    // 0x18166206a: cmp r8, rcx
    *(bytes<0>*)<sym> = t831;

    // 0x181662071: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t832;
    *(uint8_t*)0x7fff001fee2c = t832;

    // 0x1816620ae: cmp rbx, rcx
    *(bytes<0>*)<sym> = t833;

    // 0x1816620b5: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t834;
    *(uint8_t*)0x7fff001fee2d = t834;

    // 0x1816620f2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x1816620f9: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t836;
    *(uint8_t*)0x7fff001fee2e = t836;

    // 0x181662129: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t837;
    *(uint8_t*)0x7fff001fed46 = t838;
    *(uint8_t*)0x7fff001fed45 = t839;
    *(uint8_t*)0x7fff001fed44 = t840;
    *(uint8_t*)0x7fff001fed43 = t841;
    *(uint8_t*)0x7fff001fed42 = t842;
    *(uint8_t*)0x7fff001fed41 = t843;
    *(uint64_t*)0x7fff001fed40 = v11239;

    // 0x18166216f: movzx eax, r14b
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x181662173: and eax, r15d
    *(bytes<0>*)<sym> = t846;

    // 0x18166217d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t847;
    *(uint8_t*)0x7fff001fed5e = t848;
    *(uint8_t*)0x7fff001fed5d = t849;
    *(uint8_t*)0x7fff001fed5c = t850;
    *(uint8_t*)0x7fff001fed5b = t851;
    *(uint8_t*)0x7fff001fed5a = t852;
    *(uint8_t*)0x7fff001fed59 = t853;
    *(uint64_t*)0x7fff001fed58 = v11362;

    // 0x181662187: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t854;
    *(uint8_t*)0x7fff001fed86 = t855;
    *(uint8_t*)0x7fff001fed85 = t856;
    *(uint8_t*)0x7fff001fed84 = t857;
    *(uint8_t*)0x7fff001fed83 = t858;
    *(uint8_t*)0x7fff001fed82 = t859;
    *(uint8_t*)0x7fff001fed81 = t860;
    *(uint64_t*)0x7fff001fed80 = v11386;

    // 0x1816621a3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11420;

    // 0x181662236: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t861;
    *(uint8_t*)0x7fff001fedb6 = t862;
    *(uint8_t*)0x7fff001fedb5 = t863;
    *(uint8_t*)0x7fff001fedb4 = t864;
    *(uint8_t*)0x7fff001fedb3 = t865;
    *(uint8_t*)0x7fff001fedb2 = t866;
    *(uint8_t*)0x7fff001fedb1 = t867;
    *(uint64_t*)0x7fff001fedb0 = v11595;

    // 0x1816622a9: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t868;
    *(uint8_t*)0x7fff001fee16 = t869;
    *(uint8_t*)0x7fff001fee15 = t870;
    *(uint8_t*)0x7fff001fee14 = t871;
    *(uint8_t*)0x7fff001fee13 = t872;
    *(uint8_t*)0x7fff001fee12 = t873;
    *(uint8_t*)0x7fff001fee11 = t874;
    *(uint64_t*)0x7fff001fee10 = v11583;

    // 0x1816622d7: and r13d, esi
    *(bytes<0>*)<sym> = t875;

    // 0x1816622de: lea r9d, [rax + r14]
    *(bytes<0>*)<sym> = t876;

    // 0x1816622e2: and r9d, esi
    *(bytes<0>*)<sym> = t877;

    // 0x1816622f6: mov r11d, eax
    *(bytes<0>*)<sym> = t878;

    // 0x1816622f9: and r11d, esi
    *(bytes<0>*)<sym> = t879;

    // 0x1816622fe: cmp r13d, r9d
    *(bytes<0>*)<sym> = t880;

    // 0x181662304: add ecx, edx
    *(bytes<0>*)<sym> = t881;

    // 0x181662306: add eax, ecx
    *(bytes<0>*)<sym> = t882;

    // 0x181662308: and esi, eax
    *(bytes<0>*)<sym> = t883;

    // 0x18166231f: cmp r11d, esi
    *(bytes<0>*)<sym> = t884;

    // 0x181662330: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t885;
    *(uint8_t*)0x7fff001fee46 = t886;
    *(uint8_t*)0x7fff001fee45 = t887;
    *(uint8_t*)0x7fff001fee44 = t888;
    *(uint8_t*)0x7fff001fee43 = t889;
    *(uint8_t*)0x7fff001fee42 = t890;
    *(uint8_t*)0x7fff001fee41 = t891;
    *(uint64_t*)0x7fff001fee40 = v11974;

    // 0x181662334: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t892;
    *(uint8_t*)0x7fff001fee4e = t893;
    *(uint8_t*)0x7fff001fee4d = t894;
    *(uint8_t*)0x7fff001fee4c = t895;
    *(uint8_t*)0x7fff001fee4b = t896;
    *(uint8_t*)0x7fff001fee4a = t897;
    *(uint8_t*)0x7fff001fee49 = t898;
    *(uint64_t*)0x7fff001fee48 = v11819;

    // 0x181662339: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t899;
    *(uint8_t*)0x7fff001fee7e = t900;
    *(uint8_t*)0x7fff001fee7d = t901;
    *(uint8_t*)0x7fff001fee7c = t902;
    *(uint8_t*)0x7fff001fee7b = t903;
    *(uint8_t*)0x7fff001fee7a = t904;
    *(uint8_t*)0x7fff001fee79 = t905;
    *(uint64_t*)0x7fff001fee78 = v11585;

    // 0x18166233e: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t906;
    *(uint8_t*)0x7fff001feebe = t907;
    *(uint8_t*)0x7fff001feebd = t908;
    *(uint8_t*)0x7fff001feebc = t909;
    *(uint8_t*)0x7fff001feebb = t910;
    *(uint8_t*)0x7fff001feeba = t911;
    *(uint8_t*)0x7fff001feeb9 = t912;
    *(uint64_t*)0x7fff001feeb8 = v11771;

    // 0x181662346: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t913;

    // 0x181662363: movzx eax, dl
    *(bytes<0>*)<sym> = t914;
    *(bytes<0>*)<sym> = t915;

    // 0x1816623bf: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t916;
    *(uint8_t*)0x7fff001feec6 = t917;
    *(uint8_t*)0x7fff001feec5 = t918;
    *(uint8_t*)0x7fff001feec4 = t919;
    *(uint8_t*)0x7fff001feec3 = t920;
    *(uint8_t*)0x7fff001feec2 = t921;
    *(uint8_t*)0x7fff001feec1 = t922;
    *(uint64_t*)0x7fff001feec0 = v12191;

    // 0x18166245b: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t923;
    *(uint8_t*)0x7fff001feefe = t924;
    *(uint8_t*)0x7fff001feefd = t925;
    *(uint8_t*)0x7fff001feefc = t926;
    *(uint8_t*)0x7fff001feefb = t927;
    *(uint8_t*)0x7fff001feefa = t928;
    *(uint8_t*)0x7fff001feef9 = t929;
    *(uint64_t*)0x7fff001feef8 = v12355;

    // 0x1816624fb: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t930;
    *(uint8_t*)0x7fff001fef0e = t931;
    *(uint8_t*)0x7fff001fef0d = t932;
    *(uint8_t*)0x7fff001fef0c = t933;
    *(uint8_t*)0x7fff001fef0b = t934;
    *(uint8_t*)0x7fff001fef0a = t935;
    *(uint8_t*)0x7fff001fef09 = t936;
    *(uint64_t*)0x7fff001fef08 = v12535;

    // 0x181662548: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t937;
    *(uint8_t*)0x7fff001fef36 = t938;
    *(uint8_t*)0x7fff001fef35 = t939;
    *(uint8_t*)0x7fff001fef34 = t940;
    *(uint8_t*)0x7fff001fef33 = t941;
    *(uint8_t*)0x7fff001fef32 = t942;
    *(uint8_t*)0x7fff001fef31 = t943;
    *(uint64_t*)0x7fff001fef30 = v12615;

    // 0x181662573: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t944;
    *(uint8_t*)0x7fff001fef66 = t945;
    *(uint8_t*)0x7fff001fef65 = t946;
    *(uint8_t*)0x7fff001fef64 = t947;
    *(uint8_t*)0x7fff001fef63 = t948;
    *(uint8_t*)0x7fff001fef62 = t949;
    *(uint8_t*)0x7fff001fef61 = t950;
    *(uint64_t*)0x7fff001fef60 = v12646;

    // 0x1816625a3: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t951;

    // 0x1816625c6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t952;
    *(uint8_t*)0x7fff001fef7e = t953;
    *(uint8_t*)0x7fff001fef7d = t954;
    *(uint8_t*)0x7fff001fef7c = t955;
    *(uint8_t*)0x7fff001fef7b = t956;
    *(uint8_t*)0x7fff001fef7a = t957;
    *(uint8_t*)0x7fff001fef79 = t958;
    *(uint64_t*)0x7fff001fef78 = v12718;

    // 0x181662632: movzx edx, dl
    *(bytes<0>*)<sym> = t959;
    *(bytes<0>*)<sym> = t960;

    // 0x181662635: and edx, r8d
    *(bytes<0>*)<sym> = t961;

    // 0x181662638: or edx, eax
    *(bytes<0>*)<sym> = t962;

    // 0x181662660: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t963;
    *(uint8_t*)0x7fff001fef86 = t964;
    *(uint8_t*)0x7fff001fef85 = t965;
    *(uint8_t*)0x7fff001fef84 = t966;
    *(uint8_t*)0x7fff001fef83 = t967;
    *(uint8_t*)0x7fff001fef82 = t968;
    *(uint8_t*)0x7fff001fef81 = t969;
    *(uint64_t*)0x7fff001fef80 = v12968;

    // 0x181662668: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t970;
    *(uint8_t*)0x7fff001fef8e = t971;
    *(uint8_t*)0x7fff001fef8d = t972;
    *(uint8_t*)0x7fff001fef8c = t973;
    *(uint8_t*)0x7fff001fef8b = t974;
    *(uint8_t*)0x7fff001fef8a = t975;
    *(uint8_t*)0x7fff001fef89 = t976;
    *(uint64_t*)0x7fff001fef88 = v12976;

    // 0x1816626b5: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t977;

    // 0x1816626d8: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t978;
    *(uint8_t*)0x7fff001fefb6 = t979;
    *(uint8_t*)0x7fff001fefb5 = t980;
    *(uint8_t*)0x7fff001fefb4 = t981;
    *(uint8_t*)0x7fff001fefb3 = t982;
    *(uint8_t*)0x7fff001fefb2 = t983;
    *(uint8_t*)0x7fff001fefb1 = t984;
    *(uint64_t*)0x7fff001fefb0 = v13064;

    // 0x1816626f3: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t985;
    *(uint8_t*)0x7fff001fefc6 = t986;
    *(uint8_t*)0x7fff001fefc5 = t987;
    *(uint8_t*)0x7fff001fefc4 = t988;
    *(uint8_t*)0x7fff001fefc3 = t989;
    *(uint8_t*)0x7fff001fefc2 = t990;
    *(uint8_t*)0x7fff001fefc1 = t991;
    *(uint64_t*)0x7fff001fefc0 = v13129;

    // 0x1816626fb: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t992;
    *(uint8_t*)0x7fff001fefce = t993;
    *(uint8_t*)0x7fff001fefcd = t994;
    *(uint8_t*)0x7fff001fefcc = t995;
    *(uint8_t*)0x7fff001fefcb = t996;
    *(uint8_t*)0x7fff001fefca = t997;
    *(uint8_t*)0x7fff001fefc9 = t998;
    *(uint64_t*)0x7fff001fefc8 = v13137;

    // 0x181662779: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t999;
    *(uint8_t*)0x7fff001fefde = t1000;
    *(uint8_t*)0x7fff001fefdd = t1001;
    *(uint8_t*)0x7fff001fefdc = t1002;
    *(uint8_t*)0x7fff001fefdb = t1003;
    *(uint8_t*)0x7fff001fefda = t1004;
    *(uint8_t*)0x7fff001fefd9 = t1005;
    *(uint64_t*)0x7fff001fefd8 = v13269;

    // 0x1803d5bcb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5bd0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t1006;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t1007;

    // 0x1803d5bd8: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5bdd;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t1008;
    *(uint8_t*)0x7fff001feff6 = t1009;
    *(uint8_t*)0x7fff001feff5 = t1010;
    *(uint8_t*)0x7fff001feff4 = t1011;
    *(uint8_t*)0x7fff001feff3 = t1012;
    *(uint8_t*)0x7fff001feff2 = t1013;
    *(uint8_t*)0x7fff001feff1 = t1014;
    *(uint64_t*)0x7fff001feff0 = v13522;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t1015;
    *(uint8_t*)0x7fff001fefee = t1016;
    *(uint8_t*)0x7fff001fefed = t1017;
    *(uint8_t*)0x7fff001fefec = t1018;
    *(uint8_t*)0x7fff001fefeb = t1019;
    *(uint8_t*)0x7fff001fefea = t1020;
    *(uint8_t*)0x7fff001fefe9 = t1021;
    *(uint64_t*)0x7fff001fefe8 = v13526;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1022;
    *(uint8_t*)0x7fff001fefe6 = t1023;
    *(uint8_t*)0x7fff001fefe5 = t1024;
    *(uint8_t*)0x7fff001fefe4 = t1025;
    *(uint8_t*)0x7fff001fefe3 = t1026;
    *(uint8_t*)0x7fff001fefe2 = t1027;
    *(uint8_t*)0x7fff001fefe1 = t1028;
    *(uint64_t*)0x7fff001fefe0 = v13542;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t1029;
    *(uint8_t*)0x7fff001fefde = t1030;
    *(uint8_t*)0x7fff001fefdd = t1031;
    *(uint8_t*)0x7fff001fefdc = t1032;
    *(uint8_t*)0x7fff001fefdb = t1033;
    *(uint8_t*)0x7fff001fefda = t1034;
    *(uint8_t*)0x7fff001fefd9 = t1035;
    *(uint64_t*)0x7fff001fefd8 = v13500;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t1036;
    *(uint8_t*)0x7fff001fefd6 = t1037;
    *(uint8_t*)0x7fff001fefd5 = t1038;
    *(uint8_t*)0x7fff001fefd4 = t1039;
    *(uint8_t*)0x7fff001fefd3 = t1040;
    *(uint8_t*)0x7fff001fefd2 = t1041;
    *(uint8_t*)0x7fff001fefd1 = t1042;
    *(uint64_t*)0x7fff001fefd0 = v13557;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t1043;
    *(uint8_t*)0x7fff001fefce = t1044;
    *(uint8_t*)0x7fff001fefcd = t1045;
    *(uint8_t*)0x7fff001fefcc = t1046;
    *(uint8_t*)0x7fff001fefcb = t1047;
    *(uint8_t*)0x7fff001fefca = t1048;
    *(uint8_t*)0x7fff001fefc9 = t1049;
    *(uint64_t*)0x7fff001fefc8 = v13534;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a5601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0xf4c2ebc8ab3a5603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0xf4c2ebc8ab3a5605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0xf4c2ebc8ab3a5607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0xf4c2ebc8ab3a5609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0xf4c2ebc8ab3a560b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0xf4c2ebc8ab3a560d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0xf4c2ebc8ab3a560f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0xf4c2ebc8ab3a5611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0xf4c2ebc8ab3a5613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0xf4c2ebc8ab3a5615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0xf4c2ebc8ab3a5617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0xf4c2ebc8ab3a5619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0xf4c2ebc8ab3a561b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0xf4c2ebc8ab3a561d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0xf4c2ebc8ab3a561f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0xf4c2ebc8ab3a5621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0xf4c2ebc8ab3a5623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0xf4c2ebc8ab3a5625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0xf4c2ebc8ab3a5627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0xf4c2ebc8ab3a5629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0xf4c2ebc8ab3a562b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0xf4c2ebc8ab3a562d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0xf4c2ebc8ab3a562f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xf4c2ebc8ab3a5631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xf4c2ebc8ab3a5633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xf4c2ebc8ab3a5635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xf4c2ebc8ab3a5637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xf4c2ebc8ab3a5639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xf4c2ebc8ab3a563b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xf4c2ebc8ab3a563d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xf4c2ebc8ab3a563f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xf4c2ebc8ab3a5641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xf4c2ebc8ab3a5643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xf4c2ebc8ab3a5645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xf4c2ebc8ab3a5647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xf4c2ebc8ab3a5649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xf4c2ebc8ab3a564b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xf4c2ebc8ab3a564d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xf4c2ebc8ab3a564f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0xf4c2ebc8ab3a5651: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;
```

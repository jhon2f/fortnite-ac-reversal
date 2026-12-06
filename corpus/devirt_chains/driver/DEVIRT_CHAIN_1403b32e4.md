# Devirtualized pseudocode — chain driver_1403b32e4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b32e4` |
| seed | `0xd806a6abc0003056` |
| insns_emulated | `4000` |
| expected_insns | `1526` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1437 |
| raw mem_writes | 6462 |
| stmts after lifting | 3229 |
| constant-only writes before fold | 1576 |
| constant-only writes after fold  | 1576 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 915 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258a2
```

## CSE common sub-expressions

```
    t1 = (v2863 + v2057)
    t2 = (v2899 - v2889)
    t3 = (v2909 + v2901)
    t4 = (v2919 + v2889)
    t5 = (v4426 - v4208)
    t6 = (v4436 + v4208)
    t7 = (v4461 - v4463)
    t8 = (v4473 + v4463)
    t9 = zext<?>(v4496)
   t10 = -(v4497)
   t11 = (v4497 + v4515)
   t12 = (v4519 - v4515)
   t13 = (v4566 - v4568)
   t14 = (v4578 + v4568)
   t15 = (v4601 - v4603)
   t16 = (v4613 + v4603)
   t17 = (v4636 - v4638)
   t18 = (v4648 + v4638)
   t19 = (v4671 - v4673)
   t20 = (v4683 + v4673)
   t21 = (v4913 + v4982)
   t22 = (v5059 - v5051)
   t23 = (v5069 + v5061)
   t24 = (v5136 ^ v5132)
   t25 = (v5138 * v5132)
   t26 = (v5149 >> 0x3c)
   t27 = (v5158 >> 0x20)
   t28 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t29 = (v5167 ^ v5145)
   t30 = (v5174 * v5132)
   t31 = (v5187 ^ v5185)
   t32 = (v5189 * v5185)
   t33 = (v5200 >> 0x3c)
   t34 = (v5209 >> 0x20)
   t35 = (v5211 >> (zext<64>(extract<7:0>(v5202)) & 0x3f))
   t36 = (v5227 ^ v5225)
   t37 = (v5240 * v5225)
   t38 = (v5251 >> 0x3c)
   t39 = (v5260 >> 0x20)
   t40 = (v5262 >> (zext<64>(extract<7:0>(v5253)) & 0x3f))
   t41 = (v5218 ^ v5196)
   t42 = (v5276 * v5185)
   t43 = (v5269 ^ v5247)
   t44 = (v5287 * v5225)
   t45 = (v5300 ^ v5298)
   t46 = (v5302 * v5298)
   t47 = (v5313 >> 0x3c)
   t48 = (v5322 >> 0x20)
   t49 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t50 = (v5331 ^ v5309)
   t51 = (v5338 * v5298)
   t52 = (v5181 ^ v5283)
   t53 = zext<?>(v5356)
   t54 = (v5361 ^ v5359)
   t55 = (v5363 * v5359)
   t56 = (v5374 >> 0x3c)
   t57 = (v5383 >> 0x20)
   t58 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
   t59 = (v5294 ^ v5283)
   t60 = (v5345 ^ v5283)
   t61 = (v5392 ^ v5370)
   t62 = (v5413 * v5359)
   t63 = (v5426 ^ v5424)
   t64 = (v5428 * v5424)
   t65 = (v5439 >> 0x3c)
   t66 = (v5448 >> 0x20)
   t67 = (v5450 >> (zext<64>(extract<7:0>(v5441)) & 0x3f))
   t68 = (v5468 ^ v5466)
   t69 = (v5470 * v5466)
   t70 = (v5481 >> 0x3c)
   t71 = (v5490 >> 0x20)
   t72 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t73 = (v5457 ^ v5435)
   t74 = (v5506 * v5424)
   t75 = (v5499 ^ v5477)
   t76 = (v5517 * v5466)
   t77 = (v5357 ^ v5530)
   t78 = (v5532 * v5530)
   t79 = (v5543 >> 0x3c)
   t80 = (v5552 >> 0x20)
   t81 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t82 = (v5561 ^ v5539)
   t83 = (v5568 * v5530)
   t84 = (v5513 ^ v5420)
   t85 = (v5524 ^ v5420)
   t86 = (v5575 ^ v5420)
   t87 = zext<?>(v5600)
   t88 = (v5615 ^ v5593)
   t89 = concat(0x0, ((v5629 == 1) ? 0x1 : 0x0))
   t90 = (v5651 ^ v5586)
   t91 = concat(0x0, ((v5665 == 1) ? 0x1 : 0x0))
   t92 = (v5691 ^ v5579)
   t93 = (v5715 ^ v5406)
   t94 = concat(0x0, ((v5729 == 1) ? 0x1 : 0x0))
   t95 = (v5751 ^ v5399)
   t96 = (v5764 ^ v5349)
   t97 = concat(extract<63:8>(v5586), 0x0)
   t98 = (v6128 ^ v6126)
   t99 = (v6130 * v6126)
  t100 = (v6141 >> 0x3c)
  t101 = (v6150 >> 0x20)
  t102 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
  t103 = (v6168 ^ v6166)
  t104 = (v6170 * v6166)
  t105 = (v6181 >> 0x3c)
  t106 = (v6190 >> 0x20)
  t107 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
  t108 = (v6159 ^ v6137)
  t109 = (v6206 * v6126)
  t110 = (v6199 ^ v6177)
  t111 = (v6219 * v6166)
  t112 = (v6226 ^ v6217)
  t113 = concat(0xc75b2ba957649b, ((v6299 == 1) ? 0x1 : 0x0))
  t114 = (v6124 ^ v6307)
  t115 = (v6322 * v6307)
  t116 = (v6333 >> 0x3c)
  t117 = (v6342 >> 0x20)
  t118 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
  t119 = (v6351 ^ v6329)
  t120 = (v6358 * v6307)
  t121 = (v6365 ^ v6289)
  t122 = concat(0x0, ((v6402 == 1) ? 0x1 : 0x0))
  t123 = (v6421 ^ v6419)
  t124 = (v6423 * v6419)
  t125 = (v6434 >> 0x3c)
  t126 = (v6443 >> 0x20)
  t127 = (v6445 >> (zext<64>(extract<7:0>(v6436)) & 0x3f))
  t128 = (v6452 ^ v6430)
  t129 = (v6459 * v6419)
  t130 = concat(0xc75b2ba957649b, (((v6299 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)))
  t131 = (v6466 ^ v6289)
  t132 = concat(0x0, ((v6508 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6512)
  t134 = (v6526 ^ v6522)
  t135 = (v6528 * v6522)
  t136 = (v6539 >> 0x3c)
  t137 = (v6548 >> 0x20)
  t138 = (v6550 >> (zext<64>(extract<7:0>(v6541)) & 0x3f))
  t139 = (v6557 ^ v6535)
  t140 = (v6564 * v6522)
  t141 = (v6579 ^ v6577)
  t142 = (v6581 * v6577)
  t143 = (v6592 >> 0x3c)
  t144 = (v6601 >> 0x20)
  t145 = (v6603 >> (zext<64>(extract<7:0>(v6594)) & 0x3f))
  t146 = (v6610 ^ v6588)
  t147 = (v6617 * v6577)
  t148 = (v6624 ^ v6575)
  t149 = (v6637 ^ v6635)
  t150 = (v6639 * v6635)
  t151 = (v6650 >> 0x3c)
  t152 = (v6659 >> 0x20)
  t153 = (v6661 >> (zext<64>(extract<7:0>(v6652)) & 0x3f))
  t154 = (v6675 ^ v6628)
  t155 = (v6668 ^ v6646)
  t156 = (v6684 * v6635)
  t157 = (v6691 ^ v6575)
  t158 = (v6713 ^ v6695)
  t159 = (v6715 | v6677)
  t160 = (v6524 ^ v6729)
  t161 = (v6731 * v6729)
  t162 = (v6742 >> 0x3c)
  t163 = (v6751 >> 0x20)
  t164 = (v6753 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
  t165 = (v6760 ^ v6738)
  t166 = (v6767 * v6729)
  t167 = (v6774 ^ v6575)
  t168 = (v6785 ^ v6778)
  t169 = (v6787 | v6722)
  t170 = concat(0x0, ((v6839 == 1) ? 0x1 : 0x0))
  t171 = (v5753 | v5724)
  t172 = (v6843 | v5766)
  t173 = concat(0x0, ((v6962 == 0) ? 0x1 : 0x0))
  t174 = (v6966 | v5624)
  t175 = zext<?>(v6975)
  t176 = (v6968 | v5660)
  t177 = concat(0x0, ((v6995 == 0) ? 0x1 : 0x0))
  t178 = zext<?>(v6999)
  t179 = (v7000 | v5911)
  t180 = (v7021 * v7014)
  t181 = (v7027 + v7023)
  t182 = (v7029 * v4617)
  t183 = (v7305 - v7095)
  t184 = (v7307 + v7294)
  t185 = (v7315 - v7233)
  t186 = (v7339 + v7331)
  t187 = (v7478 >> 0x29)
  t188 = (v7489 * v7487)
  t189 = extract<127:64>((zext<?>(v7489) * 0xe2ed9a0000000000))
  t190 = zext<?>(v7498)
  t191 = zext<?>(v7503)
  t192 = (v7512 & v7476)
  t193 = zext<?>(v7523)
  t194 = zext<?>(v7526)
  t195 = zext<?>(v7534)
  t196 = (v7516 * v7543)
  t197 = extract<127:64>((zext<?>(v7516) * 0x9178fee166f176cd))
  t198 = zext<?>(v7550)
  t199 = (v7545 + v7496)
  t200 = zext<?>(v7620)
  t201 = (v7633 & v7612)
  t202 = (v7635 + v7635)
  t203 = (v7612 + v7650)
  t204 = (v7652 - v7642)
  t205 = zext<?>(v7664)
  t206 = (v7672 >> 0x23)
  t207 = zext<?>(v7681)
  t208 = (v7654 & v7689)
  t209 = (v7612 >> 0x22)
  t210 = zext<?>(v7705)
  t211 = zext<?>(v7721)
  t212 = (v7656 & v7689)
  t213 = zext<?>(v7745)
  t214 = zext<?>(v7769)
  t215 = (v7770 << 0x23)
  t216 = (v7778 | v7730)
  t217 = (v7811 - v7803)
  t218 = (v7821 + v7813)
  t219 = (v7937 ^ v7935)
  t220 = (v7939 * v7935)
  t221 = (v7950 >> 0x3c)
  t222 = (v7959 >> 0x20)
  t223 = (v7961 >> (zext<64>(extract<7:0>(v7952)) & 0x3f))
  t224 = (v7968 ^ v7946)
  t225 = (v7975 * v7935)
  t226 = (v7982 ^ v6289)
  t227 = concat(extract<63:8>(v7952), ((v5771 == 1) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v7952), (((v5771 == 1) ? 0x1 : 0x0) & ((v5758 == 1) ? 0x1 : 0x0)))
  t229 = concat(extract<63:8>(v8015), (extract<7:0>(v5600) ^ 0x1))
  t230 = zext<?>(v8025)
  t231 = zext<?>(v8040)
  t232 = zext<?>(v8050)
  t233 = (v8051 | v8026)
  t234 = concat(0x0, (((v5665 == 1) ? 0x1 : 0x0) & ((v5698 == 1) ? 0x1 : 0x0)))
  t235 = zext<?>(v8086)
  t236 = zext<?>(v8096)
  t237 = (v8097 | v8058)
  t238 = (v8113 * v8111)
  t239 = (v8121 + v8117)
  t240 = (v8117 - v8131)
  t241 = (v8145 + v8135)
  t242 = (v8175 + v8167)
  t243 = (v8167 + v7993)
  t244 = (v8199 + v8191)
  t245 = (v8211 ^ v8209)
  t246 = (v8213 * v8209)
  t247 = (v8224 >> 0x3c)
  t248 = (v8233 >> 0x20)
  t249 = (v8235 >> (zext<64>(extract<7:0>(v8226)) & 0x3f))
  t250 = (v8242 ^ v8220)
  t251 = (v8249 * v8209)
  t252 = (v8256 ^ v6575)
  t253 = (v8260 + v8167)
  t254 = (v8289 + v8281)
  t255 = (v8327 + v8319)
  t256 = (v8341 * v8115)
  t257 = (v8349 + v7054)
  t258 = (v8366 + v8131)
  t259 = (v8406 + v8398)
  t260 = zext<?>(v8655)
  t261 = zext<?>(v8663)
  t262 = (v8678 - v8676)
  t263 = (v8353 * v8653)
  t264 = (v8744 * v8729)
  t265 = (v8746 + v8653)
  t266 = zext<?>(v8760)
  t267 = zext<?>(v8763)
  t268 = zext<?>(v8771)
  t269 = (v8786 >> 0x1a)
  t270 = zext<?>(v8797)
  t271 = zext<?>(v8800)
  t272 = zext<?>(v8817)
  t273 = zext<?>(v8820)
  t274 = concat(0x0, (((~(v8854) & ~(v8858)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v8872)
  t276 = zext<?>(v8888)
  t277 = zext<?>(v8897)
  t278 = (v8889 << 0x1a)
  t279 = (v8788 >> 0x34)
  t280 = zext<?>(v8946)
  t281 = concat(0x0, (((~(v9035) & ~(v9039)) == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v9084)
  t283 = zext<?>(v9093)
  t284 = concat(0x0, ((v9114 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v9118)
  t286 = zext<?>(v9126)
  t287 = zext<?>(v9134)
  t288 = zext<?>(v9145)
  t289 = zext<?>(v9162)
  t290 = (v9171 & v8912)
  t291 = (v9163 << 0x34)
  t292 = (v9173 | v9180)
  t293 = (v9194 * v8729)
  t294 = (v9200 - v5134)
  t295 = (v9202 + v9187)
  t296 = (v8750 + v9220)
  t297 = (v9196 - v9220)
  t298 = zext<?>(v9263)
  t299 = (v9266 * v9264)
  t300 = (v9272 * v9264)
  t301 = (v9278 * v9268)
  t302 = (v9280 + v9274)
  t303 = (v9301 * v9303)
  t304 = (v9305 + v9284)
  t305 = (v9284 - v9317)
  t306 = (v9329 + v9321)
  t307 = (v9321 + v9303)
  t308 = zext<?>(v9349)
  t309 = zext<?>(v9352)
  t310 = concat(extract<63:8>(v9353), (extract<7:0>(v9352) << 0x7))
  t311 = concat(0x0, (0x2 | (extract<7:0>(v9352) << 0x7)))
  t312 = zext<?>(v9395)
  t313 = (v9367 - v9398)
  t314 = (v9429 + v9398)
  t315 = (v9452 - v9187)
  t316 = (v9487 * v9264)
  t317 = (v9493 * v9268)
  t318 = (v9495 + v9489)
  t319 = (v9317 + v9499)
  t320 = zext<?>(v9643)
  t321 = concat(extract<63:8>(v9644), (((v5729 == 1) ? 0x1 : 0x0) & v8047))
  t322 = concat(extract<63:8>(v9653), (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047)))
  t323 = zext<?>(v9662)
  t324 = concat(extract<63:8>(v9665), (v8085 & ((v5629 == 1) ? 0x1 : 0x0)))
  t325 = concat(extract<63:8>(v9665), ((v8085 & ((v5629 == 1) ? 0x1 : 0x0)) | (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047))))
  t326 = concat(extract<63:16>(v9665), (zext<?>(((v8085 & ((v5629 == 1) ? 0x1 : 0x0)) | (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047)))) * 0x4e))
  t327 = zext<?>(v9717)
  t328 = concat(extract<63:8>(v9718), (extract<7:0>((zext<?>(((v8085 & ((v5629 == 1) ? 0x1 : 0x0)) | (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047)))) * 0x4e)) + 0x55))
  t329 = concat(extract<63:8>(v9713), 0xdd)
  t330 = concat(extract<63:8>(v9713), (0xdd - (extract<7:0>((zext<?>(((v8085 & ((v5629 == 1) ? 0x1 : 0x0)) | (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047)))) * 0x4e)) + 0x55)))
  t331 = concat(extract<63:16>(v9665), 0x0)
  t332 = concat(0x6b993d, (0xa9 - (extract<7:0>((zext<?>(((v8085 & ((v5629 == 1) ? 0x1 : 0x0)) | (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047)))) * 0x4e)) + 0x55)))
  t333 = zext<?>(v9781)
  t334 = zext<?>(v9792)
  t335 = concat(0x0, ((v6299 == 1) ? 0x1 : 0x0))
  t336 = concat(extract<63:8>(v9793), (((v6508 == 1) ? 0x1 : 0x0) & ((v6299 == 1) ? 0x1 : 0x0)))
  t337 = concat(extract<63:8>(v9793), 0x0)
  t338 = concat(extract<63:8>(v9795), (((v6508 == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)))
  t339 = concat(extract<63:8>(v9795), 0xb4)
  t340 = concat(extract<63:8>(v9795), (0xb4 - extract<7:0>((v9720 + v9749))))
  t341 = concat(extract<63:16>(v9795), 0x0)
  t342 = concat(extract<63:8>(v9782), extract<7:0>((v9720 + v9749)))
  t343 = concat(0x6b993d, ((0xa9 - (extract<7:0>((zext<?>(((v8085 & ((v5629 == 1) ? 0x1 : 0x0)) | (v8024 | (((v5729 == 1) ? 0x1 : 0x0) & v8047)))) * 0x4e)) + 0x55)) + 0xf0))
  t344 = zext<?>(v9876)
  t345 = concat(extract<63:16>(v9877), 0x0)
  t346 = concat(extract<63:8>(v9881), extract<7:0>((v9720 + v9749)))
  t347 = concat(extract<63:8>(v9782), ((v5698 == 1) ? 0x1 : 0x0))
  t348 = concat(extract<63:8>(v9782), (((v5698 == 1) ? 0x1 : 0x0) & ((v5629 == 1) ? 0x1 : 0x0)))
  t349 = zext<?>(v9903)
  t350 = zext<?>(v9908)
  t351 = (v9909 | v8058)
  t352 = (v9916 * v9937)
  t353 = concat(extract<63:8>(v9904), 0x0)
  t354 = (v9945 + v9923)
  t355 = (v10000 - v9992)
  t356 = (v10027 - v10023)
  t357 = (v10049 - v10025)
  t358 = (v10146 >> 0x30)
  t359 = (v10132 >> 0x20)
  t360 = concat(extract<63:8>(v10025), 0xe1)
  t361 = concat(extract<63:8>(v10025), 0xbb)
  t362 = (v10318 + v7986)
  t363 = (v10402 * v10410)
  t364 = (v10410 * v10416)
  t365 = (v10422 + v10418)
  t366 = (v10418 - v10432)
  t367 = (v10444 + v10436)
  t368 = (v10466 + v10458)
  t369 = (v10488 + v10480)
  t370 = (v10510 + v10502)
  t371 = (v10532 + v10524)
  t372 = (v10412 + v10211)
  t373 = (v10546 + v10432)
  t374 = (v10602 + v10594)
  t375 = (v10604 + v8422)
  t376 = (v10786 * v10784)
  t377 = (v10792 >> 0x20)
  t378 = (v10801 >> 0x3c)
  t379 = (v10794 >> (zext<64>(extract<7:0>(v10803)) & 0x3f))
  t380 = (v10810 ^ v10788)
  t381 = (v10819 * v10784)
  t382 = (v10826 ^ v10780)
  t383 = (v10851 * v10830)
  t384 = -(v10853)
  t385 = (v10869 * v10830)
  t386 = (v10875 ^ v10780)
  t387 = (v10877 ^ v10871)
  t388 = (v10891 * v10830)
  t389 = (v10897 - v10893)
  t390 = extract<63:56>(v2048)
  t391 = extract<55:48>(v2048)
  t392 = extract<47:40>(v2048)
  t393 = extract<39:32>(v2048)
  t394 = extract<31:24>(v2048)
  t395 = extract<23:16>(v2048)
  t396 = extract<15:8>(v2048)
  t397 = extract<63:56>(v2050)
  t398 = extract<55:48>(v2050)
  t399 = extract<47:40>(v2050)
  t400 = extract<39:32>(v2050)
  t401 = extract<31:24>(v2050)
  t402 = extract<23:16>(v2050)
  t403 = extract<15:8>(v2050)
  t404 = extract<63:56>(v2054)
  t405 = extract<55:48>(v2054)
  t406 = extract<47:40>(v2054)
  t407 = extract<39:32>(v2054)
  t408 = extract<31:24>(v2054)
  t409 = extract<23:16>(v2054)
  t410 = extract<15:8>(v2054)
  t411 = extract<63:56>(v2058)
  t412 = extract<55:48>(v2058)
  t413 = extract<47:40>(v2058)
  t414 = extract<39:32>(v2058)
  t415 = extract<31:24>(v2058)
  t416 = extract<23:16>(v2058)
  t417 = extract<15:8>(v2058)
  t418 = extract<63:56>(v2056)
  t419 = extract<55:48>(v2056)
  t420 = extract<47:40>(v2056)
  t421 = extract<39:32>(v2056)
  t422 = extract<31:24>(v2056)
  t423 = extract<23:16>(v2056)
  t424 = extract<15:8>(v2056)
  t425 = extract<63:56>(v2051)
  t426 = extract<55:48>(v2051)
  t427 = extract<47:40>(v2051)
  t428 = extract<39:32>(v2051)
  t429 = extract<31:24>(v2051)
  t430 = extract<23:16>(v2051)
  t431 = extract<15:8>(v2051)
  t432 = extract<63:56>(v2053)
  t433 = extract<55:48>(v2053)
  t434 = extract<47:40>(v2053)
  t435 = extract<39:32>(v2053)
  t436 = extract<31:24>(v2053)
  t437 = extract<23:16>(v2053)
  t438 = extract<15:8>(v2053)
  t439 = extract<63:56>(v2055)
  t440 = extract<55:48>(v2055)
  t441 = extract<47:40>(v2055)
  t442 = extract<39:32>(v2055)
  t443 = extract<31:24>(v2055)
  t444 = extract<23:16>(v2055)
  t445 = extract<15:8>(v2055)
  t446 = extract<63:56>(v2057)
  t447 = extract<55:48>(v2057)
  t448 = extract<47:40>(v2057)
  t449 = extract<39:32>(v2057)
  t450 = extract<31:24>(v2057)
  t451 = extract<23:16>(v2057)
  t452 = extract<15:8>(v2057)
  t453 = extract<63:56>(v2403)
  t454 = extract<55:48>(v2403)
  t455 = extract<47:40>(v2403)
  t456 = extract<39:32>(v2403)
  t457 = extract<31:24>(v2403)
  t458 = extract<23:16>(v2403)
  t459 = extract<15:8>(v2403)
  t460 = extract<63:56>(v2059)
  t461 = extract<55:48>(v2059)
  t462 = extract<47:40>(v2059)
  t463 = extract<39:32>(v2059)
  t464 = extract<31:24>(v2059)
  t465 = extract<23:16>(v2059)
  t466 = extract<15:8>(v2059)
  t467 = extract<63:56>(v2049)
  t468 = extract<55:48>(v2049)
  t469 = extract<47:40>(v2049)
  t470 = extract<39:32>(v2049)
  t471 = extract<31:24>(v2049)
  t472 = extract<23:16>(v2049)
  t473 = extract<15:8>(v2049)
  t474 = extract<63:56>(v2818)
  t475 = extract<55:48>(v2818)
  t476 = extract<47:40>(v2818)
  t477 = extract<39:32>(v2818)
  t478 = extract<31:24>(v2818)
  t479 = extract<23:16>(v2818)
  t480 = extract<15:8>(v2818)
  t481 = extract<63:56>(v2831)
  t482 = extract<55:48>(v2831)
  t483 = extract<47:40>(v2831)
  t484 = extract<39:32>(v2831)
  t485 = extract<31:24>(v2831)
  t486 = extract<23:16>(v2831)
  t487 = extract<15:8>(v2831)
  t488 = extract<63:56>(v2952)
  t489 = extract<55:48>(v2952)
  t490 = extract<47:40>(v2952)
  t491 = extract<39:32>(v2952)
  t492 = extract<31:24>(v2952)
  t493 = extract<23:16>(v2952)
  t494 = extract<15:8>(v2952)
  t495 = extract<63:56>(v2965)
  t496 = extract<55:48>(v2965)
  t497 = extract<47:40>(v2965)
  t498 = extract<39:32>(v2965)
  t499 = extract<31:24>(v2965)
  t500 = extract<23:16>(v2965)
  t501 = extract<15:8>(v2965)
  t502 = extract<63:56>(v2978)
  t503 = extract<55:48>(v2978)
  t504 = extract<47:40>(v2978)
  t505 = extract<39:32>(v2978)
  t506 = extract<31:24>(v2978)
  t507 = extract<23:16>(v2978)
  t508 = extract<15:8>(v2978)
  t509 = extract<63:56>(v2991)
  t510 = extract<55:48>(v2991)
  t511 = extract<47:40>(v2991)
  t512 = extract<39:32>(v2991)
  t513 = extract<31:24>(v2991)
  t514 = extract<23:16>(v2991)
  t515 = extract<15:8>(v2991)
  t516 = extract<63:56>(v4440)
  t517 = extract<55:48>(v4440)
  t518 = extract<47:40>(v4440)
  t519 = extract<39:32>(v4440)
  t520 = extract<31:24>(v4440)
  t521 = extract<23:16>(v4440)
  t522 = extract<15:8>(v4440)
  t523 = extract<63:56>(v4477)
  t524 = extract<55:48>(v4477)
  t525 = extract<47:40>(v4477)
  t526 = extract<39:32>(v4477)
  t527 = extract<31:24>(v4477)
  t528 = extract<23:16>(v4477)
  t529 = extract<15:8>(v4477)
  t530 = (extract<31:0>(v4459) * 0xbcb7bebd)
  t531 = extract<63:56>(v4547)
  t532 = extract<55:48>(v4547)
  t533 = extract<47:40>(v4547)
  t534 = extract<39:32>(v4547)
  t535 = extract<31:24>(v4547)
  t536 = extract<23:16>(v4547)
  t537 = extract<15:8>(v4547)
  t538 = extract<63:56>(v4582)
  t539 = extract<55:48>(v4582)
  t540 = extract<47:40>(v4582)
  t541 = extract<39:32>(v4582)
  t542 = extract<31:24>(v4582)
  t543 = extract<23:16>(v4582)
  t544 = extract<15:8>(v4582)
  t545 = extract<63:56>(v4617)
  t546 = extract<55:48>(v4617)
  t547 = extract<47:40>(v4617)
  t548 = extract<39:32>(v4617)
  t549 = extract<31:24>(v4617)
  t550 = extract<23:16>(v4617)
  t551 = extract<15:8>(v4617)
  t552 = extract<63:56>(v4652)
  t553 = extract<55:48>(v4652)
  t554 = extract<47:40>(v4652)
  t555 = extract<39:32>(v4652)
  t556 = extract<31:24>(v4652)
  t557 = extract<23:16>(v4652)
  t558 = extract<15:8>(v4652)
  t559 = extract<63:56>(v4687)
  t560 = extract<55:48>(v4687)
  t561 = extract<47:40>(v4687)
  t562 = extract<39:32>(v4687)
  t563 = extract<31:24>(v4687)
  t564 = extract<23:16>(v4687)
  t565 = extract<15:8>(v4687)
  t566 = extract<63:56>(v4880)
  t567 = extract<55:48>(v4880)
  t568 = extract<47:40>(v4880)
  t569 = extract<39:32>(v4880)
  t570 = extract<31:24>(v4880)
  t571 = extract<23:16>(v4880)
  t572 = extract<15:8>(v4880)
  t573 = extract<63:56>(v4982)
  t574 = extract<55:48>(v4982)
  t575 = extract<47:40>(v4982)
  t576 = extract<39:32>(v4982)
  t577 = extract<31:24>(v4982)
  t578 = extract<23:16>(v4982)
  t579 = extract<15:8>(v4982)
  t580 = extract<63:56>(v5083)
  t581 = extract<55:48>(v5083)
  t582 = extract<47:40>(v5083)
  t583 = extract<39:32>(v5083)
  t584 = extract<31:24>(v5083)
  t585 = extract<23:16>(v5083)
  t586 = extract<15:8>(v5083)
  t587 = extract<63:56>(v5134)
  t588 = extract<55:48>(v5134)
  t589 = extract<47:40>(v5134)
  t590 = extract<39:32>(v5134)
  t591 = extract<31:24>(v5134)
  t592 = extract<23:16>(v5134)
  t593 = extract<15:8>(v5134)
  t594 = extract<31:0>(v4582)
  t595 = (v5356 >> 0x1f)
  t596 = extract<31:24>(v5600)
  t597 = extract<23:16>(v5600)
  t598 = extract<15:8>(v5600)
  t599 = extract<63:56>(v5624)
  t600 = extract<55:48>(v5624)
  t601 = extract<47:40>(v5624)
  t602 = extract<39:32>(v5624)
  t603 = extract<31:24>(v5624)
  t604 = extract<23:16>(v5624)
  t605 = extract<15:8>(v5624)
  t606 = extract<31:0>(v5642)
  t607 = extract<63:56>(v5660)
  t608 = extract<55:48>(v5660)
  t609 = extract<47:40>(v5660)
  t610 = extract<39:32>(v5660)
  t611 = extract<31:24>(v5660)
  t612 = extract<23:16>(v5660)
  t613 = extract<15:8>(v5660)
  t614 = extract<63:56>(v5693)
  t615 = extract<55:48>(v5693)
  t616 = extract<47:40>(v5693)
  t617 = extract<39:32>(v5693)
  t618 = extract<31:24>(v5693)
  t619 = extract<23:16>(v5693)
  t620 = extract<15:8>(v5693)
  t621 = ((v5698 == 1) ? 0x1 : 0x0)
  t622 = extract<63:56>(v5724)
  t623 = extract<55:48>(v5724)
  t624 = extract<47:40>(v5724)
  t625 = extract<39:32>(v5724)
  t626 = extract<31:24>(v5724)
  t627 = extract<23:16>(v5724)
  t628 = extract<15:8>(v5724)
  t629 = ((v5729 == 1) ? 0x1 : 0x0)
  t630 = extract<31:0>(v5742)
  t631 = extract<63:56>(v5766)
  t632 = extract<55:48>(v5766)
  t633 = extract<47:40>(v5766)
  t634 = extract<39:32>(v5766)
  t635 = extract<31:24>(v5766)
  t636 = extract<23:16>(v5766)
  t637 = extract<15:8>(v5766)
  t638 = (v6282 - v6291)
  t639 = ((v6299 == 1) ? 0x1 : 0x0)
  t640 = extract<63:56>(v6124)
  t641 = extract<55:48>(v6124)
  t642 = extract<47:40>(v6124)
  t643 = extract<39:32>(v6124)
  t644 = extract<31:24>(v6124)
  t645 = extract<23:16>(v6124)
  t646 = extract<15:8>(v6124)
  t647 = extract<63:56>(v6289)
  t648 = extract<55:48>(v6289)
  t649 = extract<47:40>(v6289)
  t650 = extract<39:32>(v6289)
  t651 = extract<31:24>(v6289)
  t652 = extract<23:16>(v6289)
  t653 = extract<15:8>(v6289)
  t654 = (v6380 - v6387)
  t655 = (v6486 - v6493)
  t656 = extract<31:0>(v6510)
  t657 = ((v6508 == 1) ? 0x1 : 0x0)
  t658 = extract<63:56>(v6575)
  t659 = extract<55:48>(v6575)
  t660 = extract<47:40>(v6575)
  t661 = extract<39:32>(v6575)
  t662 = extract<31:24>(v6575)
  t663 = extract<23:16>(v6575)
  t664 = extract<15:8>(v6575)
  t665 = (extract<31:0>(v6964) & v5600)
  t666 = (extract<31:0>(v6997) & v6975)
  t667 = extract<63:56>(v7039)
  t668 = extract<55:48>(v7039)
  t669 = extract<47:40>(v7039)
  t670 = extract<39:32>(v7039)
  t671 = extract<31:24>(v7039)
  t672 = extract<23:16>(v7039)
  t673 = extract<15:8>(v7039)
  t674 = extract<63:56>(v7067)
  t675 = extract<55:48>(v7067)
  t676 = extract<47:40>(v7067)
  t677 = extract<39:32>(v7067)
  t678 = extract<31:24>(v7067)
  t679 = extract<23:16>(v7067)
  t680 = extract<15:8>(v7067)
  t681 = extract<63:56>(v7080)
  t682 = extract<55:48>(v7080)
  t683 = extract<47:40>(v7080)
  t684 = extract<39:32>(v7080)
  t685 = extract<31:24>(v7080)
  t686 = extract<23:16>(v7080)
  t687 = extract<15:8>(v7080)
  t688 = extract<63:56>(v7097)
  t689 = extract<55:48>(v7097)
  t690 = extract<47:40>(v7097)
  t691 = extract<39:32>(v7097)
  t692 = extract<31:24>(v7097)
  t693 = extract<23:16>(v7097)
  t694 = extract<15:8>(v7097)
  t695 = extract<63:56>(v7110)
  t696 = extract<55:48>(v7110)
  t697 = extract<47:40>(v7110)
  t698 = extract<39:32>(v7110)
  t699 = extract<31:24>(v7110)
  t700 = extract<23:16>(v7110)
  t701 = extract<15:8>(v7110)
  t702 = extract<63:56>(v7123)
  t703 = extract<55:48>(v7123)
  t704 = extract<47:40>(v7123)
  t705 = extract<39:32>(v7123)
  t706 = extract<31:24>(v7123)
  t707 = extract<23:16>(v7123)
  t708 = extract<15:8>(v7123)
  t709 = extract<63:56>(v7136)
  t710 = extract<55:48>(v7136)
  t711 = extract<47:40>(v7136)
  t712 = extract<39:32>(v7136)
  t713 = extract<31:24>(v7136)
  t714 = extract<23:16>(v7136)
  t715 = extract<15:8>(v7136)
  t716 = (extract<31:0>(v7480) * 0x1c2cd)
  t717 = (v7498 + extract<95:64>((zext<?>(v7489) * 0xe2ed9a0000000000)))
  t718 = extract<31:0>(v7514)
  t719 = (v7523 << 0x12)
  t720 = (v7526 - extract<31:0>(v7514))
  t721 = (extract<95:64>((zext<?>(v7516) * 0x9178fee166f176cd)) + v7534)
  t722 = ((v7550 + v7503) + zext<?>(v7614))
  t723 = (v7620 << 0x1d)
  t724 = (extract<31:0>(v7674) | v7664)
  t725 = (extract<31:0>(v7698) & 0x3ded731)
  t726 = (v7691 - v7650)
  t727 = (v7681 + zext<?>(v7715))
  t728 = (v7691 - v7730)
  t729 = (v7721 - (v7705 + zext<?>(v7739)))
  t730 = (v7745 + 0x1ef6b98)
  t731 = extract<63:56>(v7785)
  t732 = extract<55:48>(v7785)
  t733 = extract<47:40>(v7785)
  t734 = extract<39:32>(v7785)
  t735 = extract<31:24>(v7785)
  t736 = extract<23:16>(v7785)
  t737 = extract<15:8>(v7785)
  t738 = extract<63:56>(v7986)
  t739 = extract<55:48>(v7986)
  t740 = extract<47:40>(v7986)
  t741 = extract<39:32>(v7986)
  t742 = extract<31:24>(v7986)
  t743 = extract<23:16>(v7986)
  t744 = extract<15:8>(v7986)
  t745 = (extract<7:0>(v5600) ^ 0x1)
  t746 = zext<?>(v8024)
  t747 = extract<63:56>(v8026)
  t748 = extract<55:48>(v8026)
  t749 = extract<47:40>(v8026)
  t750 = extract<39:32>(v8026)
  t751 = extract<31:24>(v8025)
  t752 = extract<23:16>(v8025)
  t753 = extract<15:8>(v8025)
  t754 = (((v5771 == 1) ? 0x1 : 0x0) & ((v5758 == 1) ? 0x1 : 0x0))
  t755 = zext<?>(v8039)
  t756 = extract<31:24>(v8040)
  t757 = extract<23:16>(v8040)
  t758 = extract<15:8>(v8040)
  t759 = (v8040 & extract<31:0>(v5742))
  t760 = extract<63:56>(v8058)
  t761 = extract<55:48>(v8058)
  t762 = extract<47:40>(v8058)
  t763 = extract<39:32>(v8058)
  t764 = extract<31:24>(v8058)
  t765 = extract<23:16>(v8058)
  t766 = extract<15:8>(v8058)
  t767 = (((v5665 == 1) ? 0x1 : 0x0) & ((v5698 == 1) ? 0x1 : 0x0))
  t768 = zext<?>(v8085)
  t769 = extract<31:24>(v8086)
  t770 = extract<23:16>(v8086)
  t771 = extract<15:8>(v8086)
  t772 = (v8086 & extract<31:0>(v5642))
  t773 = extract<63:56>(v8115)
  t774 = extract<55:48>(v8115)
  t775 = extract<47:40>(v8115)
  t776 = extract<39:32>(v8115)
  t777 = extract<31:24>(v8115)
  t778 = extract<23:16>(v8115)
  t779 = extract<15:8>(v8115)
  t780 = extract<63:56>(v8422)
  t781 = extract<55:48>(v8422)
  t782 = extract<47:40>(v8422)
  t783 = extract<39:32>(v8422)
  t784 = extract<31:24>(v8422)
  t785 = extract<23:16>(v8422)
  t786 = extract<15:8>(v8422)
  t787 = extract<31:0>(v8653)
  t788 = extract<63:56>(v8710)
  t789 = extract<55:48>(v8710)
  t790 = extract<47:40>(v8710)
  t791 = extract<39:32>(v8710)
  t792 = extract<31:24>(v8710)
  t793 = extract<23:16>(v8710)
  t794 = extract<15:8>(v8710)
  t795 = extract<63:56>(v8729)
  t796 = extract<55:48>(v8729)
  t797 = extract<47:40>(v8729)
  t798 = extract<39:32>(v8729)
  t799 = extract<31:24>(v8729)
  t800 = extract<23:16>(v8729)
  t801 = extract<15:8>(v8729)
  t802 = (v8760 & 0x3ffffff)
  t803 = (v8663 & 0x3ffffff)
  t804 = extract<31:0>(v8790)
  t805 = (v8797 & 0x3ffffff)
  t806 = -(v8771)
  t807 = (v8817 & 0x3ffffff)
  t808 = -(extract<31:0>(v8860))
  t809 = (0x3ffffff & v8888)
  t810 = extract<31:0>(v8937)
  t811 = (v8897 - v8872)
  t812 = extract<63:56>(v9043)
  t813 = extract<55:48>(v9043)
  t814 = extract<47:40>(v9043)
  t815 = extract<39:32>(v9043)
  t816 = extract<31:24>(v9043)
  t817 = extract<23:16>(v9043)
  t818 = extract<15:8>(v9043)
  t819 = extract<63:56>(v9069)
  t820 = extract<55:48>(v9069)
  t821 = extract<47:40>(v9069)
  t822 = extract<39:32>(v9069)
  t823 = extract<31:24>(v9069)
  t824 = extract<23:16>(v9069)
  t825 = extract<15:8>(v9069)
  t826 = (v8820 + extract<31:0>(v8860))
  t827 = -(v9084)
  t828 = (v9093 & 0x3ffffff)
  t829 = (extract<31:0>(v9116) & extract<31:0>(v8860))
  t830 = (v9118 | extract<31:0>(v9082))
  t831 = (v9126 + v8946)
  t832 = (v9145 - v9134)
  t833 = extract<63:56>(v9244)
  t834 = extract<55:48>(v9244)
  t835 = extract<47:40>(v9244)
  t836 = extract<39:32>(v9244)
  t837 = extract<31:24>(v9244)
  t838 = extract<23:16>(v9244)
  t839 = extract<15:8>(v9244)
  t840 = extract<31:0>(v7110)
  t841 = extract<31:0>(v9339)
  t842 = (v9349 >> 0x1f)
  t843 = (0x2 | (extract<7:0>(v9352) << 0x7))
  t844 = zext<?>(v9394)
  t845 = extract<63:56>(v9433)
  t846 = extract<55:48>(v9433)
  t847 = extract<47:40>(v9433)
  t848 = extract<39:32>(v9433)
  t849 = extract<31:24>(v9433)
  t850 = extract<23:16>(v9433)
  t851 = extract<15:8>(v9433)
  t852 = extract<63:56>(v9468)
  t853 = extract<55:48>(v9468)
  t854 = extract<47:40>(v9468)
  t855 = extract<39:32>(v9468)
  t856 = extract<31:24>(v9468)
  t857 = extract<23:16>(v9468)
  t858 = extract<15:8>(v9468)
  t859 = extract<63:56>(v9541)
  t860 = extract<55:48>(v9541)
  t861 = extract<47:40>(v9541)
  t862 = extract<39:32>(v9541)
  t863 = extract<31:24>(v9541)
  t864 = extract<23:16>(v9541)
  t865 = extract<15:8>(v9541)
  t866 = extract<63:56>(v9560)
  t867 = extract<55:48>(v9560)
  t868 = extract<47:40>(v9560)
  t869 = extract<39:32>(v9560)
  t870 = extract<31:24>(v9560)
  t871 = extract<23:16>(v9560)
  t872 = extract<15:8>(v9560)
  t873 = extract<31:0>(v9713)
  t874 = extract<31:0>((v9720 + v9749))
  t875 = extract<31:0>(v9868)
  t876 = (((v5698 == 1) ? 0x1 : 0x0) & ((v5629 == 1) ? 0x1 : 0x0))
  t877 = zext<?>(v9902)
  t878 = (extract<31:0>(v9906) & v9903)
  t879 = extract<7:0>(v10148)
  t880 = extract<31:24>(v10132)
  t881 = extract<23:16>(v10132)
  t882 = extract<15:8>(v10132)
  t883 = extract<7:0>(v10132)
  t884 = extract<31:0>(v10132)
  t885 = extract<15:8>(v10166)
  t886 = extract<7:0>(v10166)
  t887 = extract<15:0>(v10166)
  t888 = extract<63:56>(v10326)
  t889 = extract<55:48>(v10326)
  t890 = extract<47:40>(v10326)
  t891 = extract<39:32>(v10326)
  t892 = extract<31:24>(v10326)
  t893 = extract<23:16>(v10326)
  t894 = extract<15:8>(v10326)
  t895 = extract<63:56>(v10658)
  t896 = extract<55:48>(v10658)
  t897 = extract<47:40>(v10658)
  t898 = extract<39:32>(v10658)
  t899 = extract<31:24>(v10658)
  t900 = extract<23:16>(v10658)
  t901 = extract<15:8>(v10658)
  t902 = extract<63:56>(v10666)
  t903 = extract<55:48>(v10666)
  t904 = extract<47:40>(v10666)
  t905 = extract<39:32>(v10666)
  t906 = extract<31:24>(v10666)
  t907 = extract<23:16>(v10666)
  t908 = extract<15:8>(v10666)
  t909 = extract<63:56>(v10696)
  t910 = extract<55:48>(v10696)
  t911 = extract<47:40>(v10696)
  t912 = extract<39:32>(v10696)
  t913 = extract<31:24>(v10696)
  t914 = extract<23:16>(v10696)
  t915 = extract<15:8>(v10696)
  t916 = extract<7:0>(v10844)
  t917 = (0x2 * extract<7:0>(v10844))
  t918 = (0x3 * extract<7:0>(v10844))
  t919 = (0x4 * extract<7:0>(v10844))
  t920 = (0x5 * extract<7:0>(v10844))
  t921 = (0x6 * extract<7:0>(v10844))
  t922 = (0x7 * extract<7:0>(v10844))
  t923 = (0x8 * extract<7:0>(v10844))
  t924 = (0x9 * extract<7:0>(v10844))
  t925 = (0xa * extract<7:0>(v10844))
  t926 = (0xb * extract<7:0>(v10844))
  t927 = (0xc * extract<7:0>(v10844))
  t928 = (0xd * extract<7:0>(v10844))
  t929 = (0xe * extract<7:0>(v10844))
  t930 = (0xf * extract<7:0>(v10844))
  t931 = (0x10 * extract<7:0>(v10844))
  t932 = (0x11 * extract<7:0>(v10844))
  t933 = (0x12 * extract<7:0>(v10844))
  t934 = (0x13 * extract<7:0>(v10844))
  t935 = (0x14 * extract<7:0>(v10844))
  t936 = (0x15 * extract<7:0>(v10844))
  t937 = (0x16 * extract<7:0>(v10844))
  t938 = (0x17 * extract<7:0>(v10844))
  t939 = (0x18 * extract<7:0>(v10844))
  t940 = (0x19 * extract<7:0>(v10844))
  t941 = (0x1a * extract<7:0>(v10844))
  t942 = (0x1b * extract<7:0>(v10844))
  t943 = (0x1c * extract<7:0>(v10844))
  t944 = (0x1d * extract<7:0>(v10844))
  t945 = (0x1e * extract<7:0>(v10844))
  t946 = (0x1f * extract<7:0>(v10844))
  t947 = (0x20 * extract<7:0>(v10844))
  t948 = (0x21 * extract<7:0>(v10844))
  t949 = (0x22 * extract<7:0>(v10844))
  t950 = (0x23 * extract<7:0>(v10844))
  t951 = (0x24 * extract<7:0>(v10844))
  t952 = (0x25 * extract<7:0>(v10844))
  t953 = (0x26 * extract<7:0>(v10844))
  t954 = (0x27 * extract<7:0>(v10844))
  t955 = (0x28 * extract<7:0>(v10844))
  t956 = (0x29 * extract<7:0>(v10844))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b6bc4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141236882: mov rbp, rsp
    rbp = v2770;

    // 0x14123688c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14123689d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1412368a6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1412368b2: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1412368ba: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412368c9: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1412368f2: add rdx, qword ptr [r12 + 0x120]
    rdx = t1;

    // 0x141236901: mov rsi, rax
    rsi = v2897;

    // 0x141236904: sub rsi, rdx
    rsi = t2;

    // 0x141236911: add rdi, rsi
    rdi = t3;

    // 0x141236914: imul rdi, r14
    rdi = v2911;

    // 0x141236918: add rdi, rdx
    rdi = t4;

    // 0x141236935: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14123693d: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141236949: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141236955: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141236961: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14123698e: mov rsi, rax
    rsi = v3026;

    // 0x1412369a1: imul rdi, r14
    rdi = v3046;

    // 0x1412369b5: mov rdx, qword ptr [rsi + rdx]
    rdx = v2942;

    // 0x1412369ca: mov rsi, rax
    rsi = v3026;

    // 0x1412369dd: imul rdi, r14
    rdi = v3110;

    // 0x1412369f1: mov rdx, qword ptr [rsi + rdx]
    rdx = v2942;

    // 0x141236a06: mov rsi, rax
    rsi = v3026;

    // 0x141236a19: imul rdi, r14
    rdi = v3174;

    // 0x141236a2d: mov rdi, qword ptr [rsi + rdx]
    rdi = v2942;

    // 0x141236a3e: mov rdx, rax
    rdx = v3026;

    // 0x141236a51: imul rsi, r14
    rsi = v3227;

    // 0x141236a68: mov rdx, rax
    rdx = v3026;

    // 0x141236a7b: imul rsi, r14
    rsi = v3276;

    // 0x141236a96: mov rdx, rax
    rdx = v3026;

    // 0x141236aa9: imul rsi, r14
    rsi = v3336;

    // 0x141236ac4: mov rdx, rax
    rdx = v3026;

    // 0x141236ad7: imul rsi, r14
    rsi = v3396;

    // 0x141236af2: mov r15, r8
    r15 = v2859;

    // 0x141236b0c: imul rdx, r14
    rdx = v3467;

    // 0x141236b21: mov rdx, rdi
    rdx = v3204;

    // 0x141236b2b: mov rcx, rdi
    rcx = v3517;

    // 0x141236b32: mov rsi, rdi
    rsi = v3517;

    // 0x141236b46: mov rax, rdx
    rax = v3508;

    // 0x141236b49: mov r8, rdx
    r8 = v3508;

    // 0x141236b53: mov rcx, rax
    rcx = v3559;

    // 0x141236b5a: mov rdx, rax
    rdx = v3559;

    // 0x141236b8c: mov rdi, r8
    rdi = v3550;

    // 0x141236b96: mov rcx, rdi
    rcx = v3638;

    // 0x141236b9d: mov r9, rdi
    r9 = v3638;

    // 0x141236bc8: mov r9, r8
    r9 = v3550;

    // 0x141236bd6: mov rcx, r9
    rcx = v3716;

    // 0x141236bdd: mov r10, r9
    r10 = v3716;

    // 0x141236c11: mov r9, r8
    r9 = v3550;

    // 0x141236c1b: mov rcx, r9
    rcx = v3799;

    // 0x141236c22: mov r10, r9
    r10 = v3799;

    // 0x141236c29: shr r10, cl
    r10 = v3814;

    // 0x141236c5b: mov rdi, rbx
    rdi = v2950;

    // 0x141236c5e: xor rdi, rax
    rdi = v3876;

    // 0x141236c65: mov rcx, rdi
    rcx = v3887;

    // 0x141236c6c: mov rsi, rdi
    rsi = v3887;

    // 0x141236c83: mov r10, rbx
    r10 = v2950;

    // 0x141236c86: xor r10, r9
    r10 = v3923;

    // 0x141236c8d: mov rcx, r10
    rcx = v3934;

    // 0x141236c94: mov rdi, r10
    rdi = v3934;

    // 0x141236cb6: mov r9, rbx
    r9 = v2950;

    // 0x141236cb9: xor r9, r11
    r9 = v3985;

    // 0x141236cc0: mov rcx, r9
    rcx = v3996;

    // 0x141236cc7: mov r10, r9
    r10 = v3996;

    // 0x141236d05: sub rdx, r8
    rdx = v4070;

    // 0x141236d0f: imul rdx, r10
    rdx = v4080;

    // 0x141236d24: mov r11, rbx
    r11 = v2950;

    // 0x141236d27: xor r11, r9
    r11 = v4101;

    // 0x141236d2e: mov rcx, r11
    rcx = v4112;

    // 0x141236d35: mov r15, r11
    r15 = v4112;

    // 0x141236d65: mov r13, qword ptr [rcx + r13]
    r13 = v2942;

    // 0x141236d73: mov rax, qword ptr [rbp - 0x10]
    rax = v3296;

    // 0x141236d77: mov rax, qword ptr [rcx + rax]
    rax = v2942;

    // 0x141236d89: mov rax, qword ptr [rbp - 0x20]
    rax = v3356;

    // 0x141236d8d: mov r15, qword ptr [rcx + rax]
    r15 = v2942;

    // 0x141236d9b: mov rax, qword ptr [rbp - 8]
    rax = v3416;

    // 0x141236d9f: mov rax, qword ptr [rcx + rax]
    rax = v2942;

    // 0x141236db1: mov rax, qword ptr [rbp - 0x38]
    rax = v3487;

    // 0x141236db5: mov rax, qword ptr [rcx + rax]
    rax = v2942;

    // 0x141236dcf: mov rax, rbx
    rax = v2950;

    // 0x141236dd2: xor rax, r9
    rax = v4248;

    // 0x141236dd9: mov rcx, rax
    rcx = v4259;

    // 0x141236de0: mov r14, rax
    r14 = v4259;

    // 0x141236df7: sub r14, r8
    r14 = v4306;

    // 0x141236e0a: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x141236e0e: lea rcx, [r8 + r9]
    rcx = v4339;

    // 0x141236e26: add rsi, rax
    rsi = v4353;

    // 0x141236e29: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x141236e30: mov rax, rdi
    rax = v4288;

    // 0x141236e33: or rax, r10
    rax = v4063;

    // 0x141236e36: imul rdx, rax
    rdx = v4375;

    // 0x141236e46: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x141236e4a: sub rdx, r15
    rdx = t5;

    // 0x141236e4d: imul rdx, rax
    rdx = v4428;

    // 0x141236e51: add rdx, r15
    rdx = t6;

    // 0x141236e59: mov r8, qword ptr [rbp - 0x78]
    r8 = v2831;

    // 0x141236e5d: mov rdx, r8
    rdx = v4459;

    // 0x141236e60: mov r11, qword ptr [rbp - 0x30]
    r11 = v3550;

    // 0x141236e64: sub rdx, r11
    rdx = t7;

    // 0x141236e67: imul rdx, rax
    rdx = v4465;

    // 0x141236e6b: add rdx, r11
    rdx = t8;

    // 0x141236e76: imul edx, r8d, 0xbcb7bebd
    rdx = t9;

    // 0x141236e8b: sub r8, rdx
    r8 = t10;

    // 0x141236e8e: imul r8, r10
    r8 = v4507;

    // 0x141236e92: sub rbx, rdx
    rbx = t10;

    // 0x141236e95: add rdx, r8
    rdx = t11;

    // 0x141236e98: sub rbx, r8
    rbx = t12;

    // 0x141236e9f: add rbx, rdx
    rbx = v4527;

    // 0x141236eaa: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2952;

    // 0x141236eae: mov r8, qword ptr [rbp - 0x18]
    r8 = v4191;

    // 0x141236eb2: sub rdx, r8
    rdx = t13;

    // 0x141236eb5: imul rdx, rax
    rdx = v4570;

    // 0x141236eb9: add rdx, r8
    rdx = t14;

    // 0x141236ec4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2965;

    // 0x141236ec8: mov r8, qword ptr [rbp - 8]
    r8 = v4214;

    // 0x141236ecc: sub rdx, r8
    rdx = t15;

    // 0x141236ecf: imul rdx, rax
    rdx = v4605;

    // 0x141236ed3: add rdx, r8
    rdx = t16;

    // 0x141236ede: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2978;

    // 0x141236ee2: mov r8, qword ptr [rbp - 0x50]
    r8 = v3076;

    // 0x141236ee6: sub rdx, r8
    rdx = t17;

    // 0x141236ee9: imul rdx, rax
    rdx = v4640;

    // 0x141236eed: add rdx, r8
    rdx = t18;

    // 0x141236ef8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2991;

    // 0x141236eff: mov r8, qword ptr [rbp - 0x40]
    r8 = v3140;

    // 0x141236f03: sub rdx, r8
    rdx = t19;

    // 0x141236f06: imul rdx, rax
    rdx = v4675;

    // 0x141236f0a: add rdx, r8
    rdx = t20;

    // 0x141236f15: mov rdx, r9
    rdx = v4339;

    // 0x141236f18: mov r8, qword ptr [rbp - 0x10]
    r8 = v4231;

    // 0x141236f2c: imul rax, r10
    rax = v4720;

    // 0x141236f68: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2846;

    // 0x141236f87: imul rax, r10
    rax = v4812;

    // 0x141236f95: imul r10, rcx
    r10 = v4818;

    // 0x141236fad: add rax, rcx
    rax = v4838;

    // 0x141236fc7: pop rbp
    rbp = v2057;

    // 0x1411ecc5a: mov rbp, rsp
    rbp = v4885;

    // 0x1411ecc64: mov r10, qword ptr [r12 + 0x50]
    r10 = v4440;

    // 0x1411ecc69: mov r8, qword ptr [r12 + 0x198]
    r8 = v4732;

    // 0x1411ecc90: mov rsi, rdx
    rsi = v4937;

    // 0x1411eccb3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1411ecce2: or rcx, rsi
    rcx = v4939;

    // 0x1411ecce5: mov rdi, rcx
    rdi = v5031;

    // 0x1411eccef: add rax, rdx
    rax = t21;

    // 0x1411eccf9: sub rcx, rax
    rcx = t22;

    // 0x1411ecd06: add rdx, rcx
    rdx = t23;

    // 0x1411ecd0d: add rdx, rax
    rdx = v5051;

    // 0x1411ecd3a: mov rdi, r10
    rdi = v4907;

    // 0x1411ecd3d: mov r8, r10
    r8 = v4907;

    // 0x1411ecd40: xor r8, rdx
    r8 = t24;

    // 0x1411ecd43: imul r8, rdx
    r8 = t25;

    // 0x1411ecd47: mov rcx, r8
    rcx = v5145;

    // 0x1411ecd4a: shr rcx, 0x3c
    rcx = t26;

    // 0x1411ecd4e: mov rax, r8
    rax = v5145;

    // 0x1411ecd51: shr rax, 0x20
    rax = t27;

    // 0x1411ecd55: shr rax, cl
    rax = t28;

    // 0x1411ecd58: xor rax, r8
    rax = t29;

    // 0x1411ecd5b: imul rax, rdx
    rax = t30;

    // 0x1411ecd69: mov r8, r10
    r8 = v4907;

    // 0x1411ecd6c: xor r8, rdx
    r8 = t31;

    // 0x1411ecd6f: imul r8, rdx
    r8 = t32;

    // 0x1411ecd73: mov rcx, r8
    rcx = v5196;

    // 0x1411ecd76: shr rcx, 0x3c
    rcx = t33;

    // 0x1411ecd7a: mov r10, r8
    r10 = v5196;

    // 0x1411ecd7d: shr r10, 0x20
    r10 = t34;

    // 0x1411ecd81: shr r10, cl
    r10 = t35;

    // 0x1411ecd8e: mov rbx, rdi
    rbx = v5134;

    // 0x1411ecd95: xor rbx, r11
    rbx = t36;

    // 0x1411ecd98: imul rbx, r11
    rbx = t37;

    // 0x1411ecd9c: mov rcx, rbx
    rcx = v5247;

    // 0x1411ecd9f: shr rcx, 0x3c
    rcx = t38;

    // 0x1411ecda3: mov r9, rbx
    r9 = v5247;

    // 0x1411ecda6: shr r9, 0x20
    r9 = t39;

    // 0x1411ecdaa: shr r9, cl
    r9 = t40;

    // 0x1411ecdad: xor r10, r8
    r10 = t41;

    // 0x1411ecdb0: imul r10, rdx
    r10 = t42;

    // 0x1411ecdb4: xor r9, rbx
    r9 = t43;

    // 0x1411ecdb7: imul r9, r11
    r9 = t44;

    // 0x1411ecdc5: mov r8, rdi
    r8 = v5134;

    // 0x1411ecdc8: xor r8, rdx
    r8 = t45;

    // 0x1411ecdcb: imul r8, rdx
    r8 = t46;

    // 0x1411ecdcf: mov rcx, r8
    rcx = v5309;

    // 0x1411ecdd2: shr rcx, 0x3c
    rcx = t47;

    // 0x1411ecdd6: mov r11, r8
    r11 = v5309;

    // 0x1411ecdd9: shr r11, 0x20
    r11 = t48;

    // 0x1411ecddd: shr r11, cl
    r11 = t49;

    // 0x1411ecde0: xor r11, r8
    r11 = t50;

    // 0x1411ecde3: imul r11, rdx
    r11 = t51;

    // 0x1411ecde7: xor rax, r10
    rax = t52;

    // 0x1411ecdea: mov edx, dword ptr [r12 + 0xf8]
    rdx = t53;

    // 0x1411ecdfc: mov r14, rdx
    r14 = v5357;

    // 0x1411ecdff: xor r14, rbx
    r14 = t54;

    // 0x1411ece02: imul r14, rbx
    r14 = t55;

    // 0x1411ece06: mov rcx, r14
    rcx = v5370;

    // 0x1411ece09: shr rcx, 0x3c
    rcx = t56;

    // 0x1411ece0d: mov r8, r14
    r8 = v5370;

    // 0x1411ece10: shr r8, 0x20
    r8 = t57;

    // 0x1411ece14: shr r8, cl
    r8 = t58;

    // 0x1411ece17: xor r9, r10
    r9 = t59;

    // 0x1411ece1a: xor r11, r10
    r11 = t60;

    // 0x1411ece1d: xor r8, r14
    r8 = t61;

    // 0x1411ece20: imul r8, rbx
    r8 = t62;

    // 0x1411ece2e: mov r15, rdx
    r15 = v5357;

    // 0x1411ece31: xor r15, rbx
    r15 = t63;

    // 0x1411ece34: imul r15, rbx
    r15 = t64;

    // 0x1411ece38: mov rcx, r15
    rcx = v5435;

    // 0x1411ece3b: shr rcx, 0x3c
    rcx = t65;

    // 0x1411ece3f: mov r14, r15
    r14 = v5435;

    // 0x1411ece42: shr r14, 0x20
    r14 = t66;

    // 0x1411ece46: shr r14, cl
    r14 = t67;

    // 0x1411ece49: mov rsi, r12
    rsi = v2673;

    // 0x1411ece56: mov r13, rdx
    r13 = v5357;

    // 0x1411ece59: xor r13, r12
    r13 = t68;

    // 0x1411ece5c: imul r13, r12
    r13 = t69;

    // 0x1411ece60: mov rcx, r13
    rcx = v5477;

    // 0x1411ece63: shr rcx, 0x3c
    rcx = t70;

    // 0x1411ece67: mov r10, r13
    r10 = v5477;

    // 0x1411ece6a: shr r10, 0x20
    r10 = t71;

    // 0x1411ece6e: shr r10, cl
    r10 = t72;

    // 0x1411ece71: xor r14, r15
    r14 = t73;

    // 0x1411ece74: imul r14, rbx
    r14 = t74;

    // 0x1411ece78: xor r10, r13
    r10 = t75;

    // 0x1411ece7b: imul r10, r12
    r10 = t76;

    // 0x1411ece7f: mov edi, edx
    rdi = t53;

    // 0x1411ece8b: xor rdx, rbx
    rdx = t77;

    // 0x1411ece8e: imul rdx, rbx
    rdx = t78;

    // 0x1411ece92: mov rcx, rdx
    rcx = v5539;

    // 0x1411ece95: shr rcx, 0x3c
    rcx = t79;

    // 0x1411ece99: mov r15, rdx
    r15 = v5539;

    // 0x1411ece9c: shr r15, 0x20
    r15 = t80;

    // 0x1411ecea0: shr r15, cl
    r15 = t81;

    // 0x1411ecea3: xor r15, rdx
    r15 = t82;

    // 0x1411ecea6: imul r15, rbx
    r15 = t83;

    // 0x1411eceaa: xor r14, r8
    r14 = t84;

    // 0x1411ecead: xor r10, r8
    r10 = t85;

    // 0x1411eceb0: xor r15, r8
    r15 = t86;

    // 0x1411eceb3: shr edi, 0x1f
    rdi = t87;

    // 0x1411ecec5: xor rdx, r15
    rdx = t88;

    // 0x1411ececc: sete cl
    rcx = t89;

    // 0x1411ecede: xor rdx, r10
    rdx = t90;

    // 0x1411ecee5: sete cl
    rcx = t91;

    // 0x1411ecef9: xor rcx, r14
    rcx = t92;

    // 0x1411ecf10: xor rdx, r11
    rdx = t93;

    // 0x1411ecf17: sete cl
    rcx = t94;

    // 0x1411ecf27: xor r13, r9
    r13 = t95;

    // 0x1411ecf38: xor rcx, rax
    rcx = t96;

    // 0x1411ecf4d: mov rcx, qword ptr [rsi + 0x90]
    rcx = v2267;

    // 0x1411ecf5e: mov rdx, rcx
    rdx = v5799;

    // 0x1411ecf61: mov rdi, rcx
    rdi = v5799;

    // 0x1411ecf6b: mov rcx, rdx
    rcx = v5814;

    // 0x1411ecf72: mov r8, rdx
    r8 = v5814;

    // 0x1411ecf8d: mov rdx, rdi
    rdx = v5805;

    // 0x1411ecf97: mov rcx, rdx
    rcx = v5865;

    // 0x1411ecf9e: mov r9, rdx
    r9 = v5865;

    // 0x1411ecfaf: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4909;

    // 0x1411ecfb9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4969;

    // 0x1411ecfca: mov r11, r8
    r11 = v5850;

    // 0x1411ecfda: sete r10b
    r10 = t97;

    // 0x1411ecfec: mov rdx, rdi
    rdx = v5805;

    // 0x1411ecffd: mov rcx, rdx
    rcx = v5976;

    // 0x1411ed004: mov r9, rdx
    r9 = v5976;

    // 0x1411ed03e: mov rdx, rdi
    rdx = v5805;

    // 0x1411ed048: mov rcx, rdx
    rcx = v6061;

    // 0x1411ed04f: mov r9, rdx
    r9 = v6061;

    // 0x1411ed076: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v4547;

    // 0x1411ed087: mov rdx, rsi
    rdx = v6124;

    // 0x1411ed08a: xor rdx, rdi
    rdx = t98;

    // 0x1411ed08d: imul rdx, rdi
    rdx = t99;

    // 0x1411ed091: mov rcx, rdx
    rcx = v6137;

    // 0x1411ed094: shr rcx, 0x3c
    rcx = t100;

    // 0x1411ed098: mov r11, rdx
    r11 = v6137;

    // 0x1411ed09b: shr r11, 0x20
    r11 = t101;

    // 0x1411ed09f: shr r11, cl
    r11 = t102;

    // 0x1411ed0ac: mov rax, rsi
    rax = v6124;

    // 0x1411ed0af: xor rax, r9
    rax = t103;

    // 0x1411ed0b2: imul rax, r9
    rax = t104;

    // 0x1411ed0b6: mov rcx, rax
    rcx = v6177;

    // 0x1411ed0b9: shr rcx, 0x3c
    rcx = t105;

    // 0x1411ed0bd: mov r14, rax
    r14 = v6177;

    // 0x1411ed0c0: shr r14, 0x20
    r14 = t106;

    // 0x1411ed0c4: shr r14, cl
    r14 = t107;

    // 0x1411ed0c7: xor r11, rdx
    r11 = t108;

    // 0x1411ed0ca: imul r11, rdi
    r11 = t109;

    // 0x1411ed0ce: mov rcx, r11
    rcx = v6213;

    // 0x1411ed0d1: xor r14, rax
    r14 = t110;

    // 0x1411ed0d4: imul r14, r9
    r14 = t111;

    // 0x1411ed0f2: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4937;

    // 0x1411ed0fc: xor r14, rcx
    r14 = t112;

    // 0x1411ed0ff: mov rdi, rcx
    rdi = v6217;

    // 0x1411ed10f: sete bl
    rbx = t113;

    // 0x1411ed11f: mov r8, rsi
    r8 = v6124;

    // 0x1411ed129: xor rsi, rax
    rsi = t114;

    // 0x1411ed12c: imul rsi, rax
    rsi = t115;

    // 0x1411ed130: mov rcx, rsi
    rcx = v6329;

    // 0x1411ed133: shr rcx, 0x3c
    rcx = t116;

    // 0x1411ed137: mov r9, rsi
    r9 = v6329;

    // 0x1411ed13a: shr r9, 0x20
    r9 = t117;

    // 0x1411ed13e: shr r9, cl
    r9 = t118;

    // 0x1411ed141: xor r9, rsi
    r9 = t119;

    // 0x1411ed144: imul r9, rax
    r9 = t120;

    // 0x1411ed14c: xor r9, rdi
    r9 = t121;

    // 0x1411ed15e: sete cl
    rcx = t122;

    // 0x1411ed161: mov r10, rcx
    r10 = v6404;

    // 0x1411ed175: mov rsi, r8
    rsi = v6309;

    // 0x1411ed178: xor rsi, rax
    rsi = t123;

    // 0x1411ed17b: imul rsi, rax
    rsi = t124;

    // 0x1411ed17f: mov rcx, rsi
    rcx = v6430;

    // 0x1411ed182: shr rcx, 0x3c
    rcx = t125;

    // 0x1411ed186: mov r9, rsi
    r9 = v6430;

    // 0x1411ed189: shr r9, 0x20
    r9 = t126;

    // 0x1411ed18d: shr r9, cl
    r9 = t127;

    // 0x1411ed190: xor r9, rsi
    r9 = t128;

    // 0x1411ed193: imul r9, rax
    r9 = t129;

    // 0x1411ed197: and bl, r10b
    rbx = t130;

    // 0x1411ed19c: mov r10, rdx
    r10 = v6273;

    // 0x1411ed19f: xor r9, rdi
    r9 = t131;

    // 0x1411ed1b1: sete al
    rax = t132;

    // 0x1411ed1b4: mov r9d, eax
    r9 = t133;

    // 0x1411ed1c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5134;

    // 0x1411ed1cb: mov r14, rdx
    r14 = v6524;

    // 0x1411ed1ce: xor r14, rsi
    r14 = t134;

    // 0x1411ed1d1: imul r14, rsi
    r14 = t135;

    // 0x1411ed1d5: mov rcx, r14
    rcx = v6535;

    // 0x1411ed1d8: shr rcx, 0x3c
    rcx = t136;

    // 0x1411ed1dc: mov rax, r14
    rax = v6535;

    // 0x1411ed1df: shr rax, 0x20
    rax = t137;

    // 0x1411ed1e3: shr rax, cl
    rax = t138;

    // 0x1411ed1e6: xor rax, r14
    rax = t139;

    // 0x1411ed1e9: imul rax, rsi
    rax = t140;

    // 0x1411ed1ed: mov rdi, rax
    rdi = v6571;

    // 0x1411ed1fa: mov rax, rdx
    rax = v6524;

    // 0x1411ed1fd: xor rax, rsi
    rax = t141;

    // 0x1411ed200: imul rax, rsi
    rax = t142;

    // 0x1411ed204: mov rcx, rax
    rcx = v6588;

    // 0x1411ed207: shr rcx, 0x3c
    rcx = t143;

    // 0x1411ed20b: mov r14, rax
    r14 = v6588;

    // 0x1411ed20e: shr r14, 0x20
    r14 = t144;

    // 0x1411ed212: shr r14, cl
    r14 = t145;

    // 0x1411ed215: xor r14, rax
    r14 = t146;

    // 0x1411ed218: imul r14, rsi
    r14 = t147;

    // 0x1411ed21c: xor r14, rdi
    r14 = t148;

    // 0x1411ed229: mov rax, rdx
    rax = v6524;

    // 0x1411ed22c: xor rax, r8
    rax = t149;

    // 0x1411ed22f: imul rax, r8
    rax = t150;

    // 0x1411ed233: mov rcx, rax
    rcx = v6646;

    // 0x1411ed236: shr rcx, 0x3c
    rcx = t151;

    // 0x1411ed23a: mov rsi, rax
    rsi = v6646;

    // 0x1411ed23d: shr rsi, 0x20
    rsi = t152;

    // 0x1411ed241: shr rsi, cl
    rsi = t153;

    // 0x1411ed24e: xor rcx, r14
    rcx = t154;

    // 0x1411ed251: xor rsi, rax
    rsi = t155;

    // 0x1411ed254: imul rsi, r8
    rsi = t156;

    // 0x1411ed258: xor rsi, rdi
    rsi = t157;

    // 0x1411ed269: xor r14, rsi
    r14 = t158;

    // 0x1411ed26c: or r14, rcx
    r14 = t159;

    // 0x1411ed279: xor rdx, rax
    rdx = t160;

    // 0x1411ed27c: imul rdx, rax
    rdx = t161;

    // 0x1411ed280: mov rcx, rdx
    rcx = v6738;

    // 0x1411ed283: shr rcx, 0x3c
    rcx = t162;

    // 0x1411ed287: mov rsi, rdx
    rsi = v6738;

    // 0x1411ed28a: shr rsi, 0x20
    rsi = t163;

    // 0x1411ed28e: shr rsi, cl
    rsi = t164;

    // 0x1411ed291: xor rsi, rdx
    rsi = t165;

    // 0x1411ed294: imul rsi, rax
    rsi = t166;

    // 0x1411ed298: xor rsi, rdi
    rsi = t167;

    // 0x1411ed2a5: xor rax, rsi
    rax = t168;

    // 0x1411ed2ae: mov r8, rcx
    r8 = v6796;

    // 0x1411ed2b8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5119;

    // 0x1411ed2c6: or rax, r14
    rax = t169;

    // 0x1411ed2c9: sete sil
    rsi = t170;

    // 0x1411ed2cd: or r13, qword ptr [rbp - 0x10]
    r13 = t171;

    // 0x1411ed2da: mov rbx, rdx
    rbx = v6816;

    // 0x1411ed2e7: or r8, rax
    r8 = v6870;

    // 0x1411ed2f6: mov rcx, rax
    rcx = v6901;

    // 0x1411ed2f9: or rcx, qword ptr [rbp - 0x60]
    rcx = v6253;

    // 0x1411ed2fd: or rcx, r8
    rcx = v6883;

    // 0x1411ed300: or rcx, rsi
    rcx = v6850;

    // 0x1411ed303: mov rdx, rcx
    rdx = v6930;

    // 0x1411ed30f: or r13, qword ptr [rbp - 0x48]
    r13 = t172;

    // 0x1411ed313: setne al
    rax = t173;

    // 0x1411ed316: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5693;

    // 0x1411ed31a: or rsi, qword ptr [rbp - 0x28]
    rsi = t174;

    // 0x1411ed31e: and eax, dword ptr [rbp - 0x18]
    rax = t175;

    // 0x1411ed323: or rsi, qword ptr [rbp - 0x20]
    rsi = t176;

    // 0x1411ed327: setne cl
    rcx = t177;

    // 0x1411ed32a: and ecx, eax
    rcx = t178;

    // 0x1411ed32c: or rcx, qword ptr [rbp - 0x68]
    rcx = t179;

    // 0x1411ed330: or rcx, rdx
    rcx = v7007;

    // 0x1411ed33d: imul rax, rcx
    rax = t180;

    // 0x1411ed34b: add rdx, rax
    rdx = t181;

    // 0x1411ed34e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5464;

    // 0x1411ed355: imul rdx, qword ptr [rcx + 0x100]
    rdx = t182;

    // 0x1411ed364: mov rax, qword ptr [rcx]
    rax = v4365;

    // 0x1411ed36b: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1411ed373: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1411ed37b: mov rax, qword ptr [rcx + 0xa8]
    rax = v2315;

    // 0x1411ed382: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x1411ed389: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1411ed397: mov rdx, qword ptr [rcx + 0x150]
    rdx = v4652;

    // 0x1411ed3a5: mov rdx, qword ptr [rcx + 0x158]
    rdx = v4687;

    // 0x1411ed3b0: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1411ed3c8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5083;

    // 0x1411ed3e4: mov r11, r12
    r11 = v5905;

    // 0x1411ed3f1: mov rdx, r12
    rdx = v7177;

    // 0x1411ed3f7: mov rcx, rdx
    rcx = v7181;

    // 0x1411ed40a: mov r9, qword ptr [rbp - 0x98]
    r9 = v5031;

    // 0x1411ed418: add rsi, rdi
    rsi = v7215;

    // 0x1411ed464: mov r9, r11
    r9 = v7168;

    // 0x1411ed467: mov r14, r8
    r14 = v7095;

    // 0x1411ed46a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4982;

    // 0x1411ed46e: sub rdi, r8
    rdi = t183;

    // 0x1411ed471: add rdi, rdx
    rdi = t184;

    // 0x1411ed474: sub rdi, r15
    rdi = t185;

    // 0x1411ed477: sub rdi, rcx
    rdi = v7323;

    // 0x1411ed484: add rdx, rdi
    rdx = t186;

    // 0x1411ed491: add r15, rcx
    r15 = v7349;

    // 0x1411ed494: mov r8, rbx
    r8 = v6868;

    // 0x1411ed49b: add r15, rdx
    r15 = v7368;

    // 0x1411ed4ce: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v7417;

    // 0x1411ed4ea: add r12, rdx
    r12 = v7442;

    // 0x1411ed4ed: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6124;

    // 0x1411ed4f4: mov rdi, r11
    rdi = v7476;

    // 0x1411ed4f7: shr rdi, 0x29
    rdi = t187;

    // 0x1411ed505: mov rax, rdi
    rax = v7480;

    // 0x1411ed508: mul rcx
    rax = t188;
    rdx = t189;

    // 0x1411ed50b: mov rcx, rax
    rcx = v7491;

    // 0x1411ed50e: imul edi, edi, 0x1c2cd
    rdi = t190;

    // 0x1411ed514: add edi, edx
    rdi = t191;

    // 0x1411ed520: mov rdx, r11
    rdx = v7476;

    // 0x1411ed523: and rax, r11
    rax = t192;

    // 0x1411ed526: mov ebx, edx
    rbx = t193;

    // 0x1411ed528: shl ebx, 0x12
    rbx = t194;

    // 0x1411ed52b: sub ebx, edx
    rbx = t195;

    // 0x1411ed537: mul rdx
    rax = t196;
    rdx = t197;

    // 0x1411ed53a: add edx, ebx
    rdx = t198;

    // 0x1411ed569: add rax, rcx
    rax = t199;

    // 0x1411ed56c: adc edx, edi
    rdx = t200;

    // 0x1411ed586: and rsi, rax
    rsi = t201;

    // 0x1411ed589: add rsi, rsi
    rsi = t202;

    // 0x1411ed596: lea rcx, [rax + rdi]
    rcx = t203;

    // 0x1411ed59a: mov r11, rcx
    r11 = v7652;

    // 0x1411ed59d: sub rcx, rsi
    rcx = t204;

    // 0x1411ed5a0: shl edx, 0x1d
    rdx = t205;

    // 0x1411ed5a3: mov rsi, rax
    rsi = v7612;

    // 0x1411ed5a6: shr rsi, 0x23
    rsi = t206;

    // 0x1411ed5aa: or esi, edx
    rsi = t207;

    // 0x1411ed5b6: and r11, rdx
    r11 = t208;

    // 0x1411ed5b9: shr rax, 0x22
    rax = t209;

    // 0x1411ed5bd: and eax, 0x3ded731
    rax = t210;

    // 0x1411ed5c5: adc esi, 0
    rsi = t211;

    // 0x1411ed5c8: and rcx, rdx
    rcx = t212;

    // 0x1411ed5ce: sbb esi, eax
    rsi = t213;

    // 0x1411ed5e2: add esi, 0x1ef6b98
    rsi = t214;

    // 0x1411ed5e8: shl rsi, 0x23
    rsi = t215;

    // 0x1411ed5ec: or rsi, rcx
    rsi = t216;

    // 0x1411ed5f9: mov rcx, rsi
    rcx = v7785;

    // 0x1411ed5fc: sub rcx, r13
    rcx = t217;

    // 0x1411ed609: add rax, rcx
    rax = t218;

    // 0x1411ed619: mov r8, rcx
    r8 = v7833;

    // 0x1411ed62a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5805;

    // 0x1411ed638: mov rcx, rsi
    rcx = v7858;

    // 0x1411ed63f: mov rdi, rsi
    rdi = v7858;

    // 0x1411ed649: add r8, rax
    r8 = v7841;

    // 0x1411ed672: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6124;

    // 0x1411ed679: xor rdx, rax
    rdx = t219;

    // 0x1411ed67c: imul rdx, rax
    rdx = t220;

    // 0x1411ed680: mov rcx, rdx
    rcx = v7946;

    // 0x1411ed683: shr rcx, 0x3c
    rcx = t221;

    // 0x1411ed687: mov rsi, rdx
    rsi = v7946;

    // 0x1411ed68a: shr rsi, 0x20
    rsi = t222;

    // 0x1411ed68e: shr rsi, cl
    rsi = t223;

    // 0x1411ed691: xor rsi, rdx
    rsi = t224;

    // 0x1411ed694: imul rsi, rax
    rsi = t225;

    // 0x1411ed698: xor rsi, qword ptr [rbp - 0x78]
    rsi = t226;

    // 0x1411ed69c: mov r8, rsi
    r8 = v7986;

    // 0x1411ed6a6: mov cl, byte ptr [rbp - 0x90]
    rcx = t227;

    // 0x1411ed6ac: and cl, byte ptr [rbp - 0x40]
    rcx = t228;

    // 0x1411ed6af: mov eax, dword ptr [rbp - 0x18]
    rax = t87;

    // 0x1411ed6b2: xor al, 1
    rax = t229;

    // 0x1411ed6b4: movzx eax, al
    rax = t230;

    // 0x1411ed6be: movzx ecx, cl
    rcx = t231;

    // 0x1411ed6c7: and ecx, dword ptr [rbp - 0x2c]
    rcx = t232;

    // 0x1411ed6ca: or rcx, rax
    rcx = t233;

    // 0x1411ed6d4: mov rax, qword ptr [rbp - 0x118]
    rax = v5678;

    // 0x1411ed6db: and al, byte ptr [rbp - 1]
    rax = t234;

    // 0x1411ed6de: movzx eax, al
    rax = t235;

    // 0x1411ed6e4: and eax, dword ptr [rbp - 0x30]
    rax = t236;

    // 0x1411ed6e7: or rax, rcx
    rax = t237;

    // 0x1411ed6f4: mov rsi, rax
    rsi = v8104;

    // 0x1411ed6f7: mov r14, rax
    r14 = v8104;

    // 0x1411ed6fa: imul rsi, rcx
    rsi = t238;

    // 0x1411ed708: add rax, rsi
    rax = t239;

    // 0x1411ed70b: imul rax, qword ptr [rbp - 0x68]
    rax = v8123;

    // 0x1411ed710: sub rsi, rax
    rsi = t240;

    // 0x1411ed720: add rdx, rsi
    rdx = t241;

    // 0x1411ed723: mov r15, qword ptr [rbp - 0x60]
    r15 = v6253;

    // 0x1411ed72b: sub rsi, rdx
    rsi = v8135;

    // 0x1411ed738: add rdi, rsi
    rdi = t242;

    // 0x1411ed740: lea rcx, [rsi + r8]
    rcx = t243;

    // 0x1411ed744: sub rcx, rdi
    rcx = v8189;

    // 0x1411ed751: add r8, rcx
    r8 = t244;

    // 0x1411ed75e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5134;

    // 0x1411ed762: xor rbx, r11
    rbx = t245;

    // 0x1411ed765: imul rbx, r11
    rbx = t246;

    // 0x1411ed769: mov rcx, rbx
    rcx = v8220;

    // 0x1411ed76c: shr rcx, 0x3c
    rcx = t247;

    // 0x1411ed770: mov r10, rbx
    r10 = v8220;

    // 0x1411ed773: shr r10, 0x20
    r10 = t248;

    // 0x1411ed777: shr r10, cl
    r10 = t249;

    // 0x1411ed77a: xor r10, rbx
    r10 = t250;

    // 0x1411ed77d: imul r10, r11
    r10 = t251;

    // 0x1411ed781: xor r10, qword ptr [rbp - 0x70]
    r10 = t252;

    // 0x1411ed78d: add r10, rsi
    r10 = t253;

    // 0x1411ed794: sub rsi, rcx
    rsi = v8167;

    // 0x1411ed7a1: add r9, rsi
    r9 = t254;

    // 0x1411ed7a4: sub r10, rdi
    r10 = v8271;

    // 0x1411ed7a7: sub r10, r8
    r10 = v8299;

    // 0x1411ed7b2: sub r10, r9
    r10 = v8307;

    // 0x1411ed7bf: add rsi, r10
    rsi = t255;

    // 0x1411ed7d5: imul rdi, r14
    rdi = t256;

    // 0x1411ed7d9: mov r13, r14
    r13 = v8115;

    // 0x1411ed7e0: add rdi, qword ptr [rbp - 0x50]
    rdi = t257;

    // 0x1411ed7e4: add rdi, rax
    rdi = t258;

    // 0x1411ed7e7: add rdi, rdx
    rdi = v8374;

    // 0x1411ed7ea: add rdi, rcx
    rdi = v8382;

    // 0x1411ed7ed: add rdi, r9
    rdi = v8390;

    // 0x1411ed7fa: add rax, rdi
    rax = t259;

    // 0x1411ed7fd: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6850;

    // 0x1411ed808: add rax, rsi
    rax = v8408;

    // 0x1411ed80f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4909;

    // 0x1411ed81e: mov rax, r12
    rax = v7631;

    // 0x1411ed828: mov r10, qword ptr [rbp - 0x20]
    r10 = v7067;

    // 0x1411ed82c: sub r10, rax
    r10 = v8473;

    // 0x1411ed839: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5018;

    // 0x1411ed840: or r8, rcx
    r8 = v8485;

    // 0x1411ed843: mov rcx, r8
    rcx = v8505;

    // 0x1411ed846: or rcx, r15
    rcx = v8161;

    // 0x1411ed84d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7123;

    // 0x1411ed851: sub rdx, rax
    rdx = v8525;

    // 0x1411ed854: add rax, rcx
    rax = v8521;

    // 0x1411ed857: sub rdx, rcx
    rdx = v8527;

    // 0x1411ed85a: sub r10, rcx
    r10 = v8475;

    // 0x1411ed85d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6901;

    // 0x1411ed865: add rax, rdx
    rax = v8561;

    // 0x1411ed868: sub r10, rdx
    r10 = v8551;

    // 0x1411ed86b: mov rcx, r8
    rcx = v8505;

    // 0x1411ed86e: or rcx, rdi
    rcx = v8559;

    // 0x1411ed871: or rcx, r15
    rcx = v8161;

    // 0x1411ed874: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6883;

    // 0x1411ed878: or rcx, rsi
    rcx = v8597;

    // 0x1411ed87b: mov r8, rcx
    r8 = v8599;

    // 0x1411ed87e: or rsi, r9
    rsi = v8416;

    // 0x1411ed885: mov rcx, r10
    rcx = v8573;

    // 0x1411ed88c: add rcx, rax
    rcx = v8565;

    // 0x1411ed896: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5134;

    // 0x1411ed89a: or eax, esi
    rax = t260;

    // 0x1411ed89c: lea ebx, [r12 + rsi]
    rbx = t261;

    // 0x1411ed8a0: mov ecx, ebx
    rcx = t261;

    // 0x1411ed8a4: mov rax, qword ptr [rbp - 0xe8]
    rax = v7110;

    // 0x1411ed8ab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7080;

    // 0x1411ed8af: sub rdi, rax
    rdi = t262;

    // 0x1411ed8b2: or r8, r9
    r8 = v8416;

    // 0x1411ed8c0: add rdi, rax
    rdi = v8676;

    // 0x1411ed8c7: imul r13, rsi
    r13 = t263;

    // 0x1411ed8dc: imul r15, r13
    r15 = t264;

    // 0x1411ed8e0: add r15, rsi
    r15 = t265;

    // 0x1411ed8e8: mov edi, esi
    rdi = t266;

    // 0x1411ed8ea: and edi, edx
    rdi = t267;

    // 0x1411ed8ec: and ecx, edx
    rcx = t268;

    // 0x1411ed8f0: mov rax, rsi
    rax = v8653;

    // 0x1411ed8f3: mov r8, rsi
    r8 = v8653;

    // 0x1411ed8f6: shr rax, 0x1a
    rax = t269;

    // 0x1411ed8fa: mov r11d, eax
    r11 = t270;

    // 0x1411ed8fd: and r11d, edx
    r11 = t271;

    // 0x1411ed900: mov r10, r12
    r10 = v7631;

    // 0x1411ed907: lea r9d, [r10 + rax]
    r9 = t272;

    // 0x1411ed90b: or eax, r10d
    rax = t273;

    // 0x1411ed91b: seta r14b
    r14 = t274;

    // 0x1411ed91f: add r9d, esi
    r9 = t272;

    // 0x1411ed922: mov edi, r9d
    rdi = t272;

    // 0x1411ed925: and edi, edx
    rdi = t275;

    // 0x1411ed92a: sub r9d, r14d
    r9 = t276;

    // 0x1411ed92d: and edx, r9d
    rdx = t277;

    // 0x1411ed930: shl r9, 0x1a
    r9 = t278;

    // 0x1411ed934: or rbx, r9
    rbx = v8905;

    // 0x1411ed942: shr r8, 0x34
    r8 = t279;

    // 0x1411ed949: or r9d, r8d
    r9 = t280;

    // 0x1411ed954: mov r11, qword ptr [rbp - 0x148]
    r11 = v7561;

    // 0x1411ed95b: mov r13, qword ptr [rbp - 0x140]
    r13 = v7588;

    // 0x1411ed962: mov r12, qword ptr [rbp - 0x138]
    r12 = v7887;

    // 0x1411ed989: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5464;

    // 0x1411ed990: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8422;

    // 0x1411ed998: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8632;

    // 0x1411ed9a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8710;

    // 0x1411ed9a8: seta cl
    rcx = t281;

    // 0x1411ed9ab: add eax, r14d
    rax = t282;

    // 0x1411ed9ae: neg eax
    rax = t283;

    // 0x1411ed9b7: sete dl
    rdx = t284;

    // 0x1411ed9ba: and edx, r14d
    rdx = t285;

    // 0x1411ed9bd: or edx, ecx
    rdx = t286;

    // 0x1411ed9bf: add edx, r9d
    rdx = t287;

    // 0x1411ed9c2: mov rax, qword ptr [rbp - 0x128]
    rax = v8919;

    // 0x1411ed9c9: add eax, r8d
    rax = t288;

    // 0x1411ed9cc: add eax, r11d
    rax = t288;

    // 0x1411ed9cf: sub eax, edx
    rax = t289;

    // 0x1411ed9db: and rdi, rbx
    rdi = t290;

    // 0x1411ed9de: shl rax, 0x34
    rax = t291;

    // 0x1411ed9e2: or rdi, rax
    rdi = t292;

    // 0x1411ed9ef: imul rax, qword ptr [rbp - 0x130]
    rax = t293;

    // 0x1411ed9f7: mov rcx, rax
    rcx = v9196;

    // 0x1411ed9fa: sub rcx, qword ptr [rbp - 0x58]
    rcx = t294;

    // 0x1411ed9fe: add rcx, rdi
    rcx = t295;

    // 0x1411eda01: mov r9, qword ptr [rbp - 0x68]
    r9 = v5911;

    // 0x1411eda05: imul rcx, r9
    rcx = v9210;

    // 0x1411eda09: add r15, rcx
    r15 = t296;

    // 0x1411eda0c: sub rax, rcx
    rax = t297;

    // 0x1411eda17: add rax, r15
    rax = v9224;

    // 0x1411eda1e: mov eax, dword ptr [rbp - 0xe8]
    rax = t298;

    // 0x1411eda24: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8115;

    // 0x1411eda28: imul rcx, rax
    rcx = t299;

    // 0x1411eda36: imul rsi, rax
    rsi = t300;

    // 0x1411eda44: imul rdx, rcx
    rdx = t301;

    // 0x1411eda48: add rdx, rsi
    rdx = t302;

    // 0x1411eda4b: mov r8, qword ptr [rbp - 0x60]
    r8 = v6253;

    // 0x1411eda4f: or r8, r9
    r8 = v9218;

    // 0x1411eda5c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6124;

    // 0x1411eda63: imul rsi, r9
    rsi = t303;

    // 0x1411eda67: add rsi, rdx
    rsi = t304;

    // 0x1411eda6a: imul rsi, r8
    rsi = v9309;

    // 0x1411eda6e: sub rdx, rsi
    rdx = t305;

    // 0x1411eda71: mov r11, qword ptr [rbp - 0x150]
    r11 = v7785;

    // 0x1411eda78: add r11, rdx
    r11 = t306;

    // 0x1411eda7b: mov r8, r9
    r8 = v9303;

    // 0x1411eda7e: add rdx, r9
    rdx = t307;

    // 0x1411eda81: mov ebx, r8d
    rbx = t308;

    // 0x1411eda84: shr ebx, 0x1f
    rbx = t309;

    // 0x1411eda87: shl bl, 7
    rbx = t310;

    // 0x1411eda8a: mov r10, qword ptr [rbp - 0x110]
    r10 = v5805;

    // 0x1411eda98: or r8b, bl
    r8 = t311;

    // 0x1411eda9b: mov r9, r10
    r9 = v9367;

    // 0x1411edaa5: movzx r8d, r8b
    r8 = t312;

    // 0x1411edaa9: or r8, r9
    r8 = v9396;

    // 0x1411edaac: mov r9, qword ptr [rbp - 0x168]
    r9 = v7279;

    // 0x1411edab3: or r9, qword ptr [rbp - 0x70]
    r9 = v9405;

    // 0x1411edab7: sub r10, r8
    r10 = t313;

    // 0x1411edaba: or r9, qword ptr [rbp - 0xc0]
    r9 = v9407;

    // 0x1411edac1: imul r9, r10
    r9 = v9414;

    // 0x1411edac5: add r9, r8
    r9 = t314;

    // 0x1411edacf: mov r8, qword ptr [rbp - 0x170]
    r8 = v7097;

    // 0x1411edad6: sub r8, rdi
    r8 = t315;

    // 0x1411edad9: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8688;

    // 0x1411edae4: add r8, rdi
    r8 = v9187;

    // 0x1411edaf8: imul rdi, rax
    rdi = t316;

    // 0x1411edb06: imul rax, rcx
    rax = t317;

    // 0x1411edb0a: add rax, rdi
    rax = t318;

    // 0x1411edb0d: mov rcx, r11
    rcx = v9331;

    // 0x1411edb15: sub rdx, rcx
    rdx = v9341;

    // 0x1411edb1d: add rsi, rax
    rsi = t319;

    // 0x1411edb20: add rsi, rcx
    rsi = v9525;

    // 0x1411edb23: add rsi, rdx
    rsi = v9533;

    // 0x1411edb2d: mov rax, qword ptr [rbp - 0x178]
    rax = v7039;

    // 0x1411edb3b: mov rax, qword ptr [rbp - 0x48]
    rax = v7123;

    // 0x1411edb3f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7153;

    // 0x1411edb46: sub rax, rcx
    rax = v9573;

    // 0x1411edb4d: add rax, rcx
    rax = v9575;

    // 0x1411edb57: mov rax, qword ptr [rbp - 0x38]
    rax = v7756;

    // 0x1411edb5b: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7136;

    // 0x1411edb62: sub rcx, rax
    rcx = v9610;

    // 0x1411edb69: add rcx, rax
    rcx = v9608;

    // 0x1411edb73: mov eax, dword ptr [rbp - 0x2c]
    rax = t320;

    // 0x1411edb76: and al, byte ptr [rbp - 0xd4]
    rax = t321;

    // 0x1411edb7c: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8026;

    // 0x1411edb83: or cl, al
    rcx = t322;

    // 0x1411edb85: mov r8d, dword ptr [rbp - 0x30]
    r8 = t323;

    // 0x1411edb89: mov eax, dword ptr [rbp - 0x78]
    rax = t235;

    // 0x1411edb8c: and al, r8b
    rax = t324;

    // 0x1411edb8f: or al, cl
    rax = t325;

    // 0x1411edb9b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7054;

    // 0x1411edbb4: mul cl
    rax = t326;

    // 0x1411edbb6: mov ecx, eax
    rcx = t327;

    // 0x1411edbb8: add cl, sil
    rcx = t328;

    // 0x1411edbbb: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4969;

    // 0x1411edbcb: mov al, 0xdd
    rax = t329;

    // 0x1411edbcd: sub al, cl
    rax = t330;

    // 0x1411edbcf: mul dl
    rax = t331;

    // 0x1411edbd1: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5119;

    // 0x1411edbd8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4909;

    // 0x1411edbe7: sub bl, cl
    rbx = t332;

    // 0x1411edbe9: lea edx, [rcx + rax]
    rdx = t333;

    // 0x1411edbec: sub bl, al
    rbx = t332;

    // 0x1411edbee: mov r15d, dword ptr [rbp - 0xd8]
    r15 = t334;

    // 0x1411edbf5: mov eax, r15d
    rax = t334;

    // 0x1411edbf8: mov r9b, byte ptr [rbp - 2]
    r9 = t335;

    // 0x1411edbfc: and r15b, r9b
    r15 = t336;

    // 0x1411edbff: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4937;

    // 0x1411edc06: and r15b, cl
    r15 = t337;

    // 0x1411edc0c: mov r11, qword ptr [rbp - 0x190]
    r11 = v6404;

    // 0x1411edc13: and al, r11b
    rax = t338;

    // 0x1411edc18: mov al, 0xb4
    rax = t339;

    // 0x1411edc1a: sub al, dl
    rax = t340;

    // 0x1411edc1c: mul cl
    rax = t341;

    // 0x1411edc1e: add dl, al
    rdx = t342;

    // 0x1411edc20: sub bl, al
    rbx = t332;

    // 0x1411edc22: add bl, 0xf0
    rbx = t343;

    // 0x1411edc25: mov eax, ebx
    rax = t344;

    // 0x1411edc27: mov r12, qword ptr [rbp - 0x108]
    r12 = v6870;

    // 0x1411edc2e: mul r12b
    rax = t345;

    // 0x1411edc31: add al, dl
    rax = t346;

    // 0x1411edc33: mov dl, byte ptr [rbp - 1]
    rdx = t347;

    // 0x1411edc36: and dl, r8b
    rdx = t348;

    // 0x1411edc39: movzx edx, dl
    rdx = t349;

    // 0x1411edc3c: mov r9, qword ptr [rbp - 0x118]
    r9 = v5678;

    // 0x1411edc43: and r9d, edx
    r9 = t350;

    // 0x1411edc46: or r9, qword ptr [rbp - 0x90]
    r9 = t351;

    // 0x1411edc58: imul r9, rdi
    r9 = t352;

    // 0x1411edc5c: mov dl, byte ptr [rbp - 4]
    rdx = t353;

    // 0x1411edc5f: and dl, byte ptr [rbp - 3]
    rdx = t353;

    // 0x1411edc62: and dl, byte ptr [rbp - 5]
    rdx = t353;

    // 0x1411edc7f: add r9, rsi
    r9 = t354;

    // 0x1411edc82: mov r8, rdx
    r8 = v9984;

    // 0x1411edc85: sub r8, r9
    r8 = t355;

    // 0x1411edc93: lea rdi, [r9 + r8]
    rdi = v9992;

    // 0x1411edc97: mov rbx, r9
    rbx = v9992;

    // 0x1411edca4: sub rsi, rdi
    rsi = t356;

    // 0x1411edcb1: mov r15, qword ptr [rbp - 0x38]
    r15 = v7756;

    // 0x1411edcb5: lea r10, [r15 + r9]
    r10 = v10041;

    // 0x1411edcd1: sub r11, rbx
    r11 = t357;

    // 0x1411edcd4: sub r11, r8
    r11 = v10079;

    // 0x1411edcd7: mov r8, r15
    r8 = v10071;

    // 0x1411edcde: add r11, r8
    r11 = v10087;

    // 0x1411edce1: sub r11, rsi
    r11 = v10104;

    // 0x1411edce4: add rsi, rdi
    rsi = v10023;

    // 0x1411edceb: add rsi, r11
    rsi = v10120;

    // 0x1411edcee: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5464;

    // 0x1411edcfc: mov rax, rsi
    rax = v10132;

    // 0x1411edcff: shr rax, 0x30
    rax = t358;

    // 0x1411edd11: shr rsi, 0x20
    rsi = t359;

    // 0x1411edd21: mov bl, 0xe1
    rbx = t360;

    // 0x1411edd23: sub bl, dl
    rbx = t361;

    // 0x1411edd2d: mov r9, qword ptr [rbp - 0x188]
    r9 = v7095;

    // 0x1411edd60: add rdi, rsi
    rdi = v10239;

    // 0x1411edd63: mov rax, r15
    rax = v10071;

    // 0x1411edd6b: mov rsi, r12
    rsi = v9879;

    // 0x1411edd7a: mov rax, rdi
    rax = v10241;

    // 0x1411edda8: add rcx, qword ptr [rbp - 0x98]
    rcx = t362;

    // 0x1411eddb8: mov r8, r12
    r8 = v9879;

    // 0x1411eddbf: mov r12, r11
    r12 = v10140;

    // 0x1411eddff: mov r11, qword ptr [rbp - 0x40]
    r11 = v8115;

    // 0x1411ede03: imul r10, r11
    r10 = t363;

    // 0x1411ede11: imul r11, rax
    r11 = t364;

    // 0x1411ede1f: add rax, r11
    rax = t365;

    // 0x1411ede22: imul rax, qword ptr [rbp - 0x68]
    rax = v10424;

    // 0x1411ede27: sub r11, rax
    r11 = t366;

    // 0x1411ede34: add rcx, r11
    rcx = t367;

    // 0x1411ede3c: sub r11, rcx
    r11 = v10436;

    // 0x1411ede49: add rdx, r11
    rdx = t368;

    // 0x1411ede51: sub r11, rdx
    r11 = v10458;

    // 0x1411ede5e: add rsi, r11
    rsi = t369;

    // 0x1411ede69: sub r11, rsi
    r11 = v10480;

    // 0x1411ede76: add rdi, r11
    rdi = t370;

    // 0x1411ede7d: sub r11, rdi
    r11 = v10502;

    // 0x1411ede8a: add r8, r11
    r8 = t371;

    // 0x1411ede95: add r10, r9
    r10 = t372;

    // 0x1411ede98: add r10, rax
    r10 = t373;

    // 0x1411ede9b: add r10, rcx
    r10 = v10554;

    // 0x1411ede9e: add r10, rdx
    r10 = v10562;

    // 0x1411edea1: add r10, rsi
    r10 = v10570;

    // 0x1411edea4: add r10, rdi
    r10 = v10578;

    // 0x1411edea7: add r10, r8
    r10 = v10586;

    // 0x1411edeb4: add rax, r10
    rax = t374;

    // 0x1411edeb7: add rax, qword ptr [rbp - 0x18]
    rax = t375;

    // 0x1411edec2: pop rbp
    rbp = v4880;

    // 0x1403cd589: mov rsp, r12
    rsp = v10365;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9056;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9069;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v4396;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9244;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v4477;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9468;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9541;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v4582;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9560;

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
    rbx = v4652;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9589;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9624;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10652;

    // 0x14014ff7b: mov rax, rcx
    rax = v10646;

    // 0x14014ff88: mov r10, rsi
    r10 = v10780;

    // 0x14014ff8b: imul r10, r8
    r10 = t376;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10788;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t377;

    // 0x14014ff96: mov rcx, r10
    rcx = v10788;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t378;

    // 0x14014ff9d: shr rbx, cl
    rbx = t379;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10702;

    // 0x14014ffa3: xor rbx, r10
    rbx = t380;

    // 0x14014ffa6: imul rbx, r8
    rbx = t381;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t382;

    // 0x14014ffb1: or rax, r9
    rax = v10676;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t383;

    // 0x14014ffc9: neg rcx
    rcx = t384;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t385;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t386;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t387;

    // 0x14014fff8: imul rdx, rbx
    rdx = t388;

    // 0x140150003: sub r9, rdx
    r9 = t389;

    // 0x140150006: mov rdx, rax
    rdx = v10844;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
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
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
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
    *(uint8_t*)0x7fff001fee97 = t404;
    *(uint8_t*)0x7fff001fee96 = t405;
    *(uint8_t*)0x7fff001fee95 = t406;
    *(uint8_t*)0x7fff001fee94 = t407;
    *(uint8_t*)0x7fff001fee93 = t408;
    *(uint8_t*)0x7fff001fee92 = t409;
    *(uint8_t*)0x7fff001fee91 = t410;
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
    *(uint8_t*)0x7fff001feecf = t411;
    *(uint8_t*)0x7fff001feece = t412;
    *(uint8_t*)0x7fff001feecd = t413;
    *(uint8_t*)0x7fff001feecc = t414;
    *(uint8_t*)0x7fff001feecb = t415;
    *(uint8_t*)0x7fff001feeca = t416;
    *(uint8_t*)0x7fff001feec9 = t417;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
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
    *(uint8_t*)0x7fff001fef2f = t425;
    *(uint8_t*)0x7fff001fef2e = t426;
    *(uint8_t*)0x7fff001fef2d = t427;
    *(uint8_t*)0x7fff001fef2c = t428;
    *(uint8_t*)0x7fff001fef2b = t429;
    *(uint8_t*)0x7fff001fef2a = t430;
    *(uint8_t*)0x7fff001fef29 = t431;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t432;
    *(uint8_t*)0x7fff001fef3e = t433;
    *(uint8_t*)0x7fff001fef3d = t434;
    *(uint8_t*)0x7fff001fef3c = t435;
    *(uint8_t*)0x7fff001fef3b = t436;
    *(uint8_t*)0x7fff001fef3a = t437;
    *(uint8_t*)0x7fff001fef39 = t438;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t439;
    *(uint8_t*)0x7fff001fef46 = t440;
    *(uint8_t*)0x7fff001fef45 = t441;
    *(uint8_t*)0x7fff001fef44 = t442;
    *(uint8_t*)0x7fff001fef43 = t443;
    *(uint8_t*)0x7fff001fef42 = t444;
    *(uint8_t*)0x7fff001fef41 = t445;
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
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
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
    *(uint8_t*)0x7fff001fef97 = t453;
    *(uint8_t*)0x7fff001fef96 = t454;
    *(uint8_t*)0x7fff001fef95 = t455;
    *(uint8_t*)0x7fff001fef94 = t456;
    *(uint8_t*)0x7fff001fef93 = t457;
    *(uint8_t*)0x7fff001fef92 = t458;
    *(uint8_t*)0x7fff001fef91 = t459;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t460;
    *(uint8_t*)0x7fff001fef9e = t461;
    *(uint8_t*)0x7fff001fef9d = t462;
    *(uint8_t*)0x7fff001fef9c = t463;
    *(uint8_t*)0x7fff001fef9b = t464;
    *(uint8_t*)0x7fff001fef9a = t465;
    *(uint8_t*)0x7fff001fef99 = t466;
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
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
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

    // 0x1403b32fb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b6bd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b6be6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141236881: push rbp
    *(uint8_t*)0x7fff001fee37 = t446;
    *(uint8_t*)0x7fff001fee36 = t447;
    *(uint8_t*)0x7fff001fee35 = t448;
    *(uint8_t*)0x7fff001fee34 = t449;
    *(uint8_t*)0x7fff001fee33 = t450;
    *(uint8_t*)0x7fff001fee32 = t451;
    *(uint8_t*)0x7fff001fee31 = t452;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141236890: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141236899: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1412368a2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t474;
    *(uint8_t*)0x7fff001fedce = t475;
    *(uint8_t*)0x7fff001fedcd = t476;
    *(uint8_t*)0x7fff001fedcc = t477;
    *(uint8_t*)0x7fff001fedcb = t478;
    *(uint8_t*)0x7fff001fedca = t479;
    *(uint8_t*)0x7fff001fedc9 = t480;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1412368ae: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t481;
    *(uint8_t*)0x7fff001fedbe = t482;
    *(uint8_t*)0x7fff001fedbd = t483;
    *(uint8_t*)0x7fff001fedbc = t484;
    *(uint8_t*)0x7fff001fedbb = t485;
    *(uint8_t*)0x7fff001fedba = t486;
    *(uint8_t*)0x7fff001fedb9 = t487;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1412368c2: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2846;

    // 0x1412368eb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x57359dd2089cc8c8;

    // 0x141236945: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t488;
    *(uint8_t*)0x7fff001fedd6 = t489;
    *(uint8_t*)0x7fff001fedd5 = t490;
    *(uint8_t*)0x7fff001fedd4 = t491;
    *(uint8_t*)0x7fff001fedd3 = t492;
    *(uint8_t*)0x7fff001fedd2 = t493;
    *(uint8_t*)0x7fff001fedd1 = t494;
    *(uint64_t*)0x7fff001fedd0 = v2952;

    // 0x141236951: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t495;
    *(uint8_t*)0x7fff001fedc6 = t496;
    *(uint8_t*)0x7fff001fedc5 = t497;
    *(uint8_t*)0x7fff001fedc4 = t498;
    *(uint8_t*)0x7fff001fedc3 = t499;
    *(uint8_t*)0x7fff001fedc2 = t500;
    *(uint8_t*)0x7fff001fedc1 = t501;
    *(uint64_t*)0x7fff001fedc0 = v2965;

    // 0x14123695d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t502;
    *(uint8_t*)0x7fff001fedb6 = t503;
    *(uint8_t*)0x7fff001fedb5 = t504;
    *(uint8_t*)0x7fff001fedb4 = t505;
    *(uint8_t*)0x7fff001fedb3 = t506;
    *(uint8_t*)0x7fff001fedb2 = t507;
    *(uint8_t*)0x7fff001fedb1 = t508;
    *(uint64_t*)0x7fff001fedb0 = v2978;

    // 0x141236969: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t509;
    *(uint8_t*)0x7fff001fedae = t510;
    *(uint8_t*)0x7fff001fedad = t511;
    *(uint8_t*)0x7fff001fedac = t512;
    *(uint8_t*)0x7fff001fedab = t513;
    *(uint8_t*)0x7fff001fedaa = t514;
    *(uint8_t*)0x7fff001feda9 = t515;
    *(uint64_t*)0x7fff001feda8 = v2991;

    // 0x14123697a: mov qword ptr [rdx + rdi], rsi
    *(uint64_t*)0x7fff001fed98 = v2942;

    // 0x1412369b9: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3076;

    // 0x1412369f5: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3140;

    // 0x141236a85: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3296;

    // 0x141236ab3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3356;

    // 0x141236ae1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3416;

    // 0x141236af5: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2859;

    // 0x141236b13: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3487;

    // 0x141236bcb: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3550;

    // 0x141236c43: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x331920ee041a643a;

    // 0x141236d58: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdd2fe4fae230ce9c;

    // 0x141236d7b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4191;

    // 0x141236da3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2a = 0x47;
    *(uint8_t*)0x7fff001fee29 = 0xc5;
    *(uint64_t*)0x7fff001fee28 = v4214;

    // 0x141236db9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4231;

    // 0x141236e3d: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v4365;

    // 0x141236e41: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v4396;

    // 0x141236e54: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t516;
    *(uint8_t*)0x7fff001fee96 = t517;
    *(uint8_t*)0x7fff001fee95 = t518;
    *(uint8_t*)0x7fff001fee94 = t519;
    *(uint8_t*)0x7fff001fee93 = t520;
    *(uint8_t*)0x7fff001fee92 = t521;
    *(uint8_t*)0x7fff001fee91 = t522;
    *(uint64_t*)0x7fff001fee90 = v4440;

    // 0x141236e6e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t523;
    *(uint8_t*)0x7fff001feece = t524;
    *(uint8_t*)0x7fff001feecd = t525;
    *(uint8_t*)0x7fff001feecc = t526;
    *(uint8_t*)0x7fff001feecb = t527;
    *(uint8_t*)0x7fff001feeca = t528;
    *(uint8_t*)0x7fff001feec9 = t529;
    *(uint64_t*)0x7fff001feec8 = v4477;

    // 0x141236e76: imul edx, r8d, 0xbcb7bebd
    *(bytes<0>*)<sym> = t530;

    // 0x141236ea2: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v4547;

    // 0x141236ebc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t538;
    *(uint8_t*)0x7fff001fef3e = t539;
    *(uint8_t*)0x7fff001fef3d = t540;
    *(uint8_t*)0x7fff001fef3c = t541;
    *(uint8_t*)0x7fff001fef3b = t542;
    *(uint8_t*)0x7fff001fef3a = t543;
    *(uint8_t*)0x7fff001fef39 = t544;
    *(uint64_t*)0x7fff001fef38 = v4582;

    // 0x141236ed6: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t545;
    *(uint8_t*)0x7fff001fef46 = t546;
    *(uint8_t*)0x7fff001fef45 = t547;
    *(uint8_t*)0x7fff001fef44 = t548;
    *(uint8_t*)0x7fff001fef43 = t549;
    *(uint8_t*)0x7fff001fef42 = t550;
    *(uint8_t*)0x7fff001fef41 = t551;
    *(uint64_t*)0x7fff001fef40 = v4617;

    // 0x141236ef0: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t552;
    *(uint8_t*)0x7fff001fef96 = t553;
    *(uint8_t*)0x7fff001fef95 = t554;
    *(uint8_t*)0x7fff001fef94 = t555;
    *(uint8_t*)0x7fff001fef93 = t556;
    *(uint8_t*)0x7fff001fef92 = t557;
    *(uint8_t*)0x7fff001fef91 = t558;
    *(uint64_t*)0x7fff001fef90 = v4652;

    // 0x141236f0d: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
    *(uint64_t*)0x7fff001fef98 = v4687;

    // 0x141236f33: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4732;

    // 0x141236f56: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v4762;

    // 0x141236f75: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v4793;

    // 0x1411ecc59: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v4880;

    // 0x1411ecc8a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbef8b351c9276d80;

    // 0x1411ecc93: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4937;

    // 0x1411ecca6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x559fdd824f549a7c;

    // 0x1411eccac: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4969;

    // 0x1411eccbb: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v4982;

    // 0x1411eccc9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x559fdd824f549a7b;

    // 0x1411ecccc: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x90;
    *(uint8_t*)0x7fff001fed86 = 0xa9;
    *(uint8_t*)0x7fff001fed85 = 0xf1;
    *(uint8_t*)0x7fff001fed84 = 0xdd;
    *(uint8_t*)0x7fff001fed83 = 0x6b;
    *(uint8_t*)0x7fff001fed82 = 0x99;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4909;

    // 0x1411eccdb: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5018;

    // 0x1411ecce8: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5031;

    // 0x1411ecd10: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t580;
    *(uint8_t*)0x7fff001fed96 = t581;
    *(uint8_t*)0x7fff001fed95 = t582;
    *(uint8_t*)0x7fff001fed94 = t583;
    *(uint8_t*)0x7fff001fed93 = t584;
    *(uint8_t*)0x7fff001fed92 = t585;
    *(uint8_t*)0x7fff001fed91 = t586;
    *(uint64_t*)0x7fff001fed90 = v5083;

    // 0x1411ecd23: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb635dfb2a9df48b2;

    // 0x1411ecd29: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5119;

    // 0x1411ecd91: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t587;
    *(uint8_t*)0x7fff001fedde = t588;
    *(uint8_t*)0x7fff001feddd = t589;
    *(uint8_t*)0x7fff001feddc = t590;
    *(uint8_t*)0x7fff001feddb = t591;
    *(uint8_t*)0x7fff001fedda = t592;
    *(uint8_t*)0x7fff001fedd9 = t593;
    *(uint64_t*)0x7fff001fedd8 = v5134;

    // 0x1411ecdea: mov edx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t594;

    // 0x1411eceb3: shr edi, 0x1f
    *(bytes<0>*)<sym> = t595;

    // 0x1411eceb6: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = t596;
    *(uint8_t*)0x7fff001fee1a = t597;
    *(uint8_t*)0x7fff001fee19 = t598;
    *(uint32_t*)0x7fff001fee18 = v5600;

    // 0x1411ecec8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t599;
    *(uint8_t*)0x7fff001fee0e = t600;
    *(uint8_t*)0x7fff001fee0d = t601;
    *(uint8_t*)0x7fff001fee0c = t602;
    *(uint8_t*)0x7fff001fee0b = t603;
    *(uint8_t*)0x7fff001fee0a = t604;
    *(uint8_t*)0x7fff001fee09 = t605;
    *(uint64_t*)0x7fff001fee08 = v5624;

    // 0x1411ececf: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t606;

    // 0x1411ecee1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t607;
    *(uint8_t*)0x7fff001fee16 = t608;
    *(uint8_t*)0x7fff001fee15 = t609;
    *(uint8_t*)0x7fff001fee14 = t610;
    *(uint8_t*)0x7fff001fee13 = t611;
    *(uint8_t*)0x7fff001fee12 = t612;
    *(uint8_t*)0x7fff001fee11 = t613;
    *(uint64_t*)0x7fff001fee10 = v5660;

    // 0x1411ecee8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5678;

    // 0x1411ecefc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t614;
    *(uint8_t*)0x7fff001fede6 = t615;
    *(uint8_t*)0x7fff001fede5 = t616;
    *(uint8_t*)0x7fff001fede4 = t617;
    *(uint8_t*)0x7fff001fede3 = t618;
    *(uint8_t*)0x7fff001fede2 = t619;
    *(uint8_t*)0x7fff001fede1 = t620;
    *(uint64_t*)0x7fff001fede0 = v5693;

    // 0x1411ecf00: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t621;
    *(uint8_t*)0x7fff001fee2f = t621;

    // 0x1411ecf13: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v5724;

    // 0x1411ecf1a: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t629;
    *(uint32_t*)0x7fff001fee04 = t630;

    // 0x1411ecf3b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t631;
    *(uint8_t*)0x7fff001fedee = t632;
    *(uint8_t*)0x7fff001feded = t633;
    *(uint8_t*)0x7fff001fedec = t634;
    *(uint8_t*)0x7fff001fedeb = t635;
    *(uint8_t*)0x7fff001fedea = t636;
    *(uint8_t*)0x7fff001fede9 = t637;
    *(uint64_t*)0x7fff001fede8 = v5766;

    // 0x1411ecf46: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v5464;

    // 0x1411ecfc3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5911;

    // 0x1411ecfd7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc4b0130caa006971;

    // 0x1411ecfde: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1411ecfef: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5805;

    // 0x1411ed018: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5850;

    // 0x1411ed029: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdd63c96f97dcf1cd;

    // 0x1411ed030: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1411ed06d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb47d908613d813cd;

    // 0x1411ed073: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1411ed0e2: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1411ed0eb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6253;

    // 0x1411ed10c: cmp r14, rax
    *(bytes<0>*)<sym> = t638;

    // 0x1411ed112: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t639;
    *(uint8_t*)0x7fff001fee2e = t639;

    // 0x1411ed122: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t640;
    *(uint8_t*)0x7fff001fed8e = t641;
    *(uint8_t*)0x7fff001fed8d = t642;
    *(uint8_t*)0x7fff001fed8c = t643;
    *(uint8_t*)0x7fff001fed8b = t644;
    *(uint8_t*)0x7fff001fed8a = t645;
    *(uint8_t*)0x7fff001fed89 = t646;
    *(uint64_t*)0x7fff001fed88 = v6124;

    // 0x1411ed148: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v6289;

    // 0x1411ed15b: cmp r9, rax
    *(bytes<0>*)<sym> = t654;

    // 0x1411ed164: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6404;

    // 0x1411ed1ae: cmp r9, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x1411ed1b4: mov r9d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1411ed1b7: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t657;
    *(uint32_t*)0x7fff001fed58 = t656;

    // 0x1411ed25b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t658;
    *(uint8_t*)0x7fff001fedc6 = t659;
    *(uint8_t*)0x7fff001fedc5 = t660;
    *(uint8_t*)0x7fff001fedc4 = t661;
    *(uint8_t*)0x7fff001fedc3 = t662;
    *(uint8_t*)0x7fff001fedc2 = t663;
    *(uint8_t*)0x7fff001fedc1 = t664;
    *(uint64_t*)0x7fff001fedc0 = v6575;

    // 0x1411ed2b1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6796;

    // 0x1411ed2d3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6850;

    // 0x1411ed2e0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6870;

    // 0x1411ed2ea: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6883;

    // 0x1411ed2f2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6901;

    // 0x1411ed306: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6930;

    // 0x1411ed31e: and eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t665;

    // 0x1411ed32a: and ecx, eax
    *(bytes<0>*)<sym> = t666;

    // 0x1411ed35d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t667;
    *(uint8_t*)0x7fff001fecbe = t668;
    *(uint8_t*)0x7fff001fecbd = t669;
    *(uint8_t*)0x7fff001fecbc = t670;
    *(uint8_t*)0x7fff001fecbb = t671;
    *(uint8_t*)0x7fff001fecba = t672;
    *(uint8_t*)0x7fff001fecb9 = t673;
    *(uint64_t*)0x7fff001fecb8 = v7039;

    // 0x1411ed367: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x80;
    *(uint8_t*)0x7fff001fede6 = 0xd9;
    *(uint8_t*)0x7fff001fede5 = 0xa;
    *(uint8_t*)0x7fff001fede4 = 0x81;
    *(uint8_t*)0x7fff001fede3 = 0x20;
    *(uint8_t*)0x7fff001fede2 = 0x2a;
    *(uint8_t*)0x7fff001fede1 = 0x6b;
    *(uint64_t*)0x7fff001fede0 = v7054;

    // 0x1411ed36f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t674;
    *(uint8_t*)0x7fff001fee16 = t675;
    *(uint8_t*)0x7fff001fee15 = t676;
    *(uint8_t*)0x7fff001fee14 = t677;
    *(uint8_t*)0x7fff001fee13 = t678;
    *(uint8_t*)0x7fff001fee12 = t679;
    *(uint8_t*)0x7fff001fee11 = t680;
    *(uint64_t*)0x7fff001fee10 = v7067;

    // 0x1411ed377: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t681;
    *(uint8_t*)0x7fff001fee0e = t682;
    *(uint8_t*)0x7fff001fee0d = t683;
    *(uint8_t*)0x7fff001fee0c = t684;
    *(uint8_t*)0x7fff001fee0b = t685;
    *(uint8_t*)0x7fff001fee0a = t686;
    *(uint8_t*)0x7fff001fee09 = t687;
    *(uint64_t*)0x7fff001fee08 = v7080;

    // 0x1411ed390: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t688;
    *(uint8_t*)0x7fff001fecc6 = t689;
    *(uint8_t*)0x7fff001fecc5 = t690;
    *(uint8_t*)0x7fff001fecc4 = t691;
    *(uint8_t*)0x7fff001fecc3 = t692;
    *(uint8_t*)0x7fff001fecc2 = t693;
    *(uint8_t*)0x7fff001fecc1 = t694;
    *(uint64_t*)0x7fff001fecc0 = v7097;

    // 0x1411ed39e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t695;
    *(uint8_t*)0x7fff001fed4e = t696;
    *(uint8_t*)0x7fff001fed4d = t697;
    *(uint8_t*)0x7fff001fed4c = t698;
    *(uint8_t*)0x7fff001fed4b = t699;
    *(uint8_t*)0x7fff001fed4a = t700;
    *(uint8_t*)0x7fff001fed49 = t701;
    *(uint64_t*)0x7fff001fed48 = v7110;

    // 0x1411ed3ac: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t702;
    *(uint8_t*)0x7fff001fedee = t703;
    *(uint8_t*)0x7fff001feded = t704;
    *(uint8_t*)0x7fff001fedec = t705;
    *(uint8_t*)0x7fff001fedeb = t706;
    *(uint8_t*)0x7fff001fedea = t707;
    *(uint8_t*)0x7fff001fede9 = t708;
    *(uint64_t*)0x7fff001fede8 = v7123;

    // 0x1411ed3b7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t709;
    *(uint8_t*)0x7fff001fecb6 = t710;
    *(uint8_t*)0x7fff001fecb5 = t711;
    *(uint8_t*)0x7fff001fecb4 = t712;
    *(uint8_t*)0x7fff001fecb3 = t713;
    *(uint8_t*)0x7fff001fecb2 = t714;
    *(uint8_t*)0x7fff001fecb1 = t715;
    *(uint64_t*)0x7fff001fecb0 = v7136;

    // 0x1411ed3d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7153;

    // 0x1411ed449: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb635dfb2a9df48b1;

    // 0x1411ed450: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7279;

    // 0x1411ed48a: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v7095;

    // 0x1411ed50e: imul edi, edi, 0x1c2cd
    *(bytes<0>*)<sym> = t716;

    // 0x1411ed514: add edi, edx
    *(bytes<0>*)<sym> = t717;

    // 0x1411ed526: mov ebx, edx
    *(bytes<0>*)<sym> = t718;

    // 0x1411ed528: shl ebx, 0x12
    *(bytes<0>*)<sym> = t719;

    // 0x1411ed52b: sub ebx, edx
    *(bytes<0>*)<sym> = t720;

    // 0x1411ed53a: add edx, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x1411ed547: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v7561;

    // 0x1411ed555: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7588;

    // 0x1411ed56c: adc edx, edi
    *(bytes<0>*)<sym> = t722;

    // 0x1411ed5a0: shl edx, 0x1d
    *(bytes<0>*)<sym> = t723;

    // 0x1411ed5aa: or esi, edx
    *(bytes<0>*)<sym> = t724;

    // 0x1411ed5bd: and eax, 0x3ded731
    *(bytes<0>*)<sym> = t725;

    // 0x1411ed5c2: cmp r11, rdi
    *(bytes<0>*)<sym> = t726;

    // 0x1411ed5c5: adc esi, 0
    *(bytes<0>*)<sym> = t727;

    // 0x1411ed5cb: cmp r11, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1411ed5ce: sbb esi, eax
    *(bytes<0>*)<sym> = t729;

    // 0x1411ed5de: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7756;

    // 0x1411ed5e2: add esi, 0x1ef6b98
    *(bytes<0>*)<sym> = t730;

    // 0x1411ed5ef: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t731;
    *(uint8_t*)0x7fff001fece6 = t732;
    *(uint8_t*)0x7fff001fece5 = t733;
    *(uint8_t*)0x7fff001fece4 = t734;
    *(uint8_t*)0x7fff001fece3 = t735;
    *(uint8_t*)0x7fff001fece2 = t736;
    *(uint8_t*)0x7fff001fece1 = t737;
    *(uint64_t*)0x7fff001fece0 = v7785;

    // 0x1411ed64c: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x14;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v7887;

    // 0x1411ed661: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xb0;
    *(uint8_t*)0x7fff001fedae = 0x56;
    *(uint8_t*)0x7fff001fedad = 0xe0;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x83;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0xb0;
    *(uint64_t*)0x7fff001feda8 = v7917;

    // 0x1411ed69f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t738;
    *(uint8_t*)0x7fff001fed9e = t739;
    *(uint8_t*)0x7fff001fed9d = t740;
    *(uint8_t*)0x7fff001fed9c = t741;
    *(uint8_t*)0x7fff001fed9b = t742;
    *(uint8_t*)0x7fff001fed9a = t743;
    *(uint8_t*)0x7fff001fed99 = t744;
    *(uint64_t*)0x7fff001fed98 = v7986;

    // 0x1411ed6b4: movzx eax, al
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x1411ed6b7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t747;
    *(uint8_t*)0x7fff001fecde = t748;
    *(uint8_t*)0x7fff001fecdd = t749;
    *(uint8_t*)0x7fff001fecdc = t750;
    *(uint8_t*)0x7fff001fecdb = t751;
    *(uint8_t*)0x7fff001fecda = t752;
    *(uint8_t*)0x7fff001fecd9 = t753;
    *(uint64_t*)0x7fff001fecd8 = v8026;

    // 0x1411ed6be: movzx ecx, cl
    *(bytes<0>*)<sym> = t754;
    *(bytes<0>*)<sym> = t755;

    // 0x1411ed6c1: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = t756;
    *(uint8_t*)0x7fff001fed5e = t757;
    *(uint8_t*)0x7fff001fed5d = t758;
    *(uint8_t*)0x7fff001fed5c = v8039;
    *(uint32_t*)0x7fff001fed5c = v8040;

    // 0x1411ed6c7: and ecx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t759;

    // 0x1411ed6cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t760;
    *(uint8_t*)0x7fff001feda6 = t761;
    *(uint8_t*)0x7fff001feda5 = t762;
    *(uint8_t*)0x7fff001feda4 = t763;
    *(uint8_t*)0x7fff001feda3 = t764;
    *(uint8_t*)0x7fff001feda2 = t765;
    *(uint8_t*)0x7fff001feda1 = t766;
    *(uint64_t*)0x7fff001feda0 = v8058;

    // 0x1411ed6de: movzx eax, al
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x1411ed6e1: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t769;
    *(uint8_t*)0x7fff001fedba = t770;
    *(uint8_t*)0x7fff001fedb9 = t771;
    *(uint32_t*)0x7fff001fedb8 = v8086;

    // 0x1411ed6e4: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t772;

    // 0x1411ed7dc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t773;
    *(uint8_t*)0x7fff001fedf6 = t774;
    *(uint8_t*)0x7fff001fedf5 = t775;
    *(uint8_t*)0x7fff001fedf4 = t776;
    *(uint8_t*)0x7fff001fedf3 = t777;
    *(uint8_t*)0x7fff001fedf2 = t778;
    *(uint8_t*)0x7fff001fedf1 = t779;
    *(uint64_t*)0x7fff001fedf0 = v8115;

    // 0x1411ed80b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t780;
    *(uint8_t*)0x7fff001fee1e = t781;
    *(uint8_t*)0x7fff001fee1d = t782;
    *(uint8_t*)0x7fff001fee1c = t783;
    *(uint8_t*)0x7fff001fee1b = t784;
    *(uint8_t*)0x7fff001fee1a = t785;
    *(uint8_t*)0x7fff001fee19 = t786;
    *(uint64_t*)0x7fff001fee18 = v8422;

    // 0x1411ed835: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8485;

    // 0x1411ed881: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8608;

    // 0x1411ed88f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8632;

    // 0x1411ed89a: or eax, esi
    *(bytes<0>*)<sym> = t787;

    // 0x1411ed89c: lea ebx, [r12 + rsi]
    *(bytes<0>*)<sym> = t787;

    // 0x1411ed8b5: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8688;

    // 0x1411ed8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t788;
    *(uint8_t*)0x7fff001fee0e = t789;
    *(uint8_t*)0x7fff001fee0d = t790;
    *(uint8_t*)0x7fff001fee0c = t791;
    *(uint8_t*)0x7fff001fee0b = t792;
    *(uint8_t*)0x7fff001fee0a = t793;
    *(uint8_t*)0x7fff001fee09 = t794;
    *(uint64_t*)0x7fff001fee08 = v8710;

    // 0x1411ed8cb: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t795;
    *(uint8_t*)0x7fff001fed06 = t796;
    *(uint8_t*)0x7fff001fed05 = t797;
    *(uint8_t*)0x7fff001fed04 = t798;
    *(uint8_t*)0x7fff001fed03 = t799;
    *(uint8_t*)0x7fff001fed02 = t800;
    *(uint8_t*)0x7fff001fed01 = t801;
    *(uint64_t*)0x7fff001fed00 = v8729;

    // 0x1411ed8e8: mov edi, esi
    *(bytes<0>*)<sym> = t787;

    // 0x1411ed8ea: and edi, edx
    *(bytes<0>*)<sym> = t802;

    // 0x1411ed8ec: and ecx, edx
    *(bytes<0>*)<sym> = t803;

    // 0x1411ed8fa: mov r11d, eax
    *(bytes<0>*)<sym> = t804;

    // 0x1411ed8fd: and r11d, edx
    *(bytes<0>*)<sym> = t805;

    // 0x1411ed907: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t804;

    // 0x1411ed90b: or eax, r10d
    *(bytes<0>*)<sym> = t804;

    // 0x1411ed910: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed919: cmp ebx, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x1411ed925: and edi, edx
    *(bytes<0>*)<sym> = t807;

    // 0x1411ed92a: sub r9d, r14d
    *(bytes<0>*)<sym> = t808;

    // 0x1411ed92d: and edx, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x1411ed93b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8919;

    // 0x1411ed949: or r9d, r8d
    *(bytes<0>*)<sym> = t810;

    // 0x1411ed94e: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed969: mov qword ptr [r13 + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8975;

    // 0x1411ed974: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed987: cmp edx, edi
    *(bytes<0>*)<sym> = t811;

    // 0x1411ed994: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t812;
    *(uint8_t*)0x7fff001fee46 = t813;
    *(uint8_t*)0x7fff001fee45 = t814;
    *(uint8_t*)0x7fff001fee44 = t815;
    *(uint8_t*)0x7fff001fee43 = t816;
    *(uint8_t*)0x7fff001fee42 = t817;
    *(uint8_t*)0x7fff001fee41 = t818;
    *(uint64_t*)0x7fff001fee40 = v9043;

    // 0x1411ed99c: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9056;

    // 0x1411ed9a4: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t819;
    *(uint8_t*)0x7fff001fee76 = t820;
    *(uint8_t*)0x7fff001fee75 = t821;
    *(uint8_t*)0x7fff001fee74 = t822;
    *(uint8_t*)0x7fff001fee73 = t823;
    *(uint8_t*)0x7fff001fee72 = t824;
    *(uint8_t*)0x7fff001fee71 = t825;
    *(uint64_t*)0x7fff001fee70 = v9069;

    // 0x1411ed9ab: add eax, r14d
    *(bytes<0>*)<sym> = t826;

    // 0x1411ed9ae: neg eax
    *(bytes<0>*)<sym> = t827;

    // 0x1411ed9b2: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t828;

    // 0x1411ed9ba: and edx, r14d
    *(bytes<0>*)<sym> = t829;

    // 0x1411ed9bd: or edx, ecx
    *(bytes<0>*)<sym> = t830;

    // 0x1411ed9bf: add edx, r9d
    *(bytes<0>*)<sym> = t831;

    // 0x1411ed9c9: add eax, r8d
    *(bytes<0>*)<sym> = t810;

    // 0x1411ed9cf: sub eax, edx
    *(bytes<0>*)<sym> = t832;

    // 0x1411eda1a: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t833;
    *(uint8_t*)0x7fff001fee96 = t834;
    *(uint8_t*)0x7fff001fee95 = t835;
    *(uint8_t*)0x7fff001fee94 = t836;
    *(uint8_t*)0x7fff001fee93 = t837;
    *(uint8_t*)0x7fff001fee92 = t838;
    *(uint8_t*)0x7fff001fee91 = t839;
    *(uint64_t*)0x7fff001fee90 = v9244;

    // 0x1411eda1e: mov eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t840;

    // 0x1411eda81: mov ebx, r8d
    *(bytes<0>*)<sym> = t841;

    // 0x1411eda84: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t842;

    // 0x1411edaa5: movzx r8d, r8b
    *(bytes<0>*)<sym> = t843;
    *(bytes<0>*)<sym> = t844;

    // 0x1411edac8: mov qword ptr [r13 + 0x90], r9
    *(uint8_t*)0x7fff001feed7 = t845;
    *(uint8_t*)0x7fff001feed6 = t846;
    *(uint8_t*)0x7fff001feed5 = t847;
    *(uint8_t*)0x7fff001feed4 = t848;
    *(uint8_t*)0x7fff001feed3 = t849;
    *(uint8_t*)0x7fff001feed2 = t850;
    *(uint8_t*)0x7fff001feed1 = t851;
    *(uint64_t*)0x7fff001feed0 = v9433;

    // 0x1411edae7: mov qword ptr [r13 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t852;
    *(uint8_t*)0x7fff001fef2e = t853;
    *(uint8_t*)0x7fff001fef2d = t854;
    *(uint8_t*)0x7fff001fef2c = t855;
    *(uint8_t*)0x7fff001fef2b = t856;
    *(uint8_t*)0x7fff001fef2a = t857;
    *(uint8_t*)0x7fff001fef29 = t858;
    *(uint64_t*)0x7fff001fef28 = v9468;

    // 0x1411edb26: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t859;
    *(uint8_t*)0x7fff001fef36 = t860;
    *(uint8_t*)0x7fff001fef35 = t861;
    *(uint8_t*)0x7fff001fef34 = t862;
    *(uint8_t*)0x7fff001fef33 = t863;
    *(uint8_t*)0x7fff001fef32 = t864;
    *(uint8_t*)0x7fff001fef31 = t865;
    *(uint64_t*)0x7fff001fef30 = v9541;

    // 0x1411edb34: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t866;
    *(uint8_t*)0x7fff001fef46 = t867;
    *(uint8_t*)0x7fff001fef45 = t868;
    *(uint8_t*)0x7fff001fef44 = t869;
    *(uint8_t*)0x7fff001fef43 = t870;
    *(uint8_t*)0x7fff001fef42 = t871;
    *(uint8_t*)0x7fff001fef41 = t872;
    *(uint64_t*)0x7fff001fef40 = v9560;

    // 0x1411edb50: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9589;

    // 0x1411edb6c: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9624;

    // 0x1411edb73: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t630;

    // 0x1411edb85: mov r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t606;

    // 0x1411edbb6: mov ecx, eax
    *(bytes<0>*)<sym> = t873;

    // 0x1411edbe9: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t874;

    // 0x1411edbee: mov r15d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t656;

    // 0x1411edc25: mov eax, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x1411edc39: movzx edx, dl
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x1411edc43: and r9d, edx
    *(bytes<0>*)<sym> = t878;

    // 0x1411edcca: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411edd03: mov byte ptr [r11 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t879;
    *(uint8_t*)0x7fff001fefdf = t879;

    // 0x1411edd0a: mov dword ptr [r11 + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = t880;
    *(uint8_t*)0x7fff001fefdb = t881;
    *(uint8_t*)0x7fff001fefda = t882;
    *(uint8_t*)0x7fff001fefd9 = t883;
    *(uint32_t*)0x7fff001fefd9 = t884;

    // 0x1411edd15: mov word ptr [r11 + 0x19d], si
    *(uint8_t*)0x7fff001fefde = t885;
    *(uint8_t*)0x7fff001fefdd = t886;
    *(uint16_t*)0x7fff001fefdd = t887;

    // 0x1411edd88: mov dword ptr [r11 + 0x1a1], edi
    *(uint32_t*)0x7fff001fefe1 = 0x351de56e;

    // 0x1411edd93: mov word ptr [r11 + 0x1a5], di
    *(uint16_t*)0x7fff001fefe5 = 0xb8cd;

    // 0x1411eddd1: mov word ptr [r11 + 0x1ad], 0xd782
    *(uint16_t*)0x7fff001fefed = 0xd782;

    // 0x1411edddb: mov dword ptr [r11 + 0x1a9], 0xd85623e7
    *(uint32_t*)0x7fff001fefe9 = 0xd85623e7;

    // 0x1411edde6: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t888;
    *(uint8_t*)0x7fff001feff6 = t889;
    *(uint8_t*)0x7fff001feff5 = t890;
    *(uint8_t*)0x7fff001feff4 = t891;
    *(uint8_t*)0x7fff001feff3 = t892;
    *(uint8_t*)0x7fff001feff2 = t893;
    *(uint8_t*)0x7fff001feff1 = t894;
    *(uint64_t*)0x7fff001feff0 = v10326;

    // 0x1403cd58c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd591;

    // 0x1403cd599: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1403cd59d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t895;
    *(uint8_t*)0x7fff001feff6 = t896;
    *(uint8_t*)0x7fff001feff5 = t897;
    *(uint8_t*)0x7fff001feff4 = t898;
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint8_t*)0x7fff001feff1 = t901;
    *(uint64_t*)0x7fff001feff0 = v10658;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v10666;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v10698;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t909;
    *(uint8_t*)0x7fff001fefde = t910;
    *(uint8_t*)0x7fff001fefdd = t911;
    *(uint8_t*)0x7fff001fefdc = t912;
    *(uint8_t*)0x7fff001fefdb = t913;
    *(uint8_t*)0x7fff001fefda = t914;
    *(uint8_t*)0x7fff001fefd9 = t915;
    *(uint64_t*)0x7fff001fefd8 = v10696;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;
```

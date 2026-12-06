# Devirtualized pseudocode — chain driver_1403eff9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eff9d` |
| seed | `0xbeefb8fa6d601af` |
| insns_emulated | `1225` |
| expected_insns | `1038` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1100 |
| raw mem_writes | 1416 |
| stmts after lifting | 2516 |
| constant-only writes before fold | 1080 |
| constant-only writes after fold  | 1080 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3296 - v3049)
    t2 = (v3313 + v3305)
    t3 = (v3323 + v3049)
    t4 = (v3303 - v3600)
    t5 = (v3872 - v3868)
    t6 = (v3880 + v3900)
    t7 = (v3890 - v3900)
    t8 = (v3920 + v3912)
    t9 = (v4150 + v3051)
   t10 = (v4301 ^ v4297)
   t11 = (v4303 * v4297)
   t12 = (v4314 >> 0x3c)
   t13 = (v4323 >> 0x20)
   t14 = (v4325 >> (zext<64>(extract<7:0>(v4316)) & 0x3f))
   t15 = (v4341 ^ v4339)
   t16 = (v4343 * v4339)
   t17 = (v4354 >> 0x3c)
   t18 = (v4363 >> 0x20)
   t19 = (v4365 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t20 = (v4332 ^ v4310)
   t21 = (v4379 * v4297)
   t22 = (v4372 ^ v4350)
   t23 = (v4390 * v4339)
   t24 = (v4397 ^ v4386)
   t25 = (v4408 + v4401)
   t26 = (v4420 ^ v4418)
   t27 = (v4422 * v4418)
   t28 = (v4433 >> 0x3c)
   t29 = (v4442 >> 0x20)
   t30 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t31 = (v4451 ^ v4429)
   t32 = (v4458 * v4418)
   t33 = (v4465 ^ v4386)
   t34 = (v4476 ^ v4469)
   t35 = (v4487 ^ v4485)
   t36 = (v4489 * v4485)
   t37 = (v4500 >> 0x3c)
   t38 = (v4509 >> 0x20)
   t39 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t40 = (v4518 ^ v4496)
   t41 = (v4525 * v4485)
   t42 = (v4532 ^ v4386)
   t43 = (v4543 ^ v4536)
   t44 = (v4545 | v4478)
   t45 = concat(0x0, ((v4564 == 1) ? 0x1 : 0x0))
   t46 = (v4570 ^ v4568)
   t47 = (v4572 * v4568)
   t48 = (v4583 >> 0x3c)
   t49 = (v4592 >> 0x20)
   t50 = (v4594 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
   t51 = (v4601 ^ v4579)
   t52 = (v4608 * v4568)
   t53 = (v4615 ^ v4386)
   t54 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4645)
   t56 = (v4646 * v4410)
   t57 = (v4680 ^ v4676)
   t58 = (v4682 * v4676)
   t59 = (v4693 >> 0x3c)
   t60 = (v4702 >> 0x20)
   t61 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t62 = (v4711 ^ v4689)
   t63 = (v4727 ^ v4725)
   t64 = (v4729 * v4725)
   t65 = (v4740 >> 0x3c)
   t66 = (v4749 >> 0x20)
   t67 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t68 = (v4718 * v4676)
   t69 = (v4758 ^ v4736)
   t70 = (v4769 * v4725)
   t71 = (v4765 ^ v4776)
   t72 = (v4789 ^ v4787)
   t73 = (v4791 * v4787)
   t74 = (v4802 >> 0x3c)
   t75 = (v4811 >> 0x20)
   t76 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t77 = (v4827 ^ v4780)
   t78 = (v4820 ^ v4798)
   t79 = (v4836 * v4787)
   t80 = (v4843 ^ v4776)
   t81 = (v4854 ^ v4847)
   t82 = (v4856 | v4829)
   t83 = (v4872 ^ v4870)
   t84 = (v4874 * v4870)
   t85 = (v4885 >> 0x3c)
   t86 = (v4894 >> 0x20)
   t87 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t88 = (v4903 ^ v4881)
   t89 = (v4910 * v4870)
   t90 = (v4917 ^ v4776)
   t91 = (v4928 ^ v4921)
   t92 = (v4972 - v4653)
   t93 = (v4930 | v4863)
   t94 = concat(0x0, ((v4998 == 1) ? 0x1 : 0x0))
   t95 = (v5004 ^ v5002)
   t96 = (v5006 * v5002)
   t97 = (v5017 >> 0x3c)
   t98 = (v5026 >> 0x20)
   t99 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
  t100 = zext<?>(v5044)
  t101 = (v5035 ^ v5013)
  t102 = (v5063 * v5002)
  t103 = (v5070 ^ v4776)
  t104 = (v4982 + v4653)
  t105 = (v5100 - v5092)
  t106 = (v5110 + v5102)
  t107 = (v5112 * v5045)
  t108 = (v5120 + v5092)
  t109 = (v5136 ^ v5132)
  t110 = (v5138 * v5132)
  t111 = (v5149 >> 0x3c)
  t112 = (v5158 >> 0x20)
  t113 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
  t114 = (v5176 ^ v5174)
  t115 = (v5180 * v5174)
  t116 = (v5191 >> 0x3c)
  t117 = (v5200 >> 0x20)
  t118 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
  t119 = (v5167 ^ v5145)
  t120 = (v5216 * v5132)
  t121 = (v5209 ^ v5187)
  t122 = (v5227 * v5174)
  t123 = (v5223 ^ v5234)
  t124 = (v5245 ^ v5238)
  t125 = (v5258 ^ v5254)
  t126 = (v5260 * v5254)
  t127 = (v5271 >> 0x3c)
  t128 = (v5280 >> 0x20)
  t129 = (v5282 >> (zext<64>(extract<7:0>(v5273)) & 0x3f))
  t130 = (v5289 ^ v5267)
  t131 = (v5296 * v5254)
  t132 = (v5303 ^ v5234)
  t133 = (v5314 ^ v5307)
  t134 = (v5345 - v5124)
  t135 = (v5316 | v5247)
  t136 = concat(0x0, ((v5377 == 1) ? 0x1 : 0x0))
  t137 = (v5383 ^ v5381)
  t138 = (v5387 * v5381)
  t139 = (v5398 >> 0x3c)
  t140 = (v5407 >> 0x20)
  t141 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
  t142 = concat(0x0, (((v5377 == 1) ? 0x1 : 0x0) & 0x1))
  t143 = (v5416 ^ v5394)
  t144 = (v5430 * v5381)
  t145 = (v5437 ^ v5234)
  t146 = concat(0x0, ((v5463 == 1) ? 0x1 : 0x0))
  t147 = (v5475 ^ v5473)
  t148 = (v5477 * v5473)
  t149 = (v5488 >> 0x3c)
  t150 = (v5497 >> 0x20)
  t151 = (v5499 >> (zext<64>(extract<7:0>(v5490)) & 0x3f))
  t152 = zext<?>(v5514)
  t153 = zext<?>(v5517)
  t154 = (v5506 ^ v5484)
  t155 = (v5536 * v5473)
  t156 = (v5543 ^ v5234)
  t157 = (v5565 - v5124)
  t158 = (v5567 - v5368)
  t159 = (v5585 ^ v5583)
  t160 = (v5587 * v5583)
  t161 = (v5598 >> 0x3c)
  t162 = (v5607 >> 0x20)
  t163 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
  t164 = (v5623 + v5575)
  t165 = (v5616 ^ v5594)
  t166 = (v5633 * v5583)
  t167 = (v5646 ^ v5644)
  t168 = (v5648 * v5644)
  t169 = (v5659 >> 0x3c)
  t170 = (v5668 >> 0x20)
  t171 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
  t172 = (v5677 ^ v5655)
  t173 = (v5684 * v5644)
  t174 = (v5640 ^ v5691)
  t175 = (v5702 ^ v5695)
  t176 = (v5713 ^ v5711)
  t177 = (v5717 * v5711)
  t178 = (v5728 >> 0x3c)
  t179 = (v5737 >> 0x20)
  t180 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t181 = (v5746 ^ v5724)
  t182 = (v5753 * v5711)
  t183 = (v5760 ^ v5691)
  t184 = (v5771 ^ v5764)
  t185 = (v5625 * v5518)
  t186 = (v5368 + v5780)
  t187 = (v5806 + v5124)
  t188 = (v5827 - v5819)
  t189 = (v5773 | v5704)
  t190 = concat(extract<63:8>(v5704), ((v5859 == 1) ? 0x1 : 0x0))
  t191 = (v5865 ^ v5863)
  t192 = (v5880 * v5863)
  t193 = (v5891 >> 0x3c)
  t194 = (v5900 >> 0x20)
  t195 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
  t196 = concat(extract<63:8>(v5704), (((v5859 == 1) ? 0x1 : 0x0) & 0x1))
  t197 = (v5909 ^ v5887)
  t198 = (v5923 * v5863)
  t199 = (v5930 ^ v5691)
  t200 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
  t201 = (v5962 ^ v5960)
  t202 = (v5964 * v5960)
  t203 = (v5975 >> 0x3c)
  t204 = (v5984 >> 0x20)
  t205 = (v5986 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
  t206 = zext<?>(v6001)
  t207 = zext<?>(v6004)
  t208 = (v5993 ^ v5971)
  t209 = (v6023 * v5960)
  t210 = (v6030 ^ v5691)
  t211 = (v6052 - v5124)
  t212 = (v6054 - v5368)
  t213 = (v6062 - v5780)
  t214 = (v6070 - v5850)
  t215 = (v6088 + v6080)
  t216 = (v6090 * v6005)
  t217 = (v5850 + v6098)
  t218 = (v5819 + v6102)
  t219 = (v6127 ^ v6123)
  t220 = (v6129 * v6123)
  t221 = (v6140 >> 0x3c)
  t222 = (v6149 >> 0x20)
  t223 = (v6151 >> (zext<64>(extract<7:0>(v6142)) & 0x3f))
  t224 = (v6165 - v6115)
  t225 = (v6158 ^ v6136)
  t226 = (v6175 * v6123)
  t227 = (v6188 ^ v6186)
  t228 = (v6190 * v6186)
  t229 = (v6201 >> 0x3c)
  t230 = (v6210 >> 0x20)
  t231 = (v6212 >> (zext<64>(extract<7:0>(v6203)) & 0x3f))
  t232 = (v6219 ^ v6197)
  t233 = (v6226 * v6186)
  t234 = (v6233 ^ v6182)
  t235 = (v6244 ^ v6237)
  t236 = (v6255 ^ v6253)
  t237 = (v6257 * v6253)
  t238 = (v6268 >> 0x3c)
  t239 = (v6277 >> 0x20)
  t240 = (v6279 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
  t241 = (v6286 ^ v6264)
  t242 = (v6293 * v6253)
  t243 = (v6300 ^ v6182)
  t244 = (v6311 ^ v6304)
  t245 = (v6313 | v6246)
  t246 = concat(extract<63:8>(v6348), ((v6353 == 1) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v6348), (((v6353 == 1) ? 0x1 : 0x0) & 0x1))
  t248 = (v6366 ^ v6364)
  t249 = (v6368 * v6364)
  t250 = (v6379 >> 0x3c)
  t251 = (v6388 >> 0x20)
  t252 = (v6390 >> (zext<64>(extract<7:0>(v6381)) & 0x3f))
  t253 = (v6397 ^ v6375)
  t254 = (v6404 * v6364)
  t255 = (v6411 ^ v6182)
  t256 = concat(0x0, ((v6430 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v6454)
  t258 = zext<?>(v6457)
  t259 = (v6467 ^ v6465)
  t260 = (v6469 * v6465)
  t261 = (v6480 >> 0x3c)
  t262 = (v6489 >> 0x20)
  t263 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t264 = (v6498 ^ v6476)
  t265 = (v6505 * v6465)
  t266 = (v6512 ^ v6182)
  t267 = (v6516 - v5124)
  t268 = (v6523 - v5368)
  t269 = (v6531 - v6078)
  t270 = (v6539 - v5850)
  t271 = (v6547 - v6098)
  t272 = (v6555 - v6344)
  t273 = (v6571 + v6563)
  t274 = (v5124 + v2805)
  t275 = (v6581 + v5806)
  t276 = (v6589 + v6102)
  t277 = (v6597 + v6344)
  t278 = (v6573 * v6458)
  t279 = (v6605 + v6613)
  t280 = (v6636 - v6629)
  t281 = (v6638 + v6646)
  t282 = concat(extract<63:8>(v5850), 0xe4)
  t283 = (v6676 | v6005)
  t284 = (v6678 | v6696)
  t285 = (v6703 * v6648)
  t286 = (v6125 - v6721)
  t287 = (v6725 - v6629)
  t288 = (v6733 + v6646)
  t289 = (v6648 - v6749)
  t290 = (v6753 - v6721)
  t291 = (v6721 + v6629)
  t292 = (v6769 + v6749)
  t293 = (v6785 + v6777)
  t294 = (v6761 * v6458)
  t295 = (v6787 + v6806)
  t296 = (v6818 + v6617)
  t297 = (v6820 + 0x726de)
  t298 = (v6876 - v6874)
  t299 = (v6878 - v6867)
  t300 = (v6896 + v6894)
  t301 = zext<?>(v6924)
  t302 = concat(extract<63:8>(v6925), 0xe4)
  t303 = (v6898 * v6943)
  t304 = (v6916 + v6950)
  t305 = (v6986 - v6990)
  t306 = (v6992 * v6954)
  t307 = (v7000 + v6990)
  t308 = (v6990 - v7023)
  t309 = (v7033 | v5045)
  t310 = (v7042 * v7035)
  t311 = (v7050 * v7035)
  t312 = (v7035 * v7025)
  t313 = (v6988 - v7023)
  t314 = (v7023 + v7062)
  t315 = (v7066 - v7062)
  t316 = (v7025 - v7062)
  t317 = (v7074 + v7100)
  t318 = (v7090 - v7100)
  t319 = (v7168 * v7160)
  t320 = (v7187 - v7170)
  t321 = (v7203 + v7195)
  t322 = (v7213 - v3505)
  t323 = (v7215 + v7223)
  t324 = (v7233 - v7235)
  t325 = (v7245 - v7235)
  t326 = (v6696 * v7237)
  t327 = (v7235 + v7257)
  t328 = (v7247 - v7257)
  t329 = (v7237 - v7257)
  t330 = (v7307 + v7058)
  t331 = (v7309 - v7319)
  t332 = (v7342 + v7334)
  t333 = (v7344 * v7352)
  t334 = (v7334 - v7354)
  t335 = (v7377 + v7369)
  t336 = (v7379 * v7387)
  t337 = (v7369 - v7389)
  t338 = (v7412 + v7404)
  t339 = (v7422 | v7428)
  t340 = (v7255 * v7225)
  t341 = (v7441 - v7437)
  t342 = (v7443 * v7387)
  t343 = (v7225 - v7437)
  t344 = (v7466 - v7451)
  t345 = (v7474 * v7430)
  t346 = (v7486 * v7387)
  t347 = (v7299 - v7488)
  t348 = (v7503 * v7430)
  t349 = (v7414 * v7430)
  t350 = (v7430 | v7352)
  t351 = (v7530 | v7387)
  t352 = (v7123 * v7537)
  t353 = (v7544 + v7104)
  t354 = (v7580 - v7573)
  t355 = (v7590 + v7582)
  t356 = (v7592 * v6943)
  t357 = (v7606 + v7600)
  t358 = (v7160 - v7633)
  t359 = (v7635 - v7424)
  t360 = (v7643 * v7428)
  t361 = (v7655 + v7633)
  t362 = (v7663 + v7424)
  t363 = (v7679 + v7671)
  t364 = (v7681 + v7651)
  t365 = (v7437 + v3520)
  t366 = (v7708 + v7451)
  t367 = (v7716 + v7482)
  t368 = (v7743 + v7488)
  t369 = (v7511 + v7745)
  t370 = (v7796 * v7804)
  t371 = (v7810 - v7787)
  t372 = (v7812 - v7806)
  t373 = (v7830 + v7828)
  t374 = (v7806 + v7787)
  t375 = (v7848 + v7840)
  t376 = (v7832 * v7858)
  t377 = (v7850 + v7860)
  t378 = (v7883 + v5074)
  t379 = (v7885 * v5045)
  t380 = (v7897 + v5547)
  t381 = (v7907 - v7893)
  t382 = (v7899 + v7909)
  t383 = (v7917 * v7804)
  t384 = (v7933 + v7925)
  t385 = (v7948 + v7927)
  t386 = (v7940 - v7954)
  t387 = (v7970 + v7962)
  t388 = (v7972 * v7858)
  t389 = (v7893 + v7986)
  t390 = (v7994 + v7927)
  t391 = (v8002 + v7980)
  t392 = (v8029 + v6034)
  t393 = (v8031 * v6005)
  t394 = (v8039 + v7986)
  t395 = (v8043 + 0x164c0)
  t396 = (v7044 + v7950)
  t397 = (v8070 + v7319)
  t398 = (v8078 + v7354)
  t399 = (v8086 + v7389)
  t400 = (v8094 + v7515)
  t401 = (v8110 + v8102)
  t402 = (v8112 + v6822)
  t403 = (v8365 * v8363)
  t404 = (v8371 >> 0x20)
  t405 = (v8380 >> 0x3c)
  t406 = (v8373 >> (zext<64>(extract<7:0>(v8382)) & 0x3f))
  t407 = (v8389 ^ v8367)
  t408 = (v8396 * v8363)
  t409 = (v8403 ^ v8357)
  t410 = (v8414 * v8407)
  t411 = (v8420 ^ v8416)
  t412 = (v8422 * v8355)
  t413 = (v8433 * v8407)
  t414 = -(v8435)
  t415 = (v8451 * v8407)
  t416 = -(v8453)
  t417 = (v8469 * v8407)
  t418 = (v8475 ^ v8357)
  t419 = (v8477 ^ v8471)
  t420 = (v8359 * v8407)
  t421 = (v8511 - v8507)
  t422 = (v8597 * v8595)
  t423 = (v8603 >> 0x20)
  t424 = (v8612 >> 0x3c)
  t425 = (v8605 >> (zext<64>(extract<7:0>(v8614)) & 0x3f))
  t426 = (v8621 ^ v8599)
  t427 = (v8630 * v8595)
  t428 = (v8637 ^ v8591)
  t429 = (v8662 * v8641)
  t430 = -(v8664)
  t431 = (v8680 * v8641)
  t432 = (v8686 ^ v8591)
  t433 = (v8688 ^ v8682)
  t434 = (v8702 * v8641)
  t435 = (v8708 - v8704)
  t436 = (v8774 * v8772)
  t437 = (v8780 >> 0x20)
  t438 = (v8789 >> 0x3c)
  t439 = (v8782 >> (zext<64>(extract<7:0>(v8791)) & 0x3f))
  t440 = (v8798 ^ v8776)
  t441 = (v8805 * v8772)
  t442 = (v8812 ^ v8770)
  t443 = (v8823 * v8816)
  t444 = (v8829 ^ v8825)
  t445 = (v8838 * v8816)
  t446 = (v8844 ^ v8840)
  t447 = (v8853 * v8816)
  t448 = (v8859 ^ v8855)
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2050)
  t457 = extract<55:48>(v2050)
  t458 = extract<47:40>(v2050)
  t459 = extract<39:32>(v2050)
  t460 = extract<31:24>(v2050)
  t461 = extract<23:16>(v2050)
  t462 = extract<15:8>(v2050)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2058)
  t471 = extract<55:48>(v2058)
  t472 = extract<47:40>(v2058)
  t473 = extract<39:32>(v2058)
  t474 = extract<31:24>(v2058)
  t475 = extract<23:16>(v2058)
  t476 = extract<15:8>(v2058)
  t477 = extract<63:56>(v2056)
  t478 = extract<55:48>(v2056)
  t479 = extract<47:40>(v2056)
  t480 = extract<39:32>(v2056)
  t481 = extract<31:24>(v2056)
  t482 = extract<23:16>(v2056)
  t483 = extract<15:8>(v2056)
  t484 = extract<63:56>(v2051)
  t485 = extract<55:48>(v2051)
  t486 = extract<47:40>(v2051)
  t487 = extract<39:32>(v2051)
  t488 = extract<31:24>(v2051)
  t489 = extract<23:16>(v2051)
  t490 = extract<15:8>(v2051)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2055)
  t499 = extract<55:48>(v2055)
  t500 = extract<47:40>(v2055)
  t501 = extract<39:32>(v2055)
  t502 = extract<31:24>(v2055)
  t503 = extract<23:16>(v2055)
  t504 = extract<15:8>(v2055)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2403)
  t513 = extract<55:48>(v2403)
  t514 = extract<47:40>(v2403)
  t515 = extract<39:32>(v2403)
  t516 = extract<31:24>(v2403)
  t517 = extract<23:16>(v2403)
  t518 = extract<15:8>(v2403)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2049)
  t527 = extract<55:48>(v2049)
  t528 = extract<47:40>(v2049)
  t529 = extract<39:32>(v2049)
  t530 = extract<31:24>(v2049)
  t531 = extract<23:16>(v2049)
  t532 = extract<15:8>(v2049)
  t533 = extract<63:56>(v2818)
  t534 = extract<55:48>(v2818)
  t535 = extract<47:40>(v2818)
  t536 = extract<39:32>(v2818)
  t537 = extract<31:24>(v2818)
  t538 = extract<23:16>(v2818)
  t539 = extract<15:8>(v2818)
  t540 = extract<63:56>(v2995)
  t541 = extract<55:48>(v2995)
  t542 = extract<47:40>(v2995)
  t543 = extract<39:32>(v2995)
  t544 = extract<31:24>(v2995)
  t545 = extract<23:16>(v2995)
  t546 = extract<15:8>(v2995)
  t547 = extract<63:56>(v3008)
  t548 = extract<55:48>(v3008)
  t549 = extract<47:40>(v3008)
  t550 = extract<39:32>(v3008)
  t551 = extract<31:24>(v3008)
  t552 = extract<23:16>(v3008)
  t553 = extract<15:8>(v3008)
  t554 = extract<63:56>(v3023)
  t555 = extract<55:48>(v3023)
  t556 = extract<47:40>(v3023)
  t557 = extract<39:32>(v3023)
  t558 = extract<31:24>(v3023)
  t559 = extract<23:16>(v3023)
  t560 = extract<15:8>(v3023)
  t561 = extract<63:56>(v3051)
  t562 = extract<55:48>(v3051)
  t563 = extract<47:40>(v3051)
  t564 = extract<39:32>(v3051)
  t565 = extract<31:24>(v3051)
  t566 = extract<23:16>(v3051)
  t567 = extract<15:8>(v3051)
  t568 = extract<63:56>(v3064)
  t569 = extract<55:48>(v3064)
  t570 = extract<47:40>(v3064)
  t571 = extract<39:32>(v3064)
  t572 = extract<31:24>(v3064)
  t573 = extract<23:16>(v3064)
  t574 = extract<15:8>(v3064)
  t575 = extract<63:56>(v3049)
  t576 = extract<55:48>(v3049)
  t577 = extract<47:40>(v3049)
  t578 = extract<39:32>(v3049)
  t579 = extract<31:24>(v3049)
  t580 = extract<23:16>(v3049)
  t581 = extract<15:8>(v3049)
  t582 = extract<63:56>(v3327)
  t583 = extract<55:48>(v3327)
  t584 = extract<47:40>(v3327)
  t585 = extract<39:32>(v3327)
  t586 = extract<31:24>(v3327)
  t587 = extract<23:16>(v3327)
  t588 = extract<15:8>(v3327)
  t589 = extract<63:56>(v4160)
  t590 = extract<55:48>(v4160)
  t591 = extract<47:40>(v4160)
  t592 = extract<39:32>(v4160)
  t593 = extract<31:24>(v4160)
  t594 = extract<23:16>(v4160)
  t595 = extract<15:8>(v4160)
  t596 = (v4619 - v4626)
  t597 = (extract<31:0>(v4643) & extract<31:0>(v4566))
  t598 = (extract<31:0>(v5042) & 0x1)
  t599 = extract<63:56>(v5045)
  t600 = extract<55:48>(v5045)
  t601 = extract<47:40>(v5045)
  t602 = extract<39:32>(v5045)
  t603 = extract<31:24>(v5044)
  t604 = extract<23:16>(v5044)
  t605 = extract<15:8>(v5044)
  t606 = extract<63:56>(v5074)
  t607 = extract<55:48>(v5074)
  t608 = extract<47:40>(v5074)
  t609 = extract<39:32>(v5074)
  t610 = extract<31:24>(v5074)
  t611 = extract<23:16>(v5074)
  t612 = extract<15:8>(v5074)
  t613 = (v5441 - v5448)
  t614 = (((v5377 == 1) ? 0x1 : 0x0) & 0x1)
  t615 = zext<?>(v5513)
  t616 = (extract<31:0>(v5471) & v5514)
  t617 = extract<63:56>(v5518)
  t618 = extract<55:48>(v5518)
  t619 = extract<47:40>(v5518)
  t620 = extract<39:32>(v5518)
  t621 = extract<31:24>(v5517)
  t622 = extract<23:16>(v5517)
  t623 = extract<15:8>(v5517)
  t624 = extract<63:56>(v5547)
  t625 = extract<55:48>(v5547)
  t626 = extract<47:40>(v5547)
  t627 = extract<39:32>(v5547)
  t628 = extract<31:24>(v5547)
  t629 = extract<23:16>(v5547)
  t630 = extract<15:8>(v5547)
  t631 = extract<63:56>(v5368)
  t632 = extract<55:48>(v5368)
  t633 = extract<47:40>(v5368)
  t634 = extract<39:32>(v5368)
  t635 = extract<31:24>(v5368)
  t636 = extract<23:16>(v5368)
  t637 = extract<15:8>(v5368)
  t638 = extract<63:56>(v5806)
  t639 = extract<55:48>(v5806)
  t640 = extract<47:40>(v5806)
  t641 = extract<39:32>(v5806)
  t642 = extract<31:24>(v5806)
  t643 = extract<23:16>(v5806)
  t644 = extract<15:8>(v5806)
  t645 = extract<63:56>(v5715)
  t646 = extract<55:48>(v5715)
  t647 = extract<47:40>(v5715)
  t648 = extract<39:32>(v5715)
  t649 = extract<31:24>(v5715)
  t650 = extract<23:16>(v5715)
  t651 = extract<15:8>(v5715)
  t652 = (v5934 - v5941)
  t653 = (((v5859 == 1) ? 0x1 : 0x0) & 0x1)
  t654 = zext<?>(v6000)
  t655 = (extract<31:0>(v5958) & v6001)
  t656 = extract<63:56>(v6005)
  t657 = extract<55:48>(v6005)
  t658 = extract<47:40>(v6005)
  t659 = extract<39:32>(v6005)
  t660 = extract<31:24>(v6004)
  t661 = extract<23:16>(v6004)
  t662 = extract<15:8>(v6004)
  t663 = extract<63:56>(v6034)
  t664 = extract<55:48>(v6034)
  t665 = extract<47:40>(v6034)
  t666 = extract<39:32>(v6034)
  t667 = extract<31:24>(v6034)
  t668 = extract<23:16>(v6034)
  t669 = extract<15:8>(v6034)
  t670 = extract<63:56>(v6102)
  t671 = extract<55:48>(v6102)
  t672 = extract<47:40>(v6102)
  t673 = extract<39:32>(v6102)
  t674 = extract<31:24>(v6102)
  t675 = extract<23:16>(v6102)
  t676 = extract<15:8>(v6102)
  t677 = (v6415 - v6422)
  t678 = extract<63:56>(v6436)
  t679 = extract<55:48>(v6436)
  t680 = extract<47:40>(v6436)
  t681 = extract<39:32>(v6436)
  t682 = extract<31:24>(v6436)
  t683 = extract<23:16>(v6436)
  t684 = extract<15:8>(v6436)
  t685 = (((v6353 == 1) ? 0x1 : 0x0) & 0x1)
  t686 = zext<?>(v6453)
  t687 = (extract<31:0>(v6451) & v6454)
  t688 = extract<63:56>(v6678)
  t689 = extract<55:48>(v6678)
  t690 = extract<47:40>(v6678)
  t691 = extract<39:32>(v6678)
  t692 = extract<31:24>(v6678)
  t693 = extract<23:16>(v6678)
  t694 = extract<15:8>(v6678)
  t695 = extract<63:56>(v6703)
  t696 = extract<55:48>(v6703)
  t697 = extract<47:40>(v6703)
  t698 = extract<39:32>(v6703)
  t699 = extract<31:24>(v6703)
  t700 = extract<23:16>(v6703)
  t701 = extract<15:8>(v6703)
  t702 = extract<63:56>(v6458)
  t703 = extract<55:48>(v6458)
  t704 = extract<47:40>(v6458)
  t705 = extract<39:32>(v6458)
  t706 = extract<31:24>(v6457)
  t707 = extract<23:16>(v6457)
  t708 = extract<15:8>(v6457)
  t709 = extract<63:56>(v6822)
  t710 = extract<55:48>(v6822)
  t711 = extract<47:40>(v6822)
  t712 = extract<39:32>(v6822)
  t713 = extract<31:24>(v6822)
  t714 = extract<23:16>(v6822)
  t715 = extract<15:8>(v6822)
  t716 = extract<63:56>(v6810)
  t717 = extract<55:48>(v6810)
  t718 = extract<47:40>(v6810)
  t719 = extract<39:32>(v6810)
  t720 = extract<31:24>(v6810)
  t721 = extract<23:16>(v6810)
  t722 = extract<15:8>(v6810)
  t723 = extract<31:0>(v6658)
  t724 = extract<63:56>(v6943)
  t725 = extract<55:48>(v6943)
  t726 = extract<47:40>(v6943)
  t727 = extract<39:32>(v6943)
  t728 = extract<63:56>(v6967)
  t729 = extract<55:48>(v6967)
  t730 = extract<47:40>(v6967)
  t731 = extract<39:32>(v6967)
  t732 = extract<31:24>(v6967)
  t733 = extract<23:16>(v6967)
  t734 = extract<15:8>(v6967)
  t735 = extract<63:56>(v7004)
  t736 = extract<55:48>(v7004)
  t737 = extract<47:40>(v7004)
  t738 = extract<39:32>(v7004)
  t739 = extract<31:24>(v7004)
  t740 = extract<23:16>(v7004)
  t741 = extract<15:8>(v7004)
  t742 = extract<63:56>(v7104)
  t743 = extract<55:48>(v7104)
  t744 = extract<47:40>(v7104)
  t745 = extract<39:32>(v7104)
  t746 = extract<31:24>(v7104)
  t747 = extract<23:16>(v7104)
  t748 = extract<15:8>(v7104)
  t749 = extract<63:56>(v7170)
  t750 = extract<55:48>(v7170)
  t751 = extract<47:40>(v7170)
  t752 = extract<39:32>(v7170)
  t753 = extract<31:24>(v7170)
  t754 = extract<23:16>(v7170)
  t755 = extract<15:8>(v7170)
  t756 = extract<63:56>(v7261)
  t757 = extract<55:48>(v7261)
  t758 = extract<47:40>(v7261)
  t759 = extract<39:32>(v7261)
  t760 = extract<31:24>(v7261)
  t761 = extract<23:16>(v7261)
  t762 = extract<15:8>(v7261)
  t763 = extract<63:56>(v7280)
  t764 = extract<55:48>(v7280)
  t765 = extract<47:40>(v7280)
  t766 = extract<39:32>(v7280)
  t767 = extract<31:24>(v7280)
  t768 = extract<23:16>(v7280)
  t769 = extract<15:8>(v7280)
  t770 = extract<63:56>(v7319)
  t771 = extract<55:48>(v7319)
  t772 = extract<47:40>(v7319)
  t773 = extract<39:32>(v7319)
  t774 = extract<31:24>(v7319)
  t775 = extract<23:16>(v7319)
  t776 = extract<15:8>(v7319)
  t777 = extract<63:56>(v7354)
  t778 = extract<55:48>(v7354)
  t779 = extract<47:40>(v7354)
  t780 = extract<39:32>(v7354)
  t781 = extract<31:24>(v7354)
  t782 = extract<23:16>(v7354)
  t783 = extract<15:8>(v7354)
  t784 = extract<63:56>(v7389)
  t785 = extract<55:48>(v7389)
  t786 = extract<47:40>(v7389)
  t787 = extract<39:32>(v7389)
  t788 = extract<31:24>(v7389)
  t789 = extract<23:16>(v7389)
  t790 = extract<15:8>(v7389)
  t791 = extract<63:56>(v7451)
  t792 = extract<55:48>(v7451)
  t793 = extract<47:40>(v7451)
  t794 = extract<39:32>(v7451)
  t795 = extract<31:24>(v7451)
  t796 = extract<23:16>(v7451)
  t797 = extract<15:8>(v7451)
  t798 = extract<63:56>(v7488)
  t799 = extract<55:48>(v7488)
  t800 = extract<47:40>(v7488)
  t801 = extract<39:32>(v7488)
  t802 = extract<31:24>(v7488)
  t803 = extract<23:16>(v7488)
  t804 = extract<15:8>(v7488)
  t805 = extract<63:56>(v7515)
  t806 = extract<55:48>(v7515)
  t807 = extract<47:40>(v7515)
  t808 = extract<39:32>(v7515)
  t809 = extract<31:24>(v7515)
  t810 = extract<23:16>(v7515)
  t811 = extract<15:8>(v7515)
  t812 = extract<63:56>(v7548)
  t813 = extract<55:48>(v7548)
  t814 = extract<47:40>(v7548)
  t815 = extract<39:32>(v7548)
  t816 = extract<31:24>(v7548)
  t817 = extract<23:16>(v7548)
  t818 = extract<15:8>(v7548)
  t819 = extract<63:56>(v7614)
  t820 = extract<55:48>(v7614)
  t821 = extract<47:40>(v7614)
  t822 = extract<39:32>(v7614)
  t823 = extract<31:24>(v7614)
  t824 = extract<23:16>(v7614)
  t825 = extract<15:8>(v7614)
  t826 = extract<63:56>(v7689)
  t827 = extract<55:48>(v7689)
  t828 = extract<47:40>(v7689)
  t829 = extract<39:32>(v7689)
  t830 = extract<31:24>(v7689)
  t831 = extract<23:16>(v7689)
  t832 = extract<15:8>(v7689)
  t833 = extract<63:56>(v7724)
  t834 = extract<55:48>(v7724)
  t835 = extract<47:40>(v7724)
  t836 = extract<39:32>(v7724)
  t837 = extract<31:24>(v7724)
  t838 = extract<23:16>(v7724)
  t839 = extract<15:8>(v7724)
  t840 = extract<63:56>(v7753)
  t841 = extract<55:48>(v7753)
  t842 = extract<47:40>(v7753)
  t843 = extract<39:32>(v7753)
  t844 = extract<31:24>(v7753)
  t845 = extract<23:16>(v7753)
  t846 = extract<15:8>(v7753)
  t847 = extract<63:56>(v7772)
  t848 = extract<55:48>(v7772)
  t849 = extract<47:40>(v7772)
  t850 = extract<39:32>(v7772)
  t851 = extract<31:24>(v7772)
  t852 = extract<23:16>(v7772)
  t853 = extract<15:8>(v7772)
  t854 = extract<63:56>(v7864)
  t855 = extract<55:48>(v7864)
  t856 = extract<47:40>(v7864)
  t857 = extract<39:32>(v7864)
  t858 = extract<31:24>(v7864)
  t859 = extract<23:16>(v7864)
  t860 = extract<15:8>(v7864)
  t861 = extract<63:56>(v8010)
  t862 = extract<55:48>(v8010)
  t863 = extract<47:40>(v8010)
  t864 = extract<39:32>(v8010)
  t865 = extract<31:24>(v8010)
  t866 = extract<23:16>(v8010)
  t867 = extract<15:8>(v8010)
  t868 = extract<63:56>(v8051)
  t869 = extract<55:48>(v8051)
  t870 = extract<47:40>(v8051)
  t871 = extract<39:32>(v8051)
  t872 = extract<31:24>(v8051)
  t873 = extract<23:16>(v8051)
  t874 = extract<15:8>(v8051)
  t875 = extract<63:56>(v8192)
  t876 = extract<55:48>(v8192)
  t877 = extract<47:40>(v8192)
  t878 = extract<39:32>(v8192)
  t879 = extract<31:24>(v8192)
  t880 = extract<23:16>(v8192)
  t881 = extract<15:8>(v8192)
  t882 = extract<63:56>(v8168)
  t883 = extract<55:48>(v8168)
  t884 = extract<47:40>(v8168)
  t885 = extract<39:32>(v8168)
  t886 = extract<31:24>(v8168)
  t887 = extract<23:16>(v8168)
  t888 = extract<15:8>(v8168)
  t889 = extract<63:56>(v8190)
  t890 = extract<55:48>(v8190)
  t891 = extract<47:40>(v8190)
  t892 = extract<39:32>(v8190)
  t893 = extract<31:24>(v8190)
  t894 = extract<23:16>(v8190)
  t895 = extract<15:8>(v8190)
  t896 = extract<63:56>(v8176)
  t897 = extract<55:48>(v8176)
  t898 = extract<47:40>(v8176)
  t899 = extract<39:32>(v8176)
  t900 = extract<31:24>(v8176)
  t901 = extract<23:16>(v8176)
  t902 = extract<15:8>(v8176)
  t903 = extract<63:56>(v8208)
  t904 = extract<55:48>(v8208)
  t905 = extract<47:40>(v8208)
  t906 = extract<39:32>(v8208)
  t907 = extract<31:24>(v8208)
  t908 = extract<23:16>(v8208)
  t909 = extract<15:8>(v8208)
  t910 = extract<63:56>(v8198)
  t911 = extract<55:48>(v8198)
  t912 = extract<47:40>(v8198)
  t913 = extract<39:32>(v8198)
  t914 = extract<31:24>(v8198)
  t915 = extract<23:16>(v8198)
  t916 = extract<15:8>(v8198)
  t917 = extract<63:56>(v8206)
  t918 = extract<55:48>(v8206)
  t919 = extract<47:40>(v8206)
  t920 = extract<39:32>(v8206)
  t921 = extract<31:24>(v8206)
  t922 = extract<23:16>(v8206)
  t923 = extract<15:8>(v8206)
  t924 = extract<63:56>(v8212)
  t925 = extract<55:48>(v8212)
  t926 = extract<47:40>(v8212)
  t927 = extract<39:32>(v8212)
  t928 = extract<31:24>(v8212)
  t929 = extract<23:16>(v8212)
  t930 = extract<15:8>(v8212)
  t931 = extract<63:56>(v8429)
  t932 = extract<55:48>(v8429)
  t933 = extract<47:40>(v8429)
  t934 = extract<39:32>(v8429)
  t935 = extract<31:24>(v8429)
  t936 = extract<23:16>(v8429)
  t937 = extract<15:8>(v8429)
  t938 = extract<63:56>(v8340)
  t939 = extract<55:48>(v8340)
  t940 = extract<47:40>(v8340)
  t941 = extract<39:32>(v8340)
  t942 = extract<31:24>(v8340)
  t943 = extract<23:16>(v8340)
  t944 = extract<15:8>(v8340)
  t945 = extract<63:56>(v8338)
  t946 = extract<55:48>(v8338)
  t947 = extract<47:40>(v8338)
  t948 = extract<39:32>(v8338)
  t949 = extract<31:24>(v8338)
  t950 = extract<23:16>(v8338)
  t951 = extract<15:8>(v8338)
  t952 = extract<63:56>(v8357)
  t953 = extract<55:48>(v8357)
  t954 = extract<47:40>(v8357)
  t955 = extract<39:32>(v8357)
  t956 = extract<31:24>(v8357)
  t957 = extract<23:16>(v8357)
  t958 = extract<15:8>(v8357)
  t959 = extract<63:56>(v8591)
  t960 = extract<55:48>(v8591)
  t961 = extract<47:40>(v8591)
  t962 = extract<39:32>(v8591)
  t963 = extract<31:24>(v8591)
  t964 = extract<23:16>(v8591)
  t965 = extract<15:8>(v8591)
  t966 = extract<63:56>(v8641)
  t967 = extract<55:48>(v8641)
  t968 = extract<47:40>(v8641)
  t969 = extract<39:32>(v8641)
  t970 = extract<31:24>(v8641)
  t971 = extract<23:16>(v8641)
  t972 = extract<15:8>(v8641)
  t973 = (v8846 & v8831)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14247975a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141364ba8: mov rbp, rsp
    rbp = v2783;

    // 0x141364bb2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141364bbd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141364bc6: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141364bce: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x141364bed: mov rcx, rbx
    rcx = v2846;

    // 0x141364c23: mov rcx, rax
    rcx = v2905;

    // 0x141364c5c: imul rdi, r8
    rdi = v2866;

    // 0x141364c66: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141364c6f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141364c7b: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141364c83: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141364c92: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141364c9e: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x141364ca6: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141364cb2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141364cbe: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x141364ce5: mov rdi, rbx
    rdi = v2846;

    // 0x141364cf8: imul r10, r8
    r10 = v3124;

    // 0x141364d1d: mov r10, rbx
    r10 = v2846;

    // 0x141364d30: imul rdi, r8
    rdi = v3186;

    // 0x141364d7d: imul r14, rcx
    r14 = v3258;

    // 0x141364d91: mov rsi, r15
    rsi = v3049;

    // 0x141364d94: sub rdi, r15
    rdi = t1;

    // 0x141364da1: add r10, rdi
    r10 = t2;

    // 0x141364da4: imul r10, rcx
    r10 = v3315;

    // 0x141364da8: add r10, r15
    r10 = t3;

    // 0x141364de2: imul rdi, r8
    rdi = v3389;

    // 0x141364e20: mov r15, rax
    r15 = v3441;

    // 0x141364e47: imul r12, rcx
    r12 = v3471;

    // 0x141364e4e: imul r10, rcx
    r10 = v3422;

    // 0x141364e6d: mov r12, r14
    r12 = v3520;

    // 0x141364e88: mov r10, r13
    r10 = v3021;

    // 0x141364eaf: imul r14, r8
    r14 = v3610;

    // 0x141364edc: imul r10, rcx
    r10 = v3657;

    // 0x141364efd: imul rdx, rcx
    rdx = v3722;

    // 0x141364f12: mov rdx, r11
    rdx = v2831;

    // 0x141364f15: mov rax, r11
    rax = v2831;

    // 0x141364f38: imul r8, rcx
    r8 = v3786;

    // 0x141364f7c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2937;

    // 0x141364f80: imul r8, r12
    r8 = v3841;

    // 0x141364f84: sub rsi, r15
    rsi = t4;

    // 0x141364f8b: sub rsi, r8
    rsi = t5;

    // 0x141364f91: mov r11, qword ptr [rbp - 0x10]
    r11 = v2905;

    // 0x141364f95: imul rsi, r11
    rsi = v3882;

    // 0x141364f99: add rdx, rsi
    rdx = t6;

    // 0x141364f9c: sub rdi, rsi
    rdi = t7;

    // 0x141364fa9: add rsi, rdi
    rsi = t8;

    // 0x141364fe0: imul r10, r11
    r10 = v3977;

    // 0x141365017: imul r14, rcx
    r14 = v4016;

    // 0x14136501e: imul rsi, rcx
    rsi = v3922;

    // 0x141365037: mov rsi, rbx
    rsi = v2846;

    // 0x141365055: imul rdi, rcx
    rdi = v4109;

    // 0x14136505f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3370;

    // 0x141365070: add rdi, qword ptr [rsi + rdx]
    rdi = t9;

    // 0x141365085: mov rdx, rbx
    rdx = v2846;

    // 0x141365098: imul rdi, rcx
    rdi = v4200;

    // 0x1413650c6: imul rdx, rcx
    rdx = v4258;

    // 0x1413650de: mov r11, qword ptr [rbp - 0x28]
    r11 = v3051;

    // 0x1413650e2: mov rdi, r11
    rdi = v4299;

    // 0x1413650e5: xor rdi, rdx
    rdi = t10;

    // 0x1413650e8: imul rdi, rdx
    rdi = t11;

    // 0x1413650ec: mov rcx, rdi
    rcx = v4310;

    // 0x1413650ef: shr rcx, 0x3c
    rcx = t12;

    // 0x1413650f3: mov rax, rdi
    rax = v4310;

    // 0x1413650f6: shr rax, 0x20
    rax = t13;

    // 0x1413650fa: shr rax, cl
    rax = t14;

    // 0x141365107: mov r10, r11
    r10 = v4299;

    // 0x14136510a: xor r10, r8
    r10 = t15;

    // 0x14136510d: imul r10, r8
    r10 = t16;

    // 0x141365111: mov rcx, r10
    rcx = v4350;

    // 0x141365114: shr rcx, 0x3c
    rcx = t17;

    // 0x141365118: mov r14, r10
    r14 = v4350;

    // 0x14136511b: shr r14, 0x20
    r14 = t18;

    // 0x14136511f: shr r14, cl
    r14 = t19;

    // 0x141365122: xor rax, rdi
    rax = t20;

    // 0x141365125: imul rax, rdx
    rax = t21;

    // 0x141365129: xor r14, r10
    r14 = t22;

    // 0x14136512c: imul r14, r8
    r14 = t23;

    // 0x141365130: xor r14, rax
    r14 = t24;

    // 0x14136513d: add rdx, r14
    rdx = t25;

    // 0x14136514a: mov r8, r11
    r8 = v4299;

    // 0x14136514d: xor r8, rdi
    r8 = t26;

    // 0x141365150: imul r8, rdi
    r8 = t27;

    // 0x141365154: mov rcx, r8
    rcx = v4429;

    // 0x141365157: shr rcx, 0x3c
    rcx = t28;

    // 0x14136515b: mov r10, r8
    r10 = v4429;

    // 0x14136515e: shr r10, 0x20
    r10 = t29;

    // 0x141365162: shr r10, cl
    r10 = t30;

    // 0x141365165: xor r10, r8
    r10 = t31;

    // 0x141365168: imul r10, rdi
    r10 = t32;

    // 0x14136516c: xor r10, rax
    r10 = t33;

    // 0x141365179: xor r8, r10
    r8 = t34;

    // 0x141365186: mov r10, r11
    r10 = v4299;

    // 0x141365189: xor r10, rdi
    r10 = t35;

    // 0x14136518c: imul r10, rdi
    r10 = t36;

    // 0x141365190: mov rcx, r10
    rcx = v4496;

    // 0x141365193: shr rcx, 0x3c
    rcx = t37;

    // 0x141365197: mov r14, r10
    r14 = v4496;

    // 0x14136519a: shr r14, 0x20
    r14 = t38;

    // 0x14136519e: shr r14, cl
    r14 = t39;

    // 0x1413651a1: xor r14, r10
    r14 = t40;

    // 0x1413651a4: imul r14, rdi
    r14 = t41;

    // 0x1413651a8: xor r14, rax
    r14 = t42;

    // 0x1413651b5: xor rcx, r14
    rcx = t43;

    // 0x1413651ba: or rcx, r8
    rcx = t44;

    // 0x1413651bd: sete dil
    rdi = t45;

    // 0x1413651cb: mov r10, r11
    r10 = v4299;

    // 0x1413651ce: xor r10, r8
    r10 = t46;

    // 0x1413651d1: imul r10, r8
    r10 = t47;

    // 0x1413651d5: mov rcx, r10
    rcx = v4579;

    // 0x1413651d8: shr rcx, 0x3c
    rcx = t48;

    // 0x1413651dc: mov r14, r10
    r14 = v4579;

    // 0x1413651df: shr r14, 0x20
    r14 = t49;

    // 0x1413651e3: shr r14, cl
    r14 = t50;

    // 0x1413651e6: xor r14, r10
    r14 = t51;

    // 0x1413651e9: imul r14, r8
    r14 = t52;

    // 0x1413651ed: xor r14, rax
    r14 = t53;

    // 0x1413651ff: sete al
    rax = t54;

    // 0x141365202: and eax, edi
    rax = t55;

    // 0x141365204: imul rax, rdx
    rax = t56;

    // 0x141365225: mov r11, qword ptr [rbp - 0x30]
    r11 = v2818;

    // 0x141365229: mov rdx, r11
    rdx = v4678;

    // 0x14136522c: xor rdx, r10
    rdx = t57;

    // 0x14136522f: imul rdx, r10
    rdx = t58;

    // 0x141365233: mov rcx, rdx
    rcx = v4689;

    // 0x141365236: shr rcx, 0x3c
    rcx = t59;

    // 0x14136523a: mov r8, rdx
    r8 = v4689;

    // 0x14136523d: shr r8, 0x20
    r8 = t60;

    // 0x141365241: shr r8, cl
    r8 = t61;

    // 0x141365244: xor r8, rdx
    r8 = t62;

    // 0x141365251: mov r15, r11
    r15 = v4678;

    // 0x141365254: xor r15, r14
    r15 = t63;

    // 0x141365257: imul r15, r14
    r15 = t64;

    // 0x14136525b: mov rcx, r15
    rcx = v4736;

    // 0x14136525e: shr rcx, 0x3c
    rcx = t65;

    // 0x141365262: mov rdx, r15
    rdx = v4736;

    // 0x141365265: shr rdx, 0x20
    rdx = t66;

    // 0x141365269: shr rdx, cl
    rdx = t67;

    // 0x14136526c: imul r8, r10
    r8 = t68;

    // 0x141365270: xor rdx, r15
    rdx = t69;

    // 0x141365273: imul rdx, r14
    rdx = t70;

    // 0x141365277: xor r8, rdx
    r8 = t71;

    // 0x141365284: mov r14, r11
    r14 = v4678;

    // 0x141365287: xor r14, r10
    r14 = t72;

    // 0x14136528a: imul r14, r10
    r14 = t73;

    // 0x14136528e: mov rcx, r14
    rcx = v4798;

    // 0x141365291: shr rcx, 0x3c
    rcx = t74;

    // 0x141365295: mov r15, r14
    r15 = v4798;

    // 0x141365298: shr r15, 0x20
    r15 = t75;

    // 0x14136529c: shr r15, cl
    r15 = t76;

    // 0x1413652a9: xor rcx, r8
    rcx = t77;

    // 0x1413652ac: xor r15, r14
    r15 = t78;

    // 0x1413652af: imul r15, r10
    r15 = t79;

    // 0x1413652b3: xor r15, rdx
    r15 = t80;

    // 0x1413652c0: xor r10, r15
    r10 = t81;

    // 0x1413652c3: or r10, rcx
    r10 = t82;

    // 0x1413652d0: mov r14, r11
    r14 = v4678;

    // 0x1413652d3: xor r14, r8
    r14 = t83;

    // 0x1413652d6: imul r14, r8
    r14 = t84;

    // 0x1413652da: mov rcx, r14
    rcx = v4881;

    // 0x1413652dd: shr rcx, 0x3c
    rcx = t85;

    // 0x1413652e1: mov r15, r14
    r15 = v4881;

    // 0x1413652e4: shr r15, 0x20
    r15 = t86;

    // 0x1413652e8: shr r15, cl
    r15 = t87;

    // 0x1413652eb: xor r15, r14
    r15 = t88;

    // 0x1413652ee: imul r15, r8
    r15 = t89;

    // 0x1413652f2: xor r15, rdx
    r15 = t90;

    // 0x1413652ff: xor rcx, r15
    rcx = t91;

    // 0x141365310: mov r13, r9
    r13 = v2833;

    // 0x141365327: sub r8, rax
    r8 = t92;

    // 0x14136532a: imul r8, r14
    r8 = v4974;

    // 0x141365331: or rcx, r10
    rcx = t93;

    // 0x141365334: sete r9b
    r9 = t94;

    // 0x141365342: mov r14, r11
    r14 = v4678;

    // 0x141365345: xor r14, r10
    r14 = t95;

    // 0x141365348: imul r14, r10
    r14 = t96;

    // 0x14136534c: mov rcx, r14
    rcx = v5013;

    // 0x14136534f: shr rcx, 0x3c
    rcx = t97;

    // 0x141365353: mov r11, r14
    r11 = v5013;

    // 0x141365356: shr r11, 0x20
    r11 = t98;

    // 0x14136535a: shr r11, cl
    r11 = t99;

    // 0x14136535d: mov rcx, r9
    rcx = v5000;

    // 0x141365360: and ecx, edi
    rcx = t100;

    // 0x141365369: xor r11, r14
    r11 = t101;

    // 0x14136536c: imul r11, r10
    r11 = t102;

    // 0x141365370: xor r11, rdx
    r11 = t103;

    // 0x14136537a: add r8, rax
    r8 = t104;

    // 0x14136537d: mov rax, r11
    rax = v5074;

    // 0x141365380: sub rax, r8
    rax = t105;

    // 0x14136538d: add r9, rax
    r9 = t106;

    // 0x141365390: imul r9, rcx
    r9 = t107;

    // 0x141365394: add r9, r8
    r9 = t108;

    // 0x1413653a1: mov rax, qword ptr [rbp - 0x48]
    rax = v3064;

    // 0x1413653a5: mov r10, rax
    r10 = v5134;

    // 0x1413653a8: xor r10, r8
    r10 = t109;

    // 0x1413653ab: imul r10, r8
    r10 = t110;

    // 0x1413653af: mov rcx, r10
    rcx = v5145;

    // 0x1413653b2: shr rcx, 0x3c
    rcx = t111;

    // 0x1413653b6: mov rdi, r10
    rdi = v5145;

    // 0x1413653b9: shr rdi, 0x20
    rdi = t112;

    // 0x1413653bd: shr rdi, cl
    rdi = t113;

    // 0x1413653ca: mov r15, rax
    r15 = v5134;

    // 0x1413653cd: mov rdx, rax
    rdx = v5134;

    // 0x1413653d0: xor r15, r14
    r15 = t114;

    // 0x1413653d3: imul r15, r14
    r15 = t115;

    // 0x1413653d7: mov rcx, r15
    rcx = v5187;

    // 0x1413653da: shr rcx, 0x3c
    rcx = t116;

    // 0x1413653de: mov rax, r15
    rax = v5187;

    // 0x1413653e1: shr rax, 0x20
    rax = t117;

    // 0x1413653e5: shr rax, cl
    rax = t118;

    // 0x1413653e8: xor rdi, r10
    rdi = t119;

    // 0x1413653eb: imul rdi, r8
    rdi = t120;

    // 0x1413653ef: xor rax, r15
    rax = t121;

    // 0x1413653f2: imul rax, r14
    rax = t122;

    // 0x1413653f6: xor rdi, rax
    rdi = t123;

    // 0x141365403: xor r8, rdi
    r8 = t124;

    // 0x141365410: mov r15, rdx
    r15 = v5178;

    // 0x141365413: mov r10, rdx
    r10 = v5178;

    // 0x141365416: xor r10, rdi
    r10 = t125;

    // 0x141365419: imul r10, rdi
    r10 = t126;

    // 0x14136541d: mov rcx, r10
    rcx = v5267;

    // 0x141365420: shr rcx, 0x3c
    rcx = t127;

    // 0x141365424: mov r14, r10
    r14 = v5267;

    // 0x141365427: shr r14, 0x20
    r14 = t128;

    // 0x14136542b: shr r14, cl
    r14 = t129;

    // 0x14136542e: xor r14, r10
    r14 = t130;

    // 0x141365431: imul r14, rdi
    r14 = t131;

    // 0x141365435: xor r14, rax
    r14 = t132;

    // 0x141365442: xor rcx, r14
    rcx = t133;

    // 0x14136544f: mov rdx, r12
    rdx = v3866;

    // 0x14136545f: sub rbx, r9
    rbx = t134;

    // 0x14136546d: imul rbx, rdi
    rbx = v5347;

    // 0x141365471: or rcx, r8
    rcx = t135;

    // 0x141365474: sete dil
    rdi = t136;

    // 0x141365482: mov r14, r15
    r14 = v5256;

    // 0x141365485: mov r11, r15
    r11 = v5256;

    // 0x141365488: xor r14, r8
    r14 = t137;

    // 0x14136548b: imul r14, r8
    r14 = t138;

    // 0x14136548f: mov rcx, r14
    rcx = v5394;

    // 0x141365492: shr rcx, 0x3c
    rcx = t139;

    // 0x141365496: mov r15, r14
    r15 = v5394;

    // 0x141365499: shr r15, 0x20
    r15 = t140;

    // 0x14136549d: shr r15, cl
    r15 = t141;

    // 0x1413654a0: and dil, dl
    rdi = t142;

    // 0x1413654a3: xor r15, r14
    r15 = t143;

    // 0x1413654a6: imul r15, r8
    r15 = t144;

    // 0x1413654aa: xor r15, rax
    r15 = t145;

    // 0x1413654c6: mov r14, qword ptr [rcx + rsi]
    r14 = v3051;

    // 0x1413654ca: sete dl
    rdx = t146;

    // 0x1413654cd: mov r10, rdx
    r10 = v5469;

    // 0x1413654da: mov r8, r11
    r8 = v5385;

    // 0x1413654dd: xor r8, rsi
    r8 = t147;

    // 0x1413654e0: imul r8, rsi
    r8 = t148;

    // 0x1413654e4: mov rcx, r8
    rcx = v5484;

    // 0x1413654e7: shr rcx, 0x3c
    rcx = t149;

    // 0x1413654eb: mov rdx, r8
    rdx = v5484;

    // 0x1413654ee: shr rdx, 0x20
    rdx = t150;

    // 0x1413654f2: shr rdx, cl
    rdx = t151;

    // 0x1413654f5: movzx ecx, dil
    rcx = t152;

    // 0x1413654f9: and r10d, ecx
    r10 = t153;

    // 0x141365503: xor rdx, r8
    rdx = t154;

    // 0x141365506: imul rdx, rsi
    rdx = t155;

    // 0x14136550a: xor rdx, rax
    rdx = t156;

    // 0x141365514: mov rax, rdx
    rax = v5547;

    // 0x141365517: sub rax, r9
    rax = t157;

    // 0x14136551a: sub rax, rbx
    rax = t158;

    // 0x141365527: mov r8, r14
    r8 = v5467;

    // 0x14136552a: xor r8, rsi
    r8 = t159;

    // 0x14136552d: imul r8, rsi
    r8 = t160;

    // 0x141365531: mov rcx, r8
    rcx = v5594;

    // 0x141365534: shr rcx, 0x3c
    rcx = t161;

    // 0x141365538: mov rdi, r8
    rdi = v5594;

    // 0x14136553b: shr rdi, 0x20
    rdi = t162;

    // 0x14136553f: shr rdi, cl
    rdi = t163;

    // 0x14136554c: add r11, rax
    r11 = t164;

    // 0x14136554f: xor rdi, r8
    rdi = t165;

    // 0x141365552: imul rdi, rsi
    rdi = t166;

    // 0x141365560: mov r8, r14
    r8 = v5467;

    // 0x141365563: xor r8, rsi
    r8 = t167;

    // 0x141365566: imul r8, rsi
    r8 = t168;

    // 0x14136556a: mov rcx, r8
    rcx = v5655;

    // 0x14136556d: shr rcx, 0x3c
    rcx = t169;

    // 0x141365571: mov rax, r8
    rax = v5655;

    // 0x141365574: shr rax, 0x20
    rax = t170;

    // 0x141365578: shr rax, cl
    rax = t171;

    // 0x14136557b: xor rax, r8
    rax = t172;

    // 0x14136557e: imul rax, rsi
    rax = t173;

    // 0x141365582: xor rdi, rax
    rdi = t174;

    // 0x14136558f: xor rsi, rdi
    rsi = t175;

    // 0x14136559c: mov r8, r14
    r8 = v5467;

    // 0x14136559f: mov r12, r14
    r12 = v5467;

    // 0x1413655a2: xor r8, rdi
    r8 = t176;

    // 0x1413655a5: imul r8, rdi
    r8 = t177;

    // 0x1413655a9: mov rcx, r8
    rcx = v5724;

    // 0x1413655ac: shr rcx, 0x3c
    rcx = t178;

    // 0x1413655b0: mov r14, r8
    r14 = v5724;

    // 0x1413655b3: shr r14, 0x20
    r14 = t179;

    // 0x1413655b7: shr r14, cl
    r14 = t180;

    // 0x1413655ba: xor r14, r8
    r14 = t181;

    // 0x1413655bd: imul r14, rdi
    r14 = t182;

    // 0x1413655c1: xor r14, rax
    r14 = t183;

    // 0x1413655ce: xor rcx, r14
    rcx = t184;

    // 0x1413655d1: imul r11, r10
    r11 = t185;

    // 0x1413655d8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2905;

    // 0x1413655e6: lea rdi, [rbx + r11]
    rdi = t186;

    // 0x1413655f1: add rdi, r9
    rdi = t187;

    // 0x1413655fe: sub r10, rdi
    r10 = t188;

    // 0x141365609: imul r10, r8
    r10 = v5829;

    // 0x14136560d: or rcx, rsi
    rcx = t189;

    // 0x141365610: sete sil
    rsi = t190;

    // 0x14136561e: mov r15, r12
    r15 = v5715;

    // 0x141365621: mov r13, r12
    r13 = v5715;

    // 0x141365628: xor r15, r14
    r15 = t191;

    // 0x14136562b: imul r15, r14
    r15 = t192;

    // 0x14136562f: mov rcx, r15
    rcx = v5887;

    // 0x141365632: shr rcx, 0x3c
    rcx = t193;

    // 0x141365636: mov r12, r15
    r12 = v5887;

    // 0x141365639: shr r12, 0x20
    r12 = t194;

    // 0x14136563d: shr r12, cl
    r12 = t195;

    // 0x141365640: and sil, dl
    rsi = t196;

    // 0x141365643: xor r12, r15
    r12 = t197;

    // 0x141365646: imul r12, r14
    r12 = t198;

    // 0x14136564a: xor r12, rax
    r12 = t199;

    // 0x14136565c: sete dl
    rdx = t200;

    // 0x141365669: mov r15, r13
    r15 = v5867;

    // 0x14136566c: xor r15, r14
    r15 = t201;

    // 0x14136566f: imul r15, r14
    r15 = t202;

    // 0x141365673: mov rcx, r15
    rcx = v5971;

    // 0x141365676: shr rcx, 0x3c
    rcx = t203;

    // 0x14136567a: mov r12, r15
    r12 = v5971;

    // 0x14136567d: shr r12, 0x20
    r12 = t204;

    // 0x141365681: shr r12, cl
    r12 = t205;

    // 0x141365684: movzx ecx, sil
    rcx = t206;

    // 0x141365688: and edx, ecx
    rdx = t207;

    // 0x141365691: xor r12, r15
    r12 = t208;

    // 0x141365694: imul r12, r14
    r12 = t209;

    // 0x141365698: xor r12, rax
    r12 = t210;

    // 0x1413656a2: mov rax, r12
    rax = v6034;

    // 0x1413656a5: sub rax, r9
    rax = t211;

    // 0x1413656a8: sub rax, rbx
    rax = t212;

    // 0x1413656ab: sub rax, r11
    rax = t213;

    // 0x1413656ae: mov r12, r11
    r12 = v5780;

    // 0x1413656b1: sub rax, r10
    rax = t214;

    // 0x1413656be: add rsi, rax
    rsi = t215;

    // 0x1413656c1: imul rsi, rdx
    rsi = t216;

    // 0x1413656c5: lea rax, [r10 + rsi]
    rax = t217;

    // 0x1413656cd: add rdi, rax
    rdi = t218;

    // 0x1413656da: mov r11, qword ptr [rbp - 0x28]
    r11 = v3051;

    // 0x1413656de: mov r15, r11
    r15 = v6125;

    // 0x1413656e1: xor r15, r14
    r15 = t219;

    // 0x1413656e4: imul r15, r14
    r15 = t220;

    // 0x1413656e8: mov rcx, r15
    rcx = v6136;

    // 0x1413656eb: shr rcx, 0x3c
    rcx = t221;

    // 0x1413656ef: mov r13, r15
    r13 = v6136;

    // 0x1413656f2: shr r13, 0x20
    r13 = t222;

    // 0x1413656f6: shr r13, cl
    r13 = t223;

    // 0x141365703: sub rdx, rdi
    rdx = t224;

    // 0x141365706: xor r13, r15
    r13 = t225;

    // 0x141365709: imul r13, r14
    r13 = t226;

    // 0x141365717: mov r14, r11
    r14 = v6125;

    // 0x14136571a: xor r14, rdi
    r14 = t227;

    // 0x14136571d: imul r14, rdi
    r14 = t228;

    // 0x141365721: mov rcx, r14
    rcx = v6197;

    // 0x141365724: shr rcx, 0x3c
    rcx = t229;

    // 0x141365728: mov r15, r14
    r15 = v6197;

    // 0x14136572b: shr r15, 0x20
    r15 = t230;

    // 0x14136572f: shr r15, cl
    r15 = t231;

    // 0x141365732: xor r15, r14
    r15 = t232;

    // 0x141365735: imul r15, rdi
    r15 = t233;

    // 0x141365739: xor r15, r13
    r15 = t234;

    // 0x141365746: xor rdi, r15
    rdi = t235;

    // 0x141365753: mov rax, r11
    rax = v6125;

    // 0x141365756: xor rax, r14
    rax = t236;

    // 0x141365759: imul rax, r14
    rax = t237;

    // 0x14136575d: mov rcx, rax
    rcx = v6264;

    // 0x141365760: shr rcx, 0x3c
    rcx = t238;

    // 0x141365764: mov r15, rax
    r15 = v6264;

    // 0x141365767: shr r15, 0x20
    r15 = t239;

    // 0x14136576b: shr r15, cl
    r15 = t240;

    // 0x14136576e: xor r15, rax
    r15 = t241;

    // 0x141365771: imul r15, r14
    r15 = t242;

    // 0x141365775: xor r15, r13
    r15 = t243;

    // 0x141365782: xor rax, r15
    rax = t244;

    // 0x141365785: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4952;

    // 0x14136578c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3229;

    // 0x141365799: imul rdx, rcx
    rdx = v6167;

    // 0x14136579d: or rax, rdi
    rax = t245;

    // 0x1413657a0: sete al
    rax = t246;

    // 0x1413657a3: and al, bl
    rax = t247;

    // 0x1413657af: mov r14, r11
    r14 = v6125;

    // 0x1413657b2: xor r14, rdi
    r14 = t248;

    // 0x1413657b5: imul r14, rdi
    r14 = t249;

    // 0x1413657b9: mov rcx, r14
    rcx = v6375;

    // 0x1413657bc: shr rcx, 0x3c
    rcx = t250;

    // 0x1413657c0: mov r15, r14
    r15 = v6375;

    // 0x1413657c3: shr r15, 0x20
    r15 = t251;

    // 0x1413657c7: shr r15, cl
    r15 = t252;

    // 0x1413657ca: xor r15, r14
    r15 = t253;

    // 0x1413657cd: imul r15, rdi
    r15 = t254;

    // 0x1413657d1: xor r15, r13
    r15 = t255;

    // 0x1413657eb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4278;

    // 0x1413657ef: mov rcx, qword ptr [rcx + rdi]
    rcx = v3051;

    // 0x1413657fd: sete r15b
    r15 = t256;

    // 0x141365801: movzx eax, al
    rax = t257;

    // 0x141365804: and r15d, eax
    r15 = t258;

    // 0x141365811: mov rdi, r11
    rdi = v6125;

    // 0x141365814: xor rdi, rax
    rdi = t259;

    // 0x141365817: imul rdi, rax
    rdi = t260;

    // 0x14136581b: mov rcx, rdi
    rcx = v6476;

    // 0x14136581e: shr rcx, 0x3c
    rcx = t261;

    // 0x141365822: mov r14, rdi
    r14 = v6476;

    // 0x141365825: shr r14, 0x20
    r14 = t262;

    // 0x141365829: shr r14, cl
    r14 = t263;

    // 0x14136582c: xor r14, rdi
    r14 = t264;

    // 0x14136582f: imul r14, rax
    r14 = t265;

    // 0x141365833: xor r14, r13
    r14 = t266;

    // 0x141365836: sub r14, r9
    r14 = t267;

    // 0x141365839: sub r14, qword ptr [rbp - 0xc8]
    r14 = t268;

    // 0x141365840: sub r14, r12
    r14 = t269;

    // 0x141365843: sub r14, r10
    r14 = t270;

    // 0x141365846: sub r14, rsi
    r14 = t271;

    // 0x141365849: sub r14, rdx
    r14 = t272;

    // 0x141365856: add rax, r14
    rax = t273;

    // 0x141365859: add r9, qword ptr [rbp - 0xc0]
    r9 = t274;

    // 0x141365860: add r9, qword ptr [rbp - 0xd0]
    r9 = t275;

    // 0x141365867: add r9, qword ptr [rbp - 0x10]
    r9 = t276;

    // 0x14136586b: add r9, rdx
    r9 = t277;

    // 0x14136586e: imul rax, r15
    rax = t278;

    // 0x141365872: add r9, rax
    r9 = t279;

    // 0x14136587f: mov r8, qword ptr [rbp - 0x88]
    r8 = v4952;

    // 0x141365889: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x14136588d: sub rax, rcx
    rax = t280;

    // 0x14136589a: add rax, rdx
    rax = t281;

    // 0x1413658a0: mov r10b, byte ptr [rbp - 1]
    r10 = t282;

    // 0x1413658af: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5837;

    // 0x1413658b3: or rsi, qword ptr [rbp - 0x98]
    rsi = t283;

    // 0x1413658be: or r12, qword ptr [rbp - 0x90]
    r12 = v5518;

    // 0x1413658c5: or rsi, r12
    rsi = t284;

    // 0x1413658cc: imul rsi, rax
    rsi = t285;

    // 0x1413658d0: sub r11, rsi
    r11 = t286;

    // 0x1413658d3: sub r11, rcx
    r11 = t287;

    // 0x1413658d6: add r11, rdx
    r11 = t288;

    // 0x1413658d9: imul r11, qword ptr [rbp - 0x40]
    r11 = v6741;

    // 0x1413658de: sub rax, r11
    rax = t289;

    // 0x1413658e1: sub rax, rsi
    rax = t290;

    // 0x1413658e4: add rsi, rcx
    rsi = t291;

    // 0x1413658e7: add rsi, r11
    rsi = t292;

    // 0x1413658f4: add rcx, rsi
    rcx = t293;

    // 0x1413658fb: imul rax, r15
    rax = t294;

    // 0x1413658ff: add rcx, rax
    rcx = t295;

    // 0x14136590c: lea rdx, [rax + r9]
    rdx = t296;

    // 0x141365910: add rdx, 0x726de
    rdx = t297;

    // 0x14136591b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x141365936: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3021;

    // 0x14136593d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2995;

    // 0x141365941: sub rcx, rsi
    rcx = t298;

    // 0x141365944: sub rcx, rax
    rcx = t299;

    // 0x141365947: mov rdx, rcx
    rdx = v6886;

    // 0x141365954: add rcx, rdx
    rcx = t300;

    // 0x141365967: mov eax, r10d
    rax = t301;

    // 0x14136596a: or al, byte ptr [rbp - 2]
    rax = t302;

    // 0x141365973: or rax, r15
    rax = v6458;

    // 0x141365976: imul rcx, rax
    rcx = t303;

    // 0x14136597a: mov rsi, rax
    rsi = v6943;

    // 0x141365981: add rdx, rcx
    rdx = t304;

    // 0x141365988: mov rax, qword ptr [rbp - 0x48]
    rax = v3064;

    // 0x14136598c: mov rcx, rax
    rcx = v6986;

    // 0x14136598f: mov r15, qword ptr [rbp - 0x70]
    r15 = v3008;

    // 0x141365993: sub rax, r15
    rax = t305;

    // 0x141365996: imul rax, rsi
    rax = t306;

    // 0x14136599a: add rax, r15
    rax = t307;

    // 0x1413659a1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3077;

    // 0x1413659a5: sub r15, rsi
    r15 = t308;

    // 0x1413659a8: mov rax, qword ptr [rbp - 0xe8]
    rax = v4954;

    // 0x1413659af: or rax, qword ptr [rbp - 0xa8]
    rax = t309;

    // 0x1413659c0: imul rbx, rax
    rbx = t310;

    // 0x1413659d5: imul r11, rax
    r11 = t311;

    // 0x1413659d9: imul rax, r15
    rax = t312;

    // 0x1413659dd: sub rcx, rsi
    rcx = t313;

    // 0x1413659e0: add rsi, rax
    rsi = t314;

    // 0x1413659e3: sub rcx, rax
    rcx = t315;

    // 0x1413659e6: sub r15, rax
    r15 = t316;

    // 0x1413659e9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5355;

    // 0x1413659f0: imul rcx, rdx
    rcx = v7082;

    // 0x1413659f4: add rsi, rcx
    rsi = t317;

    // 0x1413659fb: sub r15, rcx
    r15 = t318;

    // 0x141365a0b: mov rax, qword ptr [rbp - 0x80]
    rax = v3036;

    // 0x141365a26: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6703;

    // 0x141365a2a: imul rcx, r13
    rcx = t319;

    // 0x141365a32: mov rax, qword ptr [rbp - 0x108]
    rax = v3693;

    // 0x141365a3c: sub rax, rcx
    rax = t320;

    // 0x141365a49: add r14, rax
    r14 = t321;

    // 0x141365a4c: mov r10, qword ptr [rbp - 0x100]
    r10 = v3049;

    // 0x141365a53: sub r10, qword ptr [rbp - 0x110]
    r10 = t322;

    // 0x141365a64: add r10, rax
    r10 = t323;

    // 0x141365a67: mov r8, qword ptr [rbp - 0x28]
    r8 = v3051;

    // 0x141365a6b: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x141365a6f: sub r8, rax
    r8 = t324;

    // 0x141365a72: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5715;

    // 0x141365a76: sub rdi, rax
    rdi = t325;

    // 0x141365a79: mov rsi, r12
    rsi = v6696;

    // 0x141365a7c: imul r12, r8
    r12 = t326;

    // 0x141365a80: add rax, r12
    rax = t327;

    // 0x141365a87: sub rdi, r12
    rdi = t328;

    // 0x141365a8e: sub r8, r12
    r8 = t329;

    // 0x141365a9b: mov rax, r11
    rax = v7058;

    // 0x141365a9e: add rcx, r11
    rcx = t330;

    // 0x141365aa1: imul rcx, rdx
    rcx = v7311;

    // 0x141365aa9: sub rax, rcx
    rax = t331;

    // 0x141365ab6: add rcx, rax
    rcx = t332;

    // 0x141365ab9: mov r11, qword ptr [rbp - 0x90]
    r11 = v5518;

    // 0x141365ac0: imul rcx, r11
    rcx = t333;

    // 0x141365ac8: sub rax, rcx
    rax = t334;

    // 0x141365ad5: add rcx, rax
    rcx = t335;

    // 0x141365ad8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6678;

    // 0x141365adc: imul rcx, rdx
    rcx = t336;

    // 0x141365ae4: sub rax, rcx
    rax = t337;

    // 0x141365af1: add rdi, rax
    rdi = t338;

    // 0x141365af4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6331;

    // 0x141365af8: imul r14, rcx
    r14 = v7205;

    // 0x141365afc: mov r12, qword ptr [rbp - 0x50]
    r12 = v6458;

    // 0x141365b00: or rcx, r12
    rcx = t339;

    // 0x141365b03: imul rsi, r10
    rsi = t340;

    // 0x141365b07: mov rax, qword ptr [rbp - 0x38]
    rax = v4160;

    // 0x141365b0b: sub rax, rsi
    rax = t341;

    // 0x141365b0e: imul rax, rdx
    rax = t342;

    // 0x141365b16: sub r10, rsi
    r10 = t343;

    // 0x141365b19: sub r10, rax
    r10 = t344;

    // 0x141365b1c: imul r10, rcx
    r10 = t345;

    // 0x141365b20: mov rax, qword ptr [rbp - 0x18]
    rax = v7280;

    // 0x141365b24: imul rax, rdx
    rax = t346;

    // 0x141365b2c: sub r8, rax
    r8 = t347;

    // 0x141365b2f: imul r8, rcx
    r8 = t348;

    // 0x141365b33: imul rdi, rcx
    rdi = t349;

    // 0x141365b3b: or rcx, r11
    rcx = t350;

    // 0x141365b3e: or rcx, rdx
    rcx = t351;

    // 0x141365b41: imul r15, rcx
    r15 = t352;

    // 0x141365b45: add r15, qword ptr [rbp - 0x70]
    r15 = t353;

    // 0x141365b49: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x141365b61: mov r15, qword ptr [rbp - 0x88]
    r15 = v4952;

    // 0x141365b6b: mov r11, qword ptr [rbp - 0x128]
    r11 = v3023;

    // 0x141365b72: sub r11, rax
    r11 = t354;

    // 0x141365b7f: add rdx, r11
    rdx = t355;

    // 0x141365b82: imul rdx, qword ptr [rbp - 0x68]
    rdx = t356;

    // 0x141365b94: add r11, rdx
    r11 = t357;

    // 0x141365b9e: mov rax, qword ptr [rbp - 0x10]
    rax = v7170;

    // 0x141365ba2: sub r13, rax
    r13 = t358;

    // 0x141365ba5: sub r13, r14
    r13 = t359;

    // 0x141365ba8: imul r13, r12
    r13 = t360;

    // 0x141365bb3: add r9, rax
    r9 = t361;

    // 0x141365bb6: add r9, r14
    r9 = t362;

    // 0x141365bc3: add rax, r9
    rax = t363;

    // 0x141365bc6: add rax, r13
    rax = t364;

    // 0x141365bd0: add rsi, qword ptr [rbp - 0x118]
    rsi = t365;

    // 0x141365bd7: add rsi, qword ptr [rbp - 0x38]
    rsi = t366;

    // 0x141365bdb: add rsi, r10
    rsi = t367;

    // 0x141365be5: mov rax, qword ptr [rbp - 0x78]
    rax = v7261;

    // 0x141365be9: add rax, qword ptr [rbp - 0x18]
    rax = t368;

    // 0x141365bed: add r8, rax
    r8 = t369;

    // 0x141365bf7: mov rax, qword ptr [rbp - 0x48]
    rax = v7004;

    // 0x141365c1c: mov r9, qword ptr [rbp - 0x90]
    r9 = v5518;

    // 0x141365c23: imul rcx, r9
    rcx = t370;

    // 0x141365c27: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6436;

    // 0x141365c2b: sub rdx, rax
    rdx = t371;

    // 0x141365c2e: sub rdx, rcx
    rdx = t372;

    // 0x141365c31: mov rsi, rdx
    rsi = v7820;

    // 0x141365c3e: add rdx, rsi
    rdx = t373;

    // 0x141365c41: add rcx, rax
    rcx = t374;

    // 0x141365c4e: add rax, rcx
    rax = t375;

    // 0x141365c51: mov r10, qword ptr [rbp - 0x20]
    r10 = v6678;

    // 0x141365c55: imul rdx, r10
    rdx = t376;

    // 0x141365c59: add rax, rdx
    rax = t377;

    // 0x141365c6d: add rax, qword ptr [rbp - 0xf8]
    rax = t378;

    // 0x141365c74: imul rax, qword ptr [rbp - 0xa8]
    rax = t379;

    // 0x141365c86: add rcx, qword ptr [rbp - 0xf0]
    rcx = t380;

    // 0x141365c8d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3571;

    // 0x141365c94: sub rdx, rax
    rdx = t381;

    // 0x141365c97: add rcx, rdx
    rcx = t382;

    // 0x141365c9a: mov rsi, rdx
    rsi = v7909;

    // 0x141365c9d: imul rcx, r9
    rcx = t383;

    // 0x141365cae: add rdx, rsi
    rdx = t384;

    // 0x141365cb1: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2805;

    // 0x141365cb8: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3021;

    // 0x141365cc3: add r9, rcx
    r9 = t385;

    // 0x141365cc6: sub rdx, r9
    rdx = t386;

    // 0x141365cd3: add r9, rdx
    r9 = t387;

    // 0x141365cd6: imul r9, r10
    r9 = t388;

    // 0x141365ce7: add rax, rdx
    rax = t389;

    // 0x141365cea: add rax, rcx
    rax = t390;

    // 0x141365ced: add rax, r9
    rax = t391;

    // 0x141365d01: add rax, qword ptr [rbp - 0xd8]
    rax = t392;

    // 0x141365d08: imul rax, qword ptr [rbp - 0x98]
    rax = t393;

    // 0x141365d10: add rax, rdx
    rax = t394;

    // 0x141365d13: add rax, 0x164c0
    rax = t395;

    // 0x141365d20: add rbx, r8
    rbx = t396;

    // 0x141365d23: add rbx, qword ptr [rbp - 0x30]
    rbx = t397;

    // 0x141365d27: add rbx, qword ptr [rbp - 0x28]
    rbx = t398;

    // 0x141365d2b: add rbx, qword ptr [rbp - 0x80]
    rbx = t399;

    // 0x141365d2f: add rbx, qword ptr [rbp - 0x40]
    rbx = t400;

    // 0x141365d3d: add rax, rbx
    rax = t401;

    // 0x141365d40: add rax, qword ptr [rbp - 0x60]
    rax = t402;

    // 0x141365d44: mov r12, rdi
    r12 = v7556;

    // 0x141365d4e: pop rbp
    rbp = v2057;

    // 0x140469f86: mov rsp, r12
    rsp = v8128;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6810;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6967;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7548;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7614;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7689;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7724;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7753;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7772;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8186;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8162;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8156;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3327;

    // 0x1401c0824: mov r8, rbx
    r8 = v8357;

    // 0x1401c0827: imul r8, rdx
    r8 = t403;

    // 0x1401c082b: mov r13, r8
    r13 = v8367;

    // 0x1401c082e: shr r13, 0x20
    r13 = t404;

    // 0x1401c0832: mov rcx, r8
    rcx = v8367;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t405;

    // 0x1401c0839: shr r13, cl
    r13 = t406;

    // 0x1401c083c: xor r13, r8
    r13 = t407;

    // 0x1401c083f: imul r13, rdx
    r13 = t408;

    // 0x1401c0843: xor r13, rbx
    r13 = t409;

    // 0x1401c0850: imul rcx, r13
    rcx = t410;

    // 0x1401c085e: xor r14, rcx
    r14 = t411;

    // 0x1401c0861: imul r14, rax
    r14 = t412;

    // 0x1401c086f: imul rax, r13
    rax = t413;

    // 0x1401c087a: neg rax
    rax = t414;

    // 0x1401c088b: imul rax, r13
    rax = t415;

    // 0x1401c0896: neg rax
    rax = t416;

    // 0x1401c08a7: imul rax, r13
    rax = t417;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t418;

    // 0x1401c08b8: xor rbp, rax
    rbp = t419;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8449;

    // 0x1401c08c5: imul r12, r13
    r12 = t420;

    // 0x1401c08d0: sub rax, r12
    rax = t421;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8484;

    // 0x14014ff78: mov rsi, r8
    rsi = v8521;

    // 0x14014ff7b: mov rax, rcx
    rax = v8500;

    // 0x14014ff88: mov r10, rsi
    r10 = v8591;

    // 0x14014ff8b: imul r10, r8
    r10 = t422;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8599;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t423;

    // 0x14014ff96: mov rcx, r10
    rcx = v8599;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t424;

    // 0x14014ff9d: shr rbx, cl
    rbx = t425;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8467;

    // 0x14014ffa3: xor rbx, r10
    rbx = t426;

    // 0x14014ffa6: imul rbx, r8
    rbx = t427;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t428;

    // 0x14014ffb1: or rax, r9
    rax = v8493;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t429;

    // 0x14014ffc9: neg rcx
    rcx = t430;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t431;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t432;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t433;

    // 0x14014fff8: imul rdx, rbx
    rdx = t434;

    // 0x140150003: sub r9, rdx
    r9 = t435;

    // 0x140150006: mov rdx, rax
    rdx = v8655;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v8718;

    // 0x140097d94: mov rax, rcx
    rax = v8695;

    // 0x140097da1: mov r10, rcx
    r10 = v8695;

    // 0x140097da4: imul r10, rdx
    r10 = t436;

    // 0x140097da8: mov rsi, r10
    rsi = v8776;

    // 0x140097dab: shr rsi, 0x20
    rsi = t437;

    // 0x140097daf: mov rcx, r10
    rcx = v8776;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t438;

    // 0x140097db6: shr rsi, cl
    rsi = t439;

    // 0x140097db9: xor rsi, r10
    rsi = t440;

    // 0x140097dbc: imul rsi, rdx
    rsi = t441;

    // 0x140097dc0: xor rsi, rax
    rsi = t442;

    // 0x140097dcd: imul rax, rsi
    rax = t443;

    // 0x140097ddb: xor rcx, rax
    rcx = t444;

    // 0x140097de8: imul rax, rsi
    rax = t445;

    // 0x140097df6: xor r11, rax
    r11 = t446;

    // 0x140097e03: imul rax, rsi
    rax = t447;

    // 0x140097e11: xor rsi, rax
    rsi = t448;

    // 0x140097e14: mov r10, rcx
    r10 = v8831;

    // 0x140097e1c: mov rax, r10
    rax = v8868;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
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
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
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
    *(uint8_t*)0x7fff001fef2f = t484;
    *(uint8_t*)0x7fff001fef2e = t485;
    *(uint8_t*)0x7fff001fef2d = t486;
    *(uint8_t*)0x7fff001fef2c = t487;
    *(uint8_t*)0x7fff001fef2b = t488;
    *(uint8_t*)0x7fff001fef2a = t489;
    *(uint8_t*)0x7fff001fef29 = t490;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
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
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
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
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t519;
    *(uint8_t*)0x7fff001fef9e = t520;
    *(uint8_t*)0x7fff001fef9d = t521;
    *(uint8_t*)0x7fff001fef9c = t522;
    *(uint8_t*)0x7fff001fef9b = t523;
    *(uint8_t*)0x7fff001fef9a = t524;
    *(uint8_t*)0x7fff001fef99 = t525;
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
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403effb4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14247976b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142479779: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14247978e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141364ba7: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141364bb6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf1;
    *(uint8_t*)0x7fff001fed76 = 0x5b;
    *(uint8_t*)0x7fff001fed75 = 0xe5;
    *(uint8_t*)0x7fff001fed74 = 0xeb;
    *(uint8_t*)0x7fff001fed73 = 0x3;
    *(uint8_t*)0x7fff001fed72 = 0x16;
    *(uint8_t*)0x7fff001fed71 = 0x20;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141364bc2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x141364c0a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6027d4ce506408a1;

    // 0x141364c1d: cmp r9, r8
    *(bytes<0>*)<sym> = 0x6027d4ce506408a2;

    // 0x141364c26: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2905;

    // 0x141364c36: cmp r9, r8
    *(bytes<0>*)<sym> = 0xab0a3fb30b21adc8;

    // 0x141364c3c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x141364c4a: cmp r9, r8
    *(bytes<0>*)<sym> = 0xab0a3fb30b21adc7;

    // 0x141364c6b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t540;
    *(uint8_t*)0x7fff001fedce = t541;
    *(uint8_t*)0x7fff001fedcd = t542;
    *(uint8_t*)0x7fff001fedcc = t543;
    *(uint8_t*)0x7fff001fedcb = t544;
    *(uint8_t*)0x7fff001fedca = t545;
    *(uint8_t*)0x7fff001fedc9 = t546;
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x141364c77: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t547;
    *(uint8_t*)0x7fff001fedc6 = t548;
    *(uint8_t*)0x7fff001fedc5 = t549;
    *(uint8_t*)0x7fff001fedc4 = t550;
    *(uint8_t*)0x7fff001fedc3 = t551;
    *(uint8_t*)0x7fff001fedc2 = t552;
    *(uint8_t*)0x7fff001fedc1 = t553;
    *(uint64_t*)0x7fff001fedc0 = v3008;

    // 0x141364c8b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t554;
    *(uint8_t*)0x7fff001fed0e = t555;
    *(uint8_t*)0x7fff001fed0d = t556;
    *(uint8_t*)0x7fff001fed0c = t557;
    *(uint8_t*)0x7fff001fed0b = t558;
    *(uint8_t*)0x7fff001fed0a = t559;
    *(uint8_t*)0x7fff001fed09 = t560;
    *(uint64_t*)0x7fff001fed08 = v3023;

    // 0x141364c9a: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3036;

    // 0x141364cae: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t561;
    *(uint8_t*)0x7fff001fee0e = t562;
    *(uint8_t*)0x7fff001fee0d = t563;
    *(uint8_t*)0x7fff001fee0c = t564;
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint64_t*)0x7fff001fee08 = v3051;

    // 0x141364cba: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t568;
    *(uint8_t*)0x7fff001fedee = t569;
    *(uint8_t*)0x7fff001feded = t570;
    *(uint8_t*)0x7fff001fedec = t571;
    *(uint8_t*)0x7fff001fedeb = t572;
    *(uint8_t*)0x7fff001fedea = t573;
    *(uint8_t*)0x7fff001fede9 = t574;
    *(uint64_t*)0x7fff001fede8 = v3064;

    // 0x141364cc6: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3077;

    // 0x141364cd4: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fed07 = t547;
    *(uint8_t*)0x7fff001fed06 = t548;
    *(uint8_t*)0x7fff001fed05 = t549;
    *(uint8_t*)0x7fff001fed04 = t550;
    *(uint8_t*)0x7fff001fed03 = t551;
    *(uint8_t*)0x7fff001fed02 = t552;
    *(uint8_t*)0x7fff001fed01 = t553;
    *(uint64_t*)0x7fff001fed00 = v3008;

    // 0x141364d0c: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fed07 = t561;
    *(uint8_t*)0x7fff001fed06 = t562;
    *(uint8_t*)0x7fff001fed05 = t563;
    *(uint8_t*)0x7fff001fed04 = t564;
    *(uint8_t*)0x7fff001fed03 = t565;
    *(uint8_t*)0x7fff001fed02 = t566;
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint64_t*)0x7fff001fed00 = v3051;

    // 0x141364d3e: cmp r9, r10
    *(bytes<0>*)<sym> = 0xee611e6e58a7c7d;

    // 0x141364d41: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141364d51: cmp r9, r10
    *(bytes<0>*)<sym> = 0xee611e6e58a7c7e;

    // 0x141364dab: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t575;
    *(uint8_t*)0x7fff001fed36 = t576;
    *(uint8_t*)0x7fff001fed35 = t577;
    *(uint8_t*)0x7fff001fed34 = t578;
    *(uint8_t*)0x7fff001fed33 = t579;
    *(uint8_t*)0x7fff001fed32 = t580;
    *(uint8_t*)0x7fff001fed31 = t581;
    *(uint64_t*)0x7fff001fed30 = v3049;

    // 0x141364dbc: mov qword ptr [rdi + rdx], r10
    *(uint8_t*)0x7fff001ff03f = t582;
    *(uint8_t*)0x7fff001ff03e = t583;
    *(uint8_t*)0x7fff001ff03d = t584;
    *(uint8_t*)0x7fff001ff03c = t585;
    *(uint8_t*)0x7fff001ff03b = t586;
    *(uint8_t*)0x7fff001ff03a = t587;
    *(uint8_t*)0x7fff001ff039 = t588;
    *(uint64_t*)0x7fff001ff038 = v3327;

    // 0x141364dda: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3370;

    // 0x141364e26: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141364e56: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x64;
    *(uint8_t*)0x7fff001fed26 = 0xcb;
    *(uint8_t*)0x7fff001fed25 = 0x13;
    *(uint8_t*)0x7fff001fed24 = 0xc7;
    *(uint8_t*)0x7fff001fed23 = 0x9d;
    *(uint8_t*)0x7fff001fed22 = 0x7e;
    *(uint8_t*)0x7fff001fed21 = 0xf1;
    *(uint64_t*)0x7fff001fed20 = v3505;

    // 0x141364e70: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x56;
    *(uint8_t*)0x7fff001fed1e = 0x24;
    *(uint8_t*)0x7fff001fed1d = 0x90;
    *(uint8_t*)0x7fff001fed1c = 0x9e;
    *(uint8_t*)0x7fff001fed1b = 0x16;
    *(uint8_t*)0x7fff001fed1a = 0x3f;
    *(uint8_t*)0x7fff001fed19 = 0x22;
    *(uint64_t*)0x7fff001fed18 = v3520;

    // 0x141364e77: mov qword ptr [r10 + rdi], r15
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3493;

    // 0x141364e8e: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xfe;
    *(uint8_t*)0x7fff001fed13 = 0xbf;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xc2;
    *(uint64_t*)0x7fff001fed10 = v3571;

    // 0x141364ee6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xb8;
    *(uint8_t*)0x7fff001fed2e = 0x38;
    *(uint8_t*)0x7fff001fed2d = 0xc4;
    *(uint8_t*)0x7fff001fed2c = 0x9;
    *(uint8_t*)0x7fff001fed2b = 0xf;
    *(uint8_t*)0x7fff001fed2a = 0x2c;
    *(uint8_t*)0x7fff001fed29 = 0xa0;
    *(uint64_t*)0x7fff001fed28 = v3693;

    // 0x141364f0e: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3734;

    // 0x141364f4b: mov dword ptr [r8 + r15], edi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x4;
    *(uint8_t*)0x7fff001ff021 = 0x93;
    *(uint8_t*)0x7fff001ff020 = 0xe0;
    *(uint32_t*)0x7fff001ff020 = 0x493e0;

    // 0x141364fc6: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3021;

    // 0x141365022: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3229;

    // 0x141365026: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4054;

    // 0x141365074: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t589;
    *(uint8_t*)0x7fff001fedfe = t590;
    *(uint8_t*)0x7fff001fedfd = t591;
    *(uint8_t*)0x7fff001fedfc = t592;
    *(uint8_t*)0x7fff001fedfb = t593;
    *(uint8_t*)0x7fff001fedfa = t594;
    *(uint8_t*)0x7fff001fedf9 = t595;
    *(uint64_t*)0x7fff001fedf8 = v4160;

    // 0x14136509c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3757;

    // 0x1413650d0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4278;

    // 0x1413651fc: cmp r14, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x141365202: and eax, edi
    *(bytes<0>*)<sym> = t597;

    // 0x141365214: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb6934704a8e20c5a;

    // 0x141365309: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0xe4;

    // 0x141365316: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4954;

    // 0x141365360: and ecx, edi
    *(bytes<0>*)<sym> = t598;

    // 0x141365362: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t599;
    *(uint8_t*)0x7fff001fed8e = t600;
    *(uint8_t*)0x7fff001fed8d = t601;
    *(uint8_t*)0x7fff001fed8c = t602;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v5045;

    // 0x141365373: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t606;
    *(uint8_t*)0x7fff001fed3e = t607;
    *(uint8_t*)0x7fff001fed3d = t608;
    *(uint8_t*)0x7fff001fed3c = t609;
    *(uint8_t*)0x7fff001fed3b = t610;
    *(uint8_t*)0x7fff001fed3a = t611;
    *(uint8_t*)0x7fff001fed39 = t612;
    *(uint64_t*)0x7fff001fed38 = v5074;

    // 0x141365448: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xfd;
    *(uint8_t*)0x7fff001fedae = 0x6e;
    *(uint8_t*)0x7fff001fedad = 0xc7;
    *(uint8_t*)0x7fff001fedac = 0xa2;
    *(uint8_t*)0x7fff001fedab = 0xa1;
    *(uint8_t*)0x7fff001fedaa = 0x47;
    *(uint8_t*)0x7fff001feda9 = 0x25;
    *(uint64_t*)0x7fff001feda8 = v4952;

    // 0x141365466: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5355;

    // 0x1413654b9: cmp r15, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x1413654f5: movzx ecx, dil
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1413654f9: and r10d, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1413654fc: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t617;
    *(uint8_t*)0x7fff001feda6 = t618;
    *(uint8_t*)0x7fff001feda5 = t619;
    *(uint8_t*)0x7fff001feda4 = t620;
    *(uint8_t*)0x7fff001feda3 = t621;
    *(uint8_t*)0x7fff001feda2 = t622;
    *(uint8_t*)0x7fff001feda1 = t623;
    *(uint64_t*)0x7fff001feda0 = v5518;

    // 0x14136550d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t624;
    *(uint8_t*)0x7fff001fed46 = t625;
    *(uint8_t*)0x7fff001fed45 = t626;
    *(uint8_t*)0x7fff001fed44 = t627;
    *(uint8_t*)0x7fff001fed43 = t628;
    *(uint8_t*)0x7fff001fed42 = t629;
    *(uint8_t*)0x7fff001fed41 = t630;
    *(uint64_t*)0x7fff001fed40 = v5547;

    // 0x1413655df: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t631;
    *(uint8_t*)0x7fff001fed6e = t632;
    *(uint8_t*)0x7fff001fed6d = t633;
    *(uint8_t*)0x7fff001fed6c = t634;
    *(uint8_t*)0x7fff001fed6b = t635;
    *(uint8_t*)0x7fff001fed6a = t636;
    *(uint8_t*)0x7fff001fed69 = t637;
    *(uint64_t*)0x7fff001fed68 = v5368;

    // 0x1413655ea: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t638;
    *(uint8_t*)0x7fff001fed66 = t639;
    *(uint8_t*)0x7fff001fed65 = t640;
    *(uint8_t*)0x7fff001fed64 = t641;
    *(uint8_t*)0x7fff001fed63 = t642;
    *(uint8_t*)0x7fff001fed62 = t643;
    *(uint8_t*)0x7fff001fed61 = t644;
    *(uint64_t*)0x7fff001fed60 = v5806;

    // 0x141365605: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5837;

    // 0x141365624: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t645;
    *(uint8_t*)0x7fff001fee1e = t646;
    *(uint8_t*)0x7fff001fee1d = t647;
    *(uint8_t*)0x7fff001fee1c = t648;
    *(uint8_t*)0x7fff001fee1b = t649;
    *(uint8_t*)0x7fff001fee1a = t650;
    *(uint8_t*)0x7fff001fee19 = t651;
    *(uint64_t*)0x7fff001fee18 = v5715;

    // 0x141365659: cmp r12, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x141365684: movzx ecx, sil
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x141365688: and edx, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x14136568a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t656;
    *(uint8_t*)0x7fff001fed9e = t657;
    *(uint8_t*)0x7fff001fed9d = t658;
    *(uint8_t*)0x7fff001fed9c = t659;
    *(uint8_t*)0x7fff001fed9b = t660;
    *(uint8_t*)0x7fff001fed9a = t661;
    *(uint8_t*)0x7fff001fed99 = t662;
    *(uint64_t*)0x7fff001fed98 = v6005;

    // 0x14136569b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t663;
    *(uint8_t*)0x7fff001fed5e = t664;
    *(uint8_t*)0x7fff001fed5d = t665;
    *(uint8_t*)0x7fff001fed5c = t666;
    *(uint8_t*)0x7fff001fed5b = t667;
    *(uint8_t*)0x7fff001fed5a = t668;
    *(uint8_t*)0x7fff001fed59 = t669;
    *(uint64_t*)0x7fff001fed58 = v6034;

    // 0x1413656c9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v6102;

    // 0x141365795: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6331;

    // 0x1413657de: cmp r15, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x1413657f3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t678;
    *(uint8_t*)0x7fff001fedde = t679;
    *(uint8_t*)0x7fff001feddd = t680;
    *(uint8_t*)0x7fff001feddc = t681;
    *(uint8_t*)0x7fff001feddb = t682;
    *(uint8_t*)0x7fff001fedda = t683;
    *(uint8_t*)0x7fff001fedd9 = t684;
    *(uint64_t*)0x7fff001fedd8 = v6436;

    // 0x141365801: movzx eax, al
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x141365804: and r15d, eax
    *(bytes<0>*)<sym> = t687;

    // 0x1413658ba: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t688;
    *(uint8_t*)0x7fff001fee16 = t689;
    *(uint8_t*)0x7fff001fee15 = t690;
    *(uint8_t*)0x7fff001fee14 = t691;
    *(uint8_t*)0x7fff001fee13 = t692;
    *(uint8_t*)0x7fff001fee12 = t693;
    *(uint8_t*)0x7fff001fee11 = t694;
    *(uint64_t*)0x7fff001fee10 = v6678;

    // 0x1413658c8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t695;
    *(uint8_t*)0x7fff001fee26 = t696;
    *(uint8_t*)0x7fff001fee25 = t697;
    *(uint8_t*)0x7fff001fee24 = t698;
    *(uint8_t*)0x7fff001fee23 = t699;
    *(uint8_t*)0x7fff001fee22 = t700;
    *(uint8_t*)0x7fff001fee21 = t701;
    *(uint64_t*)0x7fff001fee20 = v6703;

    // 0x1413658f7: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t702;
    *(uint8_t*)0x7fff001fede6 = t703;
    *(uint8_t*)0x7fff001fede5 = t704;
    *(uint8_t*)0x7fff001fede4 = t705;
    *(uint8_t*)0x7fff001fede3 = t706;
    *(uint8_t*)0x7fff001fede2 = t707;
    *(uint8_t*)0x7fff001fede1 = t708;
    *(uint64_t*)0x7fff001fede0 = v6458;

    // 0x141365917: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t709;
    *(uint8_t*)0x7fff001fedd6 = t710;
    *(uint8_t*)0x7fff001fedd5 = t711;
    *(uint8_t*)0x7fff001fedd4 = t712;
    *(uint8_t*)0x7fff001fedd3 = t713;
    *(uint8_t*)0x7fff001fedd2 = t714;
    *(uint8_t*)0x7fff001fedd1 = t715;
    *(uint64_t*)0x7fff001fedd0 = v6822;

    // 0x141365922: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v6822;

    // 0x141365925: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v6810;

    // 0x141365967: mov eax, r10d
    *(bytes<0>*)<sym> = t723;

    // 0x14136597d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t724;
    *(uint8_t*)0x7fff001fedce = t725;
    *(uint8_t*)0x7fff001fedcd = t726;
    *(uint8_t*)0x7fff001fedcc = t727;
    *(uint8_t*)0x7fff001fedcb = t706;
    *(uint8_t*)0x7fff001fedca = t707;
    *(uint8_t*)0x7fff001fedc9 = t708;
    *(uint64_t*)0x7fff001fedc8 = v6943;

    // 0x141365984: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t728;
    *(uint8_t*)0x7fff001fee76 = t729;
    *(uint8_t*)0x7fff001fee75 = t730;
    *(uint8_t*)0x7fff001fee74 = t731;
    *(uint8_t*)0x7fff001fee73 = t732;
    *(uint8_t*)0x7fff001fee72 = t733;
    *(uint8_t*)0x7fff001fee71 = t734;
    *(uint64_t*)0x7fff001fee70 = v6967;

    // 0x14136599d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t735;
    *(uint8_t*)0x7fff001fedee = t736;
    *(uint8_t*)0x7fff001feded = t737;
    *(uint8_t*)0x7fff001fedec = t738;
    *(uint8_t*)0x7fff001fedeb = t739;
    *(uint8_t*)0x7fff001fedea = t740;
    *(uint8_t*)0x7fff001fede9 = t741;
    *(uint64_t*)0x7fff001fede8 = v7004;

    // 0x1413659f7: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t742;
    *(uint8_t*)0x7fff001fedc6 = t743;
    *(uint8_t*)0x7fff001fedc5 = t744;
    *(uint8_t*)0x7fff001fedc4 = t745;
    *(uint8_t*)0x7fff001fedc3 = t746;
    *(uint8_t*)0x7fff001fedc2 = t747;
    *(uint8_t*)0x7fff001fedc1 = t748;
    *(uint64_t*)0x7fff001fedc0 = v7104;

    // 0x141365a2e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t749;
    *(uint8_t*)0x7fff001fee26 = t750;
    *(uint8_t*)0x7fff001fee25 = t751;
    *(uint8_t*)0x7fff001fee24 = t752;
    *(uint8_t*)0x7fff001fee23 = t753;
    *(uint8_t*)0x7fff001fee22 = t754;
    *(uint8_t*)0x7fff001fee21 = t755;
    *(uint64_t*)0x7fff001fee20 = v7170;

    // 0x141365a83: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t756;
    *(uint8_t*)0x7fff001fedbe = t757;
    *(uint8_t*)0x7fff001fedbd = t758;
    *(uint8_t*)0x7fff001fedbc = t759;
    *(uint8_t*)0x7fff001fedbb = t760;
    *(uint8_t*)0x7fff001fedba = t761;
    *(uint8_t*)0x7fff001fedb9 = t762;
    *(uint64_t*)0x7fff001fedb8 = v7261;

    // 0x141365a8a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t763;
    *(uint8_t*)0x7fff001fee1e = t764;
    *(uint8_t*)0x7fff001fee1d = t765;
    *(uint8_t*)0x7fff001fee1c = t766;
    *(uint8_t*)0x7fff001fee1b = t767;
    *(uint8_t*)0x7fff001fee1a = t768;
    *(uint8_t*)0x7fff001fee19 = t769;
    *(uint64_t*)0x7fff001fee18 = v7280;

    // 0x141365aa5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t770;
    *(uint8_t*)0x7fff001fee06 = t771;
    *(uint8_t*)0x7fff001fee05 = t772;
    *(uint8_t*)0x7fff001fee04 = t773;
    *(uint8_t*)0x7fff001fee03 = t774;
    *(uint8_t*)0x7fff001fee02 = t775;
    *(uint8_t*)0x7fff001fee01 = t776;
    *(uint64_t*)0x7fff001fee00 = v7319;

    // 0x141365ac4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t777;
    *(uint8_t*)0x7fff001fee0e = t778;
    *(uint8_t*)0x7fff001fee0d = t779;
    *(uint8_t*)0x7fff001fee0c = t780;
    *(uint8_t*)0x7fff001fee0b = t781;
    *(uint8_t*)0x7fff001fee0a = t782;
    *(uint8_t*)0x7fff001fee09 = t783;
    *(uint64_t*)0x7fff001fee08 = v7354;

    // 0x141365ae0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t784;
    *(uint8_t*)0x7fff001fedb6 = t785;
    *(uint8_t*)0x7fff001fedb5 = t786;
    *(uint8_t*)0x7fff001fedb4 = t787;
    *(uint8_t*)0x7fff001fedb3 = t788;
    *(uint8_t*)0x7fff001fedb2 = t789;
    *(uint8_t*)0x7fff001fedb1 = t790;
    *(uint64_t*)0x7fff001fedb0 = v7389;

    // 0x141365b12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t791;
    *(uint8_t*)0x7fff001fedfe = t792;
    *(uint8_t*)0x7fff001fedfd = t793;
    *(uint8_t*)0x7fff001fedfc = t794;
    *(uint8_t*)0x7fff001fedfb = t795;
    *(uint8_t*)0x7fff001fedfa = t796;
    *(uint8_t*)0x7fff001fedf9 = t797;
    *(uint64_t*)0x7fff001fedf8 = v7451;

    // 0x141365b28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t798;
    *(uint8_t*)0x7fff001fee1e = t799;
    *(uint8_t*)0x7fff001fee1d = t800;
    *(uint8_t*)0x7fff001fee1c = t801;
    *(uint8_t*)0x7fff001fee1b = t802;
    *(uint8_t*)0x7fff001fee1a = t803;
    *(uint8_t*)0x7fff001fee19 = t804;
    *(uint64_t*)0x7fff001fee18 = v7488;

    // 0x141365b37: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t805;
    *(uint8_t*)0x7fff001fedf6 = t806;
    *(uint8_t*)0x7fff001fedf5 = t807;
    *(uint8_t*)0x7fff001fedf4 = t808;
    *(uint8_t*)0x7fff001fedf3 = t809;
    *(uint8_t*)0x7fff001fedf2 = t810;
    *(uint8_t*)0x7fff001fedf1 = t811;
    *(uint64_t*)0x7fff001fedf0 = v7515;

    // 0x141365b50: mov qword ptr [rdi + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t812;
    *(uint8_t*)0x7fff001feece = t813;
    *(uint8_t*)0x7fff001feecd = t814;
    *(uint8_t*)0x7fff001feecc = t815;
    *(uint8_t*)0x7fff001feecb = t816;
    *(uint8_t*)0x7fff001feeca = t817;
    *(uint8_t*)0x7fff001feec9 = t818;
    *(uint64_t*)0x7fff001feec8 = v7548;

    // 0x141365b97: mov qword ptr [rdi + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t819;
    *(uint8_t*)0x7fff001fef2e = t820;
    *(uint8_t*)0x7fff001fef2d = t821;
    *(uint8_t*)0x7fff001fef2c = t822;
    *(uint8_t*)0x7fff001fef2b = t823;
    *(uint8_t*)0x7fff001fef2a = t824;
    *(uint8_t*)0x7fff001fef29 = t825;
    *(uint64_t*)0x7fff001fef28 = v7614;

    // 0x141365bc9: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t826;
    *(uint8_t*)0x7fff001fef36 = t827;
    *(uint8_t*)0x7fff001fef35 = t828;
    *(uint8_t*)0x7fff001fef34 = t829;
    *(uint8_t*)0x7fff001fef33 = t830;
    *(uint8_t*)0x7fff001fef32 = t831;
    *(uint8_t*)0x7fff001fef31 = t832;
    *(uint64_t*)0x7fff001fef30 = v7689;

    // 0x141365bde: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t833;
    *(uint8_t*)0x7fff001fef96 = t834;
    *(uint8_t*)0x7fff001fef95 = t835;
    *(uint8_t*)0x7fff001fef94 = t836;
    *(uint8_t*)0x7fff001fef93 = t837;
    *(uint8_t*)0x7fff001fef92 = t838;
    *(uint8_t*)0x7fff001fef91 = t839;
    *(uint64_t*)0x7fff001fef90 = v7724;

    // 0x141365bf0: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t840;
    *(uint8_t*)0x7fff001fef9e = t841;
    *(uint8_t*)0x7fff001fef9d = t842;
    *(uint8_t*)0x7fff001fef9c = t843;
    *(uint8_t*)0x7fff001fef9b = t844;
    *(uint8_t*)0x7fff001fef9a = t845;
    *(uint8_t*)0x7fff001fef99 = t846;
    *(uint64_t*)0x7fff001fef98 = v7753;

    // 0x141365bfb: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t847;
    *(uint8_t*)0x7fff001fefb6 = t848;
    *(uint8_t*)0x7fff001fefb5 = t849;
    *(uint8_t*)0x7fff001fefb4 = t850;
    *(uint8_t*)0x7fff001fefb3 = t851;
    *(uint8_t*)0x7fff001fefb2 = t852;
    *(uint8_t*)0x7fff001fefb1 = t853;
    *(uint64_t*)0x7fff001fefb0 = v7772;

    // 0x141365c5c: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t854;
    *(uint8_t*)0x7fff001fefde = t855;
    *(uint8_t*)0x7fff001fefdd = t856;
    *(uint8_t*)0x7fff001fefdc = t857;
    *(uint8_t*)0x7fff001fefdb = t858;
    *(uint8_t*)0x7fff001fefda = t859;
    *(uint8_t*)0x7fff001fefd9 = t860;
    *(uint64_t*)0x7fff001fefd8 = v7864;

    // 0x141365cf0: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t861;
    *(uint8_t*)0x7fff001fefe6 = t862;
    *(uint8_t*)0x7fff001fefe5 = t863;
    *(uint8_t*)0x7fff001fefe4 = t864;
    *(uint8_t*)0x7fff001fefe3 = t865;
    *(uint8_t*)0x7fff001fefe2 = t866;
    *(uint8_t*)0x7fff001fefe1 = t867;
    *(uint64_t*)0x7fff001fefe0 = v8010;

    // 0x141365d19: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t868;
    *(uint8_t*)0x7fff001fefee = t869;
    *(uint8_t*)0x7fff001fefed = t870;
    *(uint8_t*)0x7fff001fefec = t871;
    *(uint8_t*)0x7fff001fefeb = t872;
    *(uint8_t*)0x7fff001fefea = t873;
    *(uint8_t*)0x7fff001fefe9 = t874;
    *(uint64_t*)0x7fff001fefe8 = v8051;

    // 0x140469f89: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x140469f8e;

    // 0x140469f96: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x140469f9a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t875;
    *(uint8_t*)0x7fff001feff6 = t876;
    *(uint8_t*)0x7fff001feff5 = t877;
    *(uint8_t*)0x7fff001feff4 = t878;
    *(uint8_t*)0x7fff001feff3 = t879;
    *(uint8_t*)0x7fff001feff2 = t880;
    *(uint8_t*)0x7fff001feff1 = t881;
    *(uint64_t*)0x7fff001feff0 = v8192;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t882;
    *(uint8_t*)0x7fff001fefee = t883;
    *(uint8_t*)0x7fff001fefed = t884;
    *(uint8_t*)0x7fff001fefec = t885;
    *(uint8_t*)0x7fff001fefeb = t886;
    *(uint8_t*)0x7fff001fefea = t887;
    *(uint8_t*)0x7fff001fefe9 = t888;
    *(uint64_t*)0x7fff001fefe8 = v8168;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t889;
    *(uint8_t*)0x7fff001fefe6 = t890;
    *(uint8_t*)0x7fff001fefe5 = t891;
    *(uint8_t*)0x7fff001fefe4 = t892;
    *(uint8_t*)0x7fff001fefe3 = t893;
    *(uint8_t*)0x7fff001fefe2 = t894;
    *(uint8_t*)0x7fff001fefe1 = t895;
    *(uint64_t*)0x7fff001fefe0 = v8190;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8166;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t896;
    *(uint8_t*)0x7fff001fefd6 = t897;
    *(uint8_t*)0x7fff001fefd5 = t898;
    *(uint8_t*)0x7fff001fefd4 = t899;
    *(uint8_t*)0x7fff001fefd3 = t900;
    *(uint8_t*)0x7fff001fefd2 = t901;
    *(uint8_t*)0x7fff001fefd1 = t902;
    *(uint64_t*)0x7fff001fefd0 = v8176;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t903;
    *(uint8_t*)0x7fff001fefce = t904;
    *(uint8_t*)0x7fff001fefcd = t905;
    *(uint8_t*)0x7fff001fefcc = t906;
    *(uint8_t*)0x7fff001fefcb = t907;
    *(uint8_t*)0x7fff001fefca = t908;
    *(uint8_t*)0x7fff001fefc9 = t909;
    *(uint64_t*)0x7fff001fefc8 = v8208;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t910;
    *(uint8_t*)0x7fff001fefc6 = t911;
    *(uint8_t*)0x7fff001fefc5 = t912;
    *(uint8_t*)0x7fff001fefc4 = t913;
    *(uint8_t*)0x7fff001fefc3 = t914;
    *(uint8_t*)0x7fff001fefc2 = t915;
    *(uint8_t*)0x7fff001fefc1 = t916;
    *(uint64_t*)0x7fff001fefc0 = v8198;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t917;
    *(uint8_t*)0x7fff001fefbe = t918;
    *(uint8_t*)0x7fff001fefbd = t919;
    *(uint8_t*)0x7fff001fefbc = t920;
    *(uint8_t*)0x7fff001fefbb = t921;
    *(uint8_t*)0x7fff001fefba = t922;
    *(uint8_t*)0x7fff001fefb9 = t923;
    *(uint64_t*)0x7fff001fefb8 = v8206;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t924;
    *(uint8_t*)0x7fff001fef16 = t925;
    *(uint8_t*)0x7fff001fef15 = t926;
    *(uint8_t*)0x7fff001fef14 = t927;
    *(uint8_t*)0x7fff001fef13 = t928;
    *(uint8_t*)0x7fff001fef12 = t929;
    *(uint8_t*)0x7fff001fef11 = t930;
    *(uint64_t*)0x7fff001fef10 = v8212;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = t931;
    *(uint8_t*)0x7fff001feed6 = t932;
    *(uint8_t*)0x7fff001feed5 = t933;
    *(uint8_t*)0x7fff001feed4 = t934;
    *(uint8_t*)0x7fff001feed3 = t935;
    *(uint8_t*)0x7fff001feed2 = t936;
    *(uint8_t*)0x7fff001feed1 = t937;
    *(uint64_t*)0x7fff001feed0 = v8429;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t938;
    *(uint8_t*)0x7fff001feece = t939;
    *(uint8_t*)0x7fff001feecd = t940;
    *(uint8_t*)0x7fff001feecc = t941;
    *(uint8_t*)0x7fff001feecb = t942;
    *(uint8_t*)0x7fff001feeca = t943;
    *(uint8_t*)0x7fff001feec9 = t944;
    *(uint64_t*)0x7fff001feec8 = v8340;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t945;
    *(uint8_t*)0x7fff001feec6 = t946;
    *(uint8_t*)0x7fff001feec5 = t947;
    *(uint8_t*)0x7fff001feec4 = t948;
    *(uint8_t*)0x7fff001feec3 = t949;
    *(uint8_t*)0x7fff001feec2 = t950;
    *(uint8_t*)0x7fff001feec1 = t951;
    *(uint64_t*)0x7fff001feec0 = v8338;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t952;
    *(uint8_t*)0x7fff001feebe = t953;
    *(uint8_t*)0x7fff001feebd = t954;
    *(uint8_t*)0x7fff001feebc = t955;
    *(uint8_t*)0x7fff001feebb = t956;
    *(uint8_t*)0x7fff001feeba = t957;
    *(uint8_t*)0x7fff001feeb9 = t958;
    *(uint64_t*)0x7fff001feeb8 = v8357;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = t959;
    *(uint8_t*)0x7fff001fee86 = t960;
    *(uint8_t*)0x7fff001fee85 = t961;
    *(uint8_t*)0x7fff001fee84 = t962;
    *(uint8_t*)0x7fff001fee83 = t963;
    *(uint8_t*)0x7fff001fee82 = t964;
    *(uint8_t*)0x7fff001fee81 = t965;
    *(uint64_t*)0x7fff001fee80 = v8591;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8628;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t966;
    *(uint8_t*)0x7fff001fee76 = t967;
    *(uint8_t*)0x7fff001fee75 = t968;
    *(uint8_t*)0x7fff001fee74 = t969;
    *(uint8_t*)0x7fff001fee73 = t970;
    *(uint8_t*)0x7fff001fee72 = t971;
    *(uint8_t*)0x7fff001fee71 = t972;
    *(uint64_t*)0x7fff001fee70 = v8641;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t973;
```

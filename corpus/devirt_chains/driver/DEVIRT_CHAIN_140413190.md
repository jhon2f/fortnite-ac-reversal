# Devirtualized pseudocode — chain driver_140413190

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413190` |
| seed | `0x798198145e288e3b` |
| insns_emulated | `3866` |
| expected_insns | `1177` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3491a2d40f493e34` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6478 |
| stmts after lifting | 2527 |
| constant-only writes before fold | 1143 |
| constant-only writes after fold  | 1143 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 626 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2458793dee8cab21
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3491a2d40f493e36
```

## CSE common sub-expressions

```
    t1 = (v3718 ^ v2055)
    t2 = zext<?>(v4086)
    t3 = zext<?>(v4089)
    t4 = zext<?>(v4097)
    t5 = zext<?>(v4100)
    t6 = (v4108 >> 0x1a)
    t7 = zext<?>(v4128)
    t8 = zext<?>(v4131)
    t9 = zext<?>(v4147)
   t10 = zext<?>(v4156)
   t11 = (v4148 << 0x1a)
   t12 = (v4101 | v4164)
   t13 = (v4178 >> 0x34)
   t14 = concat(extract<63:16>(v4180), (extract<15:0>(v4180) + zext<?>(v4189)))
   t15 = (v4218 & v4171)
   t16 = zext<?>(v4228)
   t17 = (v4229 << 0x34)
   t18 = (v4220 - v4005)
   t19 = (v4238 + v4231)
   t20 = (v4333 >> 0xc)
   t21 = zext<?>(v4416)
   t22 = (v4540 * v3850)
   t23 = (v4542 - v4283)
   t24 = (v4557 - v4462)
   t25 = (v4565 + v4583)
   t26 = (v4575 - v4583)
   t27 = (v4616 + v4608)
   t28 = (v4847 ^ v4843)
   t29 = (v4849 * v4843)
   t30 = (v4860 >> 0x3c)
   t31 = (v4897 >> 0x12)
   t32 = zext<?>(v4908)
   t33 = (v4901 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t34 = (v4911 ^ v4856)
   t35 = (v4918 * v4843)
   t36 = (v4931 ^ v4929)
   t37 = (v4933 * v4929)
   t38 = (v4944 >> 0x3c)
   t39 = (v4953 >> 0x12)
   t40 = zext<?>(v4964)
   t41 = (v4957 >> (zext<64>(extract<7:0>(v4946)) & 0x3f))
   t42 = (v4967 ^ v4940)
   t43 = (v4974 * v4929)
   t44 = (v4925 ^ v4981)
   t45 = (v5053 ^ v5046)
   t46 = concat(0x0, ((v5067 == 0) ? 0x1 : 0x0))
   t47 = (v5084 ^ v5082)
   t48 = (v5086 * v5082)
   t49 = (v5097 >> 0x3c)
   t50 = (v5106 >> 0x12)
   t51 = zext<?>(v5117)
   t52 = (v5110 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t53 = (v5120 ^ v5093)
   t54 = (v5127 * v5082)
   t55 = (v5134 ^ v4981)
   t56 = (v5145 ^ v5138)
   t57 = concat(0x0, ((v5159 == 0) ? 0x1 : 0x0))
   t58 = (v5154 | v5062)
   t59 = concat(0x989624d16699d5, ((v5179 == 1) ? 0x1 : 0x0))
   t60 = concat(0x989624d16699d5, (((v5179 == 1) ? 0x1 : 0x0) & 0x1))
   t61 = (v5192 ^ v5190)
   t62 = (v5194 * v5190)
   t63 = (v5205 >> 0x3c)
   t64 = (v5214 >> 0x12)
   t65 = zext<?>(v5225)
   t66 = (v5218 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
   t67 = (v5228 ^ v5201)
   t68 = (v5235 * v5190)
   t69 = (v5242 ^ v4981)
   t70 = concat(0x0, ((v5275 == 0) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v5275 == 1) ? 0x1 : 0x0))
   t72 = (v4845 ^ v5294)
   t73 = (v5296 * v5294)
   t74 = (v5307 >> 0x3c)
   t75 = (v5316 >> 0x12)
   t76 = zext<?>(v5327)
   t77 = (v5320 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t78 = zext<?>(v5338)
   t79 = zext<?>(v5341)
   t80 = (v5330 ^ v5303)
   t81 = (v5360 * v5294)
   t82 = (v5367 ^ v4981)
   t83 = (v5397 - v5042)
   t84 = (v5407 + v5399)
   t85 = (v5409 * v5342)
   t86 = (v5427 ^ v5423)
   t87 = (v5429 * v5423)
   t88 = (v5440 >> 0x3c)
   t89 = (v5468 >> 0x4)
   t90 = zext<?>(v5479)
   t91 = (v5472 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
   t92 = (v5421 + v5042)
   t93 = (v5499 ^ v5497)
   t94 = (v5501 * v5497)
   t95 = (v5512 >> 0x3c)
   t96 = (v5521 >> 0x4)
   t97 = zext<?>(v5532)
   t98 = (v5525 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t99 = (v5482 ^ v5436)
  t100 = (v5542 * v5423)
  t101 = (v5535 ^ v5508)
  t102 = (v5553 * v5497)
  t103 = (v5560 ^ v5549)
  t104 = (v5573 ^ v5571)
  t105 = (v5575 * v5571)
  t106 = (v5586 >> 0x3c)
  t107 = (v5595 >> 0x4)
  t108 = zext<?>(v5606)
  t109 = (v5599 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t110 = (v5616 ^ v5564)
  t111 = (v5609 ^ v5582)
  t112 = (v5625 * v5571)
  t113 = (v5632 ^ v5549)
  t114 = (v5643 ^ v5636)
  t115 = -(v5489)
  t116 = (v5684 + v5665)
  t117 = (v5645 | v5618)
  t118 = concat(0xd574f8, ((v5716 == 1) ? 0x1 : 0x0))
  t119 = (v5724 ^ v5720)
  t120 = (v5726 * v5720)
  t121 = (v5737 >> 0x3c)
  t122 = (v5746 >> 0x4)
  t123 = zext<?>(v5757)
  t124 = (v5750 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
  t125 = concat(0xd574f8, (((v5716 == 1) ? 0x1 : 0x0) & 0x1))
  t126 = (v5760 ^ v5733)
  t127 = (v5774 * v5720)
  t128 = (v5781 ^ v5549)
  t129 = concat(0x0, ((v5807 == 1) ? 0x1 : 0x0))
  t130 = (v5815 ^ v5813)
  t131 = (v5817 * v5813)
  t132 = (v5828 >> 0x3c)
  t133 = (v5837 >> 0x4)
  t134 = zext<?>(v5848)
  t135 = (v5841 >> (zext<64>(extract<7:0>(v5830)) & 0x3f))
  t136 = zext<?>(v5859)
  t137 = zext<?>(v5862)
  t138 = (v5851 ^ v5824)
  t139 = (v5881 * v5813)
  t140 = (v5888 ^ v5549)
  t141 = (v5918 - v5489)
  t142 = (v5920 - v5707)
  t143 = (v5936 + v5928)
  t144 = (v5938 * v5863)
  t145 = (v5707 + v5946)
  t146 = (v5665 - v5950)
  t147 = (v5977 ^ v5973)
  t148 = (v5979 * v5973)
  t149 = (v5990 >> 0x3c)
  t150 = (v6018 >> 0x20)
  t151 = zext<?>(v6029)
  t152 = (v6022 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
  t153 = (v6039 + v5965)
  t154 = (v6051 ^ v6049)
  t155 = (v6053 * v6049)
  t156 = (v6064 >> 0x3c)
  t157 = (v6073 >> 0x20)
  t158 = zext<?>(v6084)
  t159 = (v6077 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
  t160 = (v6032 ^ v5986)
  t161 = (v6094 * v5973)
  t162 = (v6087 ^ v6060)
  t163 = (v6105 * v6049)
  t164 = (v6112 ^ v6101)
  t165 = (v6125 ^ v6123)
  t166 = (v6127 * v6123)
  t167 = (v6138 >> 0x3c)
  t168 = (v6147 >> 0x20)
  t169 = zext<?>(v6158)
  t170 = (v6151 >> (zext<64>(extract<7:0>(v6140)) & 0x3f))
  t171 = (v6168 ^ v6116)
  t172 = (v6161 ^ v6134)
  t173 = (v6177 * v6123)
  t174 = (v6184 ^ v6101)
  t175 = (v6195 ^ v6188)
  t176 = (v6197 | v6170)
  t177 = concat(extract<63:8>(v6134), ((v6228 == 1) ? 0x1 : 0x0))
  t178 = (v6234 ^ v6232)
  t179 = (v6236 * v6232)
  t180 = (v6247 >> 0x3c)
  t181 = (v6256 >> 0x20)
  t182 = zext<?>(v6267)
  t183 = (v6260 >> (zext<64>(extract<7:0>(v6249)) & 0x3f))
  t184 = concat(extract<63:8>(v6134), (((v6228 == 1) ? 0x1 : 0x0) & 0x1))
  t185 = (v6270 ^ v6243)
  t186 = (v6284 * v6232)
  t187 = (v6291 ^ v6101)
  t188 = concat(0x0, ((v6310 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6334)
  t190 = zext<?>(v6337)
  t191 = (v5975 ^ v6347)
  t192 = (v6349 * v6347)
  t193 = (v6360 >> 0x3c)
  t194 = (v6369 >> 0x20)
  t195 = zext<?>(v6380)
  t196 = (v6373 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t197 = (v6383 ^ v6356)
  t198 = (v6390 * v6347)
  t199 = (v6397 ^ v6101)
  t200 = (v6427 - v6429)
  t201 = (v6431 - v5963)
  t202 = (v6439 - v5946)
  t203 = (v6447 - v6217)
  t204 = (v6463 + v6455)
  t205 = (v6429 + v3935)
  t206 = (v6473 + v5950)
  t207 = (v6481 + v6217)
  t208 = (v6465 * v6345)
  t209 = (v6489 + v6501)
  t210 = (v6503 + v6497)
  t211 = (v6532 - v6530)
  t212 = (v6548 * v6530)
  t213 = (v6550 - v6544)
  t214 = (v6554 * v6562)
  t215 = (v6564 + v6544)
  t216 = (v6568 + v6530)
  t217 = -(v6568)
  t218 = (v6586 - v6530)
  t219 = (v6598 | v6600)
  t220 = (v6609 * v6602)
  t221 = (v6576 + v6611)
  t222 = (v6588 + v3837)
  t223 = (v6636 - v6611)
  t224 = (v6578 - v6611)
  t225 = (v6628 + v6662)
  t226 = (v6652 - v6662)
  t227 = (v6674 * v6345)
  t228 = (v6682 + v6666)
  t229 = (v6696 - v6694)
  t230 = (v6710 * v6694)
  t231 = (v6712 - v6706)
  t232 = (v6716 * v6562)
  t233 = (v6724 + v6706)
  t234 = (v6694 + v6728)
  t235 = -(v6728)
  t236 = (v6746 - v6694)
  t237 = (v6748 + v3770)
  t238 = (v6764 * v6615)
  t239 = (v6736 + v6766)
  t240 = (v6756 - v6766)
  t241 = (v6738 - v6766)
  t242 = (v6770 + v6794)
  t243 = (v6786 - v6794)
  t244 = (v6806 * v6345)
  t245 = (v6814 + v6798)
  t246 = (v6826 | v6542)
  t247 = (v6828 * v6846)
  t248 = (v6852 * v6848)
  t249 = (v6858 * v6848)
  t250 = (v6854 + v6846)
  t251 = (v6874 + v6860)
  t252 = (v6864 + v6892)
  t253 = (v6860 - v6892)
  t254 = (v6880 + v6906)
  t255 = (v6914 * v6596)
  t256 = (v6898 + v6924)
  t257 = (v6906 - v6924)
  t258 = (v6944 | v6660)
  t259 = (v6936 * v6946)
  t260 = (v6964 + v6928)
  t261 = (v7014 | v6968)
  t262 = (v7023 * v6988)
  t263 = (v7073 | v7066)
  t264 = (v7082 | v7075)
  t265 = (v7091 | v6896)
  t266 = (v7084 | v7021)
  t267 = (v7100 | v7093)
  t268 = (v7118 * v7116)
  t269 = (v7124 + v7120)
  t270 = (v7154 - v7147)
  t271 = (v7164 + v7156)
  t272 = (v7194 * v7166)
  t273 = -(v7282)
  t274 = (v7294 * v6345)
  t275 = (v7302 + v7286)
  t276 = (v7344 - v7346)
  t277 = (v7360 * v7346)
  t278 = (v7362 - v7356)
  t279 = (v7366 * v5342)
  t280 = (v7374 + v7356)
  t281 = (v7346 + v7378)
  t282 = (v7093 | v7107)
  t283 = -(v7378)
  t284 = (v7403 * v7396)
  t285 = concat(extract<63:8>(v6968), 0x82)
  t286 = zext<?>(v7445)
  t287 = (v7411 + v7394)
  t288 = zext<?>(v7498)
  t289 = zext<?>(v7574)
  t290 = zext<?>(v7644)
  t291 = (v7708 * v7706)
  t292 = (v7839 & 0xffffffffffffff00)
  t293 = (v7835 | v7841)
  t294 = (v7855 * v7848)
  t295 = (v7861 * v7863)
  t296 = (v7863 * v7837)
  t297 = (v7869 + v7857)
  t298 = (v7901 + v7893)
  t299 = (v7893 + v4542)
  t300 = (v7919 * v7903)
  t301 = (v7885 + v7921)
  t302 = (v7911 - v7921)
  t303 = (v7903 - v7921)
  t304 = (v7933 * v7949)
  t305 = (v7925 + v7951)
  t306 = (v7941 - v7951)
  t307 = (v7963 * v6968)
  t308 = (v7971 + v7955)
  t309 = (v7996 - v7994)
  t310 = (v8012 * v7994)
  t311 = (v8014 - v8008)
  t312 = (v8018 * v8026)
  t313 = (v8028 + v8008)
  t314 = (v8049 - v8032)
  t315 = (v8051 - v7994)
  t316 = (v8059 + v8042)
  t317 = (v8032 + v7994)
  t318 = -(v8032)
  t319 = (v8085 * v8077)
  t320 = (v8067 - v8087)
  t321 = (v8101 + v8099)
  t322 = (v8075 + v8087)
  t323 = (v8077 - v8087)
  t324 = (v8111 + v8129)
  t325 = (v8119 - v8129)
  t326 = (v8141 * v8149)
  t327 = (v8151 + v8133)
  t328 = (v8174 + v5378)
  t329 = (v8176 * v8026)
  t330 = -(v8184)
  t331 = (v8198 + v8190)
  t332 = (v8210 + v8184)
  t333 = (v8222 - v8214)
  t334 = (v8232 + v8224)
  t335 = (v8234 * v8242)
  t336 = (v8248 - v8214)
  t337 = (v8250 - v8244)
  t338 = (v8268 + v8266)
  t339 = (v8214 + v3935)
  t340 = (v8278 + v8244)
  t341 = (v8294 + v8286)
  t342 = (v8270 * v8149)
  t343 = (v8296 + v8304)
  t344 = (v8349 * v8026)
  t345 = (v8343 - v8357)
  t346 = (v8369 + v8361)
  t347 = (v8371 + 0x2e344)
  t348 = (v8361 - v8387)
  t349 = (v8242 * v8391)
  t350 = (v8391 - v8399)
  t351 = (v8413 + v8403)
  t352 = (v8403 - v8423)
  t353 = (v8437 + v8435)
  t354 = (v8439 * v8149)
  t355 = (v8451 + v8357)
  t356 = (v8459 + v8387)
  t357 = (v8467 + v8411)
  t358 = (v8475 + v8423)
  t359 = (v8483 + v8447)
  t360 = (v8499 + v8491)
  t361 = (v8501 + v7730)
  t362 = (v8685 * v8683)
  t363 = (v8691 >> 0x20)
  t364 = (v8700 >> 0x3c)
  t365 = (v8693 >> (zext<64>(extract<7:0>(v8702)) & 0x3f))
  t366 = (v8709 ^ v8687)
  t367 = (v8718 * v8683)
  t368 = (v8725 ^ v8681)
  t369 = (v8716 << 0xc)
  t370 = (v8736 | v4417)
  t371 = (v8750 * v8729)
  t372 = (v8756 ^ v8681)
  t373 = (v8758 ^ v8752)
  t374 = (v8772 * v8729)
  t375 = (v8778 - v8774)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = extract<63:56>(v3726)
  t461 = extract<55:48>(v3726)
  t462 = extract<47:40>(v3726)
  t463 = extract<39:32>(v3726)
  t464 = extract<31:24>(v3726)
  t465 = extract<23:16>(v3726)
  t466 = extract<15:8>(v3726)
  t467 = extract<63:56>(v3744)
  t468 = extract<55:48>(v3744)
  t469 = extract<47:40>(v3744)
  t470 = extract<39:32>(v3744)
  t471 = extract<31:24>(v3744)
  t472 = extract<23:16>(v3744)
  t473 = extract<15:8>(v3744)
  t474 = extract<63:56>(v3757)
  t475 = extract<55:48>(v3757)
  t476 = extract<47:40>(v3757)
  t477 = extract<39:32>(v3757)
  t478 = extract<31:24>(v3757)
  t479 = extract<23:16>(v3757)
  t480 = extract<15:8>(v3757)
  t481 = extract<63:56>(v3770)
  t482 = extract<55:48>(v3770)
  t483 = extract<47:40>(v3770)
  t484 = extract<39:32>(v3770)
  t485 = extract<31:24>(v3770)
  t486 = extract<23:16>(v3770)
  t487 = extract<15:8>(v3770)
  t488 = extract<63:56>(v3798)
  t489 = extract<55:48>(v3798)
  t490 = extract<47:40>(v3798)
  t491 = extract<39:32>(v3798)
  t492 = extract<31:24>(v3798)
  t493 = extract<23:16>(v3798)
  t494 = extract<15:8>(v3798)
  t495 = extract<63:56>(v3811)
  t496 = extract<55:48>(v3811)
  t497 = extract<47:40>(v3811)
  t498 = extract<39:32>(v3811)
  t499 = extract<31:24>(v3811)
  t500 = extract<23:16>(v3811)
  t501 = extract<15:8>(v3811)
  t502 = extract<63:56>(v3824)
  t503 = extract<55:48>(v3824)
  t504 = extract<47:40>(v3824)
  t505 = extract<39:32>(v3824)
  t506 = extract<31:24>(v3824)
  t507 = extract<23:16>(v3824)
  t508 = extract<15:8>(v3824)
  t509 = extract<63:56>(v3837)
  t510 = extract<55:48>(v3837)
  t511 = extract<47:40>(v3837)
  t512 = extract<39:32>(v3837)
  t513 = extract<31:24>(v3837)
  t514 = extract<23:16>(v3837)
  t515 = extract<15:8>(v3837)
  t516 = extract<63:56>(v3850)
  t517 = extract<55:48>(v3850)
  t518 = extract<47:40>(v3850)
  t519 = extract<39:32>(v3850)
  t520 = extract<31:24>(v3850)
  t521 = extract<23:16>(v3850)
  t522 = extract<15:8>(v3850)
  t523 = extract<63:56>(v3863)
  t524 = extract<55:48>(v3863)
  t525 = extract<47:40>(v3863)
  t526 = extract<39:32>(v3863)
  t527 = extract<31:24>(v3863)
  t528 = extract<23:16>(v3863)
  t529 = extract<15:8>(v3863)
  t530 = extract<31:0>(v4084)
  t531 = (v4086 & 0x3ffffff)
  t532 = extract<31:0>((0x3d + v3783))
  t533 = (v4097 & 0x3ffffff)
  t534 = extract<63:56>(v3783)
  t535 = extract<55:48>(v3783)
  t536 = extract<47:40>(v3783)
  t537 = extract<39:32>(v3783)
  t538 = extract<31:24>(v3783)
  t539 = extract<23:16>(v3783)
  t540 = extract<15:8>(v3783)
  t541 = extract<31:0>(v4121)
  t542 = (v4128 & 0x3ffffff)
  t543 = (v4100 - v4089)
  t544 = (extract<31:0>(v4121) + zext<?>(v4141))
  t545 = (0x3ffffff & v4147)
  t546 = (v4156 - v4131)
  t547 = (extract<15:0>(v4180) + zext<?>(v4189))
  t548 = zext<?>(v4227)
  t549 = extract<63:56>(v4335)
  t550 = extract<55:48>(v4335)
  t551 = extract<47:40>(v4335)
  t552 = extract<39:32>(v4335)
  t553 = extract<31:24>(v4335)
  t554 = extract<23:16>(v4335)
  t555 = extract<15:8>(v4335)
  t556 = (0xfff & extract<31:0>(v4331))
  t557 = extract<63:56>(v4417)
  t558 = extract<55:48>(v4417)
  t559 = extract<47:40>(v4417)
  t560 = extract<39:32>(v4417)
  t561 = extract<31:24>(v4416)
  t562 = extract<23:16>(v4416)
  t563 = extract<15:8>(v4416)
  t564 = extract<63:56>(v4542)
  t565 = extract<55:48>(v4542)
  t566 = extract<47:40>(v4542)
  t567 = extract<39:32>(v4542)
  t568 = extract<31:24>(v4542)
  t569 = extract<23:16>(v4542)
  t570 = extract<15:8>(v4542)
  t571 = extract<31:0>(v4862)
  t572 = extract<31:0>(v4946)
  t573 = extract<31:0>(v5099)
  t574 = extract<31:0>(v5207)
  t575 = (v5246 - v5253)
  t576 = extract<31:0>(v5309)
  t577 = (((v5179 == 1) ? 0x1 : 0x0) & 0x1)
  t578 = zext<?>(v5337)
  t579 = (extract<31:0>(v5292) & v5338)
  t580 = extract<63:56>(v5342)
  t581 = extract<55:48>(v5342)
  t582 = extract<47:40>(v5342)
  t583 = extract<39:32>(v5342)
  t584 = extract<31:24>(v5341)
  t585 = extract<23:16>(v5341)
  t586 = extract<15:8>(v5341)
  t587 = extract<63:56>(v5378)
  t588 = extract<55:48>(v5378)
  t589 = extract<47:40>(v5378)
  t590 = extract<39:32>(v5378)
  t591 = extract<31:24>(v5378)
  t592 = extract<23:16>(v5378)
  t593 = extract<15:8>(v5378)
  t594 = extract<31:0>(v5442)
  t595 = extract<31:0>(v5514)
  t596 = extract<31:0>(v5588)
  t597 = extract<63:56>(v5489)
  t598 = extract<55:48>(v5489)
  t599 = extract<47:40>(v5489)
  t600 = extract<39:32>(v5489)
  t601 = extract<31:24>(v5489)
  t602 = extract<23:16>(v5489)
  t603 = extract<15:8>(v5489)
  t604 = extract<31:0>(v5739)
  t605 = (v5785 - v5792)
  t606 = extract<31:0>(v5830)
  t607 = (((v5716 == 1) ? 0x1 : 0x0) & 0x1)
  t608 = zext<?>(v5858)
  t609 = (extract<31:0>(v5811) & v5859)
  t610 = extract<63:56>(v5863)
  t611 = extract<55:48>(v5863)
  t612 = extract<47:40>(v5863)
  t613 = extract<39:32>(v5863)
  t614 = extract<31:24>(v5862)
  t615 = extract<23:16>(v5862)
  t616 = extract<15:8>(v5862)
  t617 = extract<63:56>(v5899)
  t618 = extract<55:48>(v5899)
  t619 = extract<47:40>(v5899)
  t620 = extract<39:32>(v5899)
  t621 = extract<31:24>(v5899)
  t622 = extract<23:16>(v5899)
  t623 = extract<15:8>(v5899)
  t624 = extract<63:56>(v5950)
  t625 = extract<55:48>(v5950)
  t626 = extract<47:40>(v5950)
  t627 = extract<39:32>(v5950)
  t628 = extract<31:24>(v5950)
  t629 = extract<23:16>(v5950)
  t630 = extract<15:8>(v5950)
  t631 = extract<31:0>(v5992)
  t632 = extract<31:0>(v6066)
  t633 = extract<31:0>(v6140)
  t634 = extract<31:0>(v6249)
  t635 = (v6295 - v6302)
  t636 = (((v6228 == 1) ? 0x1 : 0x0) & 0x1)
  t637 = zext<?>(v6333)
  t638 = (extract<31:0>(v6331) & v6334)
  t639 = extract<31:0>(v6362)
  t640 = extract<63:56>(v6408)
  t641 = extract<55:48>(v6408)
  t642 = extract<47:40>(v6408)
  t643 = extract<39:32>(v6408)
  t644 = extract<31:24>(v6408)
  t645 = extract<23:16>(v6408)
  t646 = extract<15:8>(v6408)
  t647 = extract<63:56>(v6511)
  t648 = extract<55:48>(v6511)
  t649 = extract<47:40>(v6511)
  t650 = extract<39:32>(v6511)
  t651 = extract<31:24>(v6511)
  t652 = extract<23:16>(v6511)
  t653 = extract<15:8>(v6511)
  t654 = extract<63:56>(v6602)
  t655 = extract<55:48>(v6602)
  t656 = extract<47:40>(v6602)
  t657 = extract<39:32>(v6602)
  t658 = extract<31:24>(v6602)
  t659 = extract<23:16>(v6602)
  t660 = extract<15:8>(v6602)
  t661 = extract<63:56>(v6828)
  t662 = extract<55:48>(v6828)
  t663 = extract<47:40>(v6828)
  t664 = extract<39:32>(v6828)
  t665 = extract<31:24>(v6828)
  t666 = extract<23:16>(v6828)
  t667 = extract<15:8>(v6828)
  t668 = extract<63:56>(v6968)
  t669 = extract<55:48>(v6968)
  t670 = extract<47:40>(v6968)
  t671 = extract<39:32>(v6968)
  t672 = extract<31:24>(v6968)
  t673 = extract<23:16>(v6968)
  t674 = extract<15:8>(v6968)
  t675 = extract<63:56>(v7045)
  t676 = extract<55:48>(v7045)
  t677 = extract<47:40>(v7045)
  t678 = extract<39:32>(v7045)
  t679 = extract<31:24>(v7045)
  t680 = extract<23:16>(v7045)
  t681 = extract<15:8>(v7045)
  t682 = extract<63:56>(v7126)
  t683 = extract<55:48>(v7126)
  t684 = extract<47:40>(v7126)
  t685 = extract<39:32>(v7126)
  t686 = extract<31:24>(v7126)
  t687 = extract<23:16>(v7126)
  t688 = extract<15:8>(v7126)
  t689 = extract<63:56>(v6345)
  t690 = extract<55:48>(v6345)
  t691 = extract<47:40>(v6345)
  t692 = extract<39:32>(v6345)
  t693 = extract<31:24>(v6337)
  t694 = extract<23:16>(v6337)
  t695 = extract<15:8>(v6337)
  t696 = extract<63:56>(v7215)
  t697 = extract<55:48>(v7215)
  t698 = extract<47:40>(v7215)
  t699 = extract<39:32>(v7215)
  t700 = extract<31:24>(v7215)
  t701 = extract<23:16>(v7215)
  t702 = extract<15:8>(v7215)
  t703 = extract<31:0>(v7443)
  t704 = extract<63:56>(v7730)
  t705 = extract<55:48>(v7730)
  t706 = extract<47:40>(v7730)
  t707 = extract<39:32>(v7730)
  t708 = extract<31:24>(v7730)
  t709 = extract<23:16>(v7730)
  t710 = extract<15:8>(v7730)
  t711 = extract<63:56>(v6686)
  t712 = extract<55:48>(v6686)
  t713 = extract<47:40>(v6686)
  t714 = extract<39:32>(v6686)
  t715 = extract<31:24>(v6686)
  t716 = extract<23:16>(v6686)
  t717 = extract<15:8>(v6686)
  t718 = extract<63:56>(v6818)
  t719 = extract<55:48>(v6818)
  t720 = extract<47:40>(v6818)
  t721 = extract<39:32>(v6818)
  t722 = extract<31:24>(v6818)
  t723 = extract<23:16>(v6818)
  t724 = extract<15:8>(v6818)
  t725 = extract<63:56>(v6970)
  t726 = extract<55:48>(v6970)
  t727 = extract<47:40>(v6970)
  t728 = extract<39:32>(v6970)
  t729 = extract<31:24>(v6970)
  t730 = extract<23:16>(v6970)
  t731 = extract<15:8>(v6970)
  t732 = extract<63:56>(v7776)
  t733 = extract<55:48>(v7776)
  t734 = extract<47:40>(v7776)
  t735 = extract<39:32>(v7776)
  t736 = extract<31:24>(v7776)
  t737 = extract<23:16>(v7776)
  t738 = extract<15:8>(v7776)
  t739 = extract<63:56>(v7710)
  t740 = extract<55:48>(v7710)
  t741 = extract<47:40>(v7710)
  t742 = extract<39:32>(v7710)
  t743 = extract<31:24>(v7710)
  t744 = extract<23:16>(v7710)
  t745 = extract<15:8>(v7710)
  t746 = extract<63:56>(v7800)
  t747 = extract<55:48>(v7800)
  t748 = extract<47:40>(v7800)
  t749 = extract<39:32>(v7800)
  t750 = extract<31:24>(v7800)
  t751 = extract<23:16>(v7800)
  t752 = extract<15:8>(v7800)
  t753 = extract<63:56>(v7306)
  t754 = extract<55:48>(v7306)
  t755 = extract<47:40>(v7306)
  t756 = extract<39:32>(v7306)
  t757 = extract<31:24>(v7306)
  t758 = extract<23:16>(v7306)
  t759 = extract<15:8>(v7306)
  t760 = extract<63:56>(v7464)
  t761 = extract<55:48>(v7464)
  t762 = extract<47:40>(v7464)
  t763 = extract<39:32>(v7464)
  t764 = extract<31:24>(v7464)
  t765 = extract<23:16>(v7464)
  t766 = extract<15:8>(v7464)
  t767 = extract<63:56>(v7975)
  t768 = extract<55:48>(v7975)
  t769 = extract<47:40>(v7975)
  t770 = extract<39:32>(v7975)
  t771 = extract<31:24>(v7975)
  t772 = extract<23:16>(v7975)
  t773 = extract<15:8>(v7975)
  t774 = extract<63:56>(v8155)
  t775 = extract<55:48>(v8155)
  t776 = extract<47:40>(v8155)
  t777 = extract<39:32>(v8155)
  t778 = extract<31:24>(v8155)
  t779 = extract<23:16>(v8155)
  t780 = extract<15:8>(v8155)
  t781 = extract<63:56>(v8308)
  t782 = extract<55:48>(v8308)
  t783 = extract<47:40>(v8308)
  t784 = extract<39:32>(v8308)
  t785 = extract<31:24>(v8308)
  t786 = extract<23:16>(v8308)
  t787 = extract<15:8>(v8308)
  t788 = extract<63:56>(v8555)
  t789 = extract<55:48>(v8555)
  t790 = extract<47:40>(v8555)
  t791 = extract<39:32>(v8555)
  t792 = extract<31:24>(v8555)
  t793 = extract<23:16>(v8555)
  t794 = extract<15:8>(v8555)
  t795 = extract<63:56>(v8563)
  t796 = extract<55:48>(v8563)
  t797 = extract<47:40>(v8563)
  t798 = extract<39:32>(v8563)
  t799 = extract<31:24>(v8563)
  t800 = extract<23:16>(v8563)
  t801 = extract<15:8>(v8563)
  t802 = extract<63:56>(v8595)
  t803 = extract<55:48>(v8595)
  t804 = extract<47:40>(v8595)
  t805 = extract<39:32>(v8595)
  t806 = extract<31:24>(v8595)
  t807 = extract<23:16>(v8595)
  t808 = extract<15:8>(v8595)
  t809 = extract<63:56>(v8593)
  t810 = extract<55:48>(v8593)
  t811 = extract<47:40>(v8593)
  t812 = extract<39:32>(v8593)
  t813 = extract<31:24>(v8593)
  t814 = extract<23:16>(v8593)
  t815 = extract<15:8>(v8593)
  t816 = extract<7:0>(v8774)
  t817 = (0x2 * extract<7:0>(v8774))
  t818 = (0x3 * extract<7:0>(v8774))
  t819 = (0x4 * extract<7:0>(v8774))
  t820 = (0x5 * extract<7:0>(v8774))
  t821 = (0x6 * extract<7:0>(v8774))
  t822 = (0x7 * extract<7:0>(v8774))
  t823 = (0x8 * extract<7:0>(v8774))
  t824 = (0x9 * extract<7:0>(v8774))
  t825 = (0xa * extract<7:0>(v8774))
  t826 = (0xb * extract<7:0>(v8774))
  t827 = (0xc * extract<7:0>(v8774))
  t828 = (0xd * extract<7:0>(v8774))
  t829 = (0xe * extract<7:0>(v8774))
  t830 = (0xf * extract<7:0>(v8774))
  t831 = (0x10 * extract<7:0>(v8774))
  t832 = (0x11 * extract<7:0>(v8774))
  t833 = (0x12 * extract<7:0>(v8774))
  t834 = (0x13 * extract<7:0>(v8774))
  t835 = (0x14 * extract<7:0>(v8774))
  t836 = (0x15 * extract<7:0>(v8774))
  t837 = (0x16 * extract<7:0>(v8774))
  t838 = (0x17 * extract<7:0>(v8774))
  t839 = (0x18 * extract<7:0>(v8774))
  t840 = (0x19 * extract<7:0>(v8774))
  t841 = (0x1a * extract<7:0>(v8774))
  t842 = (0x1b * extract<7:0>(v8774))
  t843 = (0x1c * extract<7:0>(v8774))
  t844 = (0x1d * extract<7:0>(v8774))
  t845 = (0x1e * extract<7:0>(v8774))
  t846 = (0x1f * extract<7:0>(v8774))
  t847 = (0x20 * extract<7:0>(v8774))
  t848 = (0x21 * extract<7:0>(v8774))
  t849 = (0x22 * extract<7:0>(v8774))
  t850 = (0x23 * extract<7:0>(v8774))
  t851 = (0x24 * extract<7:0>(v8774))
  t852 = (0x25 * extract<7:0>(v8774))
  t853 = (0x26 * extract<7:0>(v8774))
  t854 = (0x27 * extract<7:0>(v8774))
  t855 = (0x28 * extract<7:0>(v8774))
  t856 = (0x29 * extract<7:0>(v8774))
  t857 = (0x2a * extract<7:0>(v8774))
  t858 = (0x2b * extract<7:0>(v8774))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14229a79e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14210386f: mov rbp, rsp
    rbp = v2770;

    // 0x142103880: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142103888: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142103894: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1421038b7: mov rsi, r9
    rsi = v2829;

    // 0x1421038ba: xor rsi, rax
    rsi = v2831;

    // 0x1421038c1: mov rdx, rsi
    rdx = v2842;

    // 0x1421038d3: mov rbx, rsi
    rbx = v2842;

    // 0x1421038f2: mov rsi, r9
    rsi = v2829;

    // 0x1421038f5: xor rsi, rax
    rsi = v2903;

    // 0x1421038fc: mov rdx, rsi
    rdx = v2914;

    // 0x142103903: mov r8, rsi
    r8 = v2914;

    // 0x142103932: mov r8, r9
    r8 = v2829;

    // 0x142103935: xor r8, rsi
    r8 = v2974;

    // 0x14210393c: mov rdx, r8
    rdx = v2985;

    // 0x142103943: mov r10, r8
    r10 = v2985;

    // 0x142103996: mov r8, r9
    r8 = v2829;

    // 0x142103999: xor r8, rax
    r8 = v3083;

    // 0x1421039a0: mov rdx, r8
    rdx = v3094;

    // 0x1421039a7: mov r10, r8
    r10 = v3094;

    // 0x1421039e6: mov r10, r11
    r10 = v2818;

    // 0x142103a21: sub r14, r15
    r14 = v3269;

    // 0x142103a27: add rdi, r15
    rdi = v3285;

    // 0x142103a2a: imul r14, rcx
    r14 = v3277;

    // 0x142103a3b: xor r9, r14
    r9 = v3313;

    // 0x142103a42: mov rdx, r9
    rdx = v3322;

    // 0x142103a49: mov r15, r9
    r15 = v3322;

    // 0x142103a71: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x142103a86: mov r9, rcx
    r9 = v3387;

    // 0x142103a89: mov rsi, rcx
    rsi = v3387;

    // 0x142103a93: mov rdx, r9
    rdx = v3402;

    // 0x142103a9a: mov rbx, r9
    rbx = v3402;

    // 0x142103ab5: mov r12, rsi
    r12 = v3393;

    // 0x142103abf: mov rdx, r12
    rdx = v3453;

    // 0x142103ac6: mov r9, r12
    r9 = v3453;

    // 0x142103aec: mov r15, rsi
    r15 = v3393;

    // 0x142103afd: mov rdx, r15
    rdx = v3530;

    // 0x142103b04: mov r12, r15
    r12 = v3530;

    // 0x142103b4c: mov r15, rsi
    r15 = v3393;

    // 0x142103b56: mov rdx, r15
    rdx = v3630;

    // 0x142103b5d: mov r12, r15
    r12 = v3630;

    // 0x142103ba6: xor rdx, qword ptr [r11 + 0x100]
    rdx = t1;

    // 0x142103bb4: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x142103bbf: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x142103bca: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x142103bd2: mov r12, qword ptr [r11 + 0x88]
    r12 = v2058;

    // 0x142103bd9: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x142103be7: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x142103bf5: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x142103c00: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x142103c0b: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x142103c19: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x142103c27: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x142103c35: mov r14, qword ptr [r11]
    r14 = v2710;

    // 0x142103c50: mov rdi, rcx
    rdi = v3880;

    // 0x142103c72: add r14, rax
    r14 = v3876;

    // 0x142103c8a: or rcx, rbx
    rcx = v3895;

    // 0x142103ca2: mov rdx, r13
    rdx = v4005;

    // 0x142103ca8: sub rdx, rax
    rdx = v4009;

    // 0x142103cab: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3224;

    // 0x142103caf: imul rdx, rsi
    rdx = v4017;

    // 0x142103cde: mov r11, r10
    r11 = v3184;

    // 0x142103ceb: mov rbx, r12
    rbx = v3783;

    // 0x142103cee: mov r14d, ebx
    r14 = t2;

    // 0x142103cf1: and r14d, r8d
    r14 = t3;

    // 0x142103cf4: lea edi, [r12 + 0x3d]
    rdi = t4;

    // 0x142103cf9: and edi, r8d
    rdi = t5;

    // 0x142103cfc: mov r15, r12
    r15 = v3783;

    // 0x142103d03: shr r15, 0x1a
    r15 = t6;

    // 0x142103d07: mov r12d, r15d
    r12 = t7;

    // 0x142103d0a: and r12d, r8d
    r12 = t8;

    // 0x142103d10: adc r15d, 0
    r15 = t9;

    // 0x142103d14: and r8d, r15d
    r8 = t10;

    // 0x142103d17: shl r15, 0x1a
    r15 = t11;

    // 0x142103d1b: or rdi, r15
    rdi = t12;

    // 0x142103d1e: mov r14, rbx
    r14 = v4084;

    // 0x142103d21: shr r14, 0x34
    r14 = t13;

    // 0x142103d28: lea rcx, [rax + rcx]
    rcx = v3984;

    // 0x142103d2c: adc r14w, 0
    r14 = t14;

    // 0x142103d45: and rcx, rdi
    rcx = t15;

    // 0x142103d48: movzx edx, r14w
    rdx = t16;

    // 0x142103d4c: shl rdx, 0x34
    rdx = t17;

    // 0x142103d50: sub rcx, r13
    rcx = t18;

    // 0x142103d53: add rcx, rdx
    rcx = t19;

    // 0x142103d56: imul rcx, r9
    rcx = v4246;

    // 0x142103d5a: mov r14, qword ptr [rbp - 0x50]
    r14 = v2805;

    // 0x142103d62: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2803;

    // 0x142103d69: mov rdx, rbx
    rdx = v4271;

    // 0x142103d6f: mov r10, r13
    r10 = v4005;

    // 0x142103d92: mov r8, r11
    r8 = v4078;

    // 0x142103d9b: mov r13, qword ptr [rbp - 0x48]
    r13 = v3811;

    // 0x142103d9f: mov rax, r13
    rax = v4331;

    // 0x142103da2: shr rax, cl
    rax = t20;

    // 0x142103dac: imul rdi, r9
    rdi = v4304;

    // 0x142103dd1: imul rdi, r9
    rdi = v4387;

    // 0x142103de4: and ecx, r13d
    rcx = t21;

    // 0x142103e08: imul rdi, rsi
    rdi = v4454;

    // 0x142103e0c: mov r11, rsi
    r11 = v4025;

    // 0x142103e21: mov r15, rax
    r15 = v4485;

    // 0x142103e37: mov rcx, r8
    rcx = v4314;

    // 0x142103e4a: mov r12, rcx
    r12 = v4517;

    // 0x142103e5a: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t22;

    // 0x142103e69: sub rdx, r10
    rdx = t23;

    // 0x142103e70: sub rdx, rdi
    rdx = t24;

    // 0x142103e76: imul rdx, rax
    rdx = v4567;

    // 0x142103e7a: mov r10, rax
    r10 = v4519;

    // 0x142103e81: add rcx, rdx
    rcx = t25;

    // 0x142103e84: sub r8, rdx
    r8 = t26;

    // 0x142103e91: add rdx, r8
    rdx = t27;

    // 0x142103eb3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3785;

    // 0x142103ecd: imul r8, r10
    r8 = v4663;

    // 0x142103f04: imul r14, r9
    r14 = v4702;

    // 0x142103f08: add rdi, r14
    rdi = v4736;

    // 0x142103f0b: imul rdx, r9
    rdx = v4618;

    // 0x142103f24: mov rax, qword ptr [rbp - 0x28]
    rax = v3250;

    // 0x142103f38: mov rax, r15
    rax = v4487;

    // 0x142103f3b: or rax, r9
    rax = v4080;

    // 0x142103f3e: imul rax, rcx
    rax = v4795;

    // 0x142103f56: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3824;

    // 0x142103f5a: mov r8, rdi
    r8 = v4845;

    // 0x142103f5d: xor r8, rax
    r8 = t28;

    // 0x142103f60: imul r8, rax
    r8 = t29;

    // 0x142103f64: mov rsi, r8
    rsi = v4856;

    // 0x142103f67: shr rsi, 0x3c
    rsi = t30;

    // 0x142103f78: mov r14, r8
    r14 = v4856;

    // 0x142103f7d: shr r14, cl
    r14 = t31;

    // 0x142103f80: mov ecx, esi
    rcx = t32;

    // 0x142103f82: shr r14, cl
    r14 = t33;

    // 0x142103f85: xor r14, r8
    r14 = t34;

    // 0x142103f88: imul r14, rax
    r14 = t35;

    // 0x142103f96: mov r15, rdi
    r15 = v4845;

    // 0x142103f99: xor r15, rax
    r15 = t36;

    // 0x142103f9c: imul r15, rax
    r15 = t37;

    // 0x142103fa0: mov rsi, r15
    rsi = v4940;

    // 0x142103fa3: shr rsi, 0x3c
    rsi = t38;

    // 0x142103fa7: mov r8, r15
    r8 = v4940;

    // 0x142103fac: shr r8, cl
    r8 = t39;

    // 0x142103faf: mov ecx, esi
    rcx = t40;

    // 0x142103fb1: shr r8, cl
    r8 = t41;

    // 0x142103fb4: xor r8, r15
    r8 = t42;

    // 0x142103fb7: imul r8, rax
    r8 = t43;

    // 0x142103fbb: mov r9, r11
    r9 = v4466;

    // 0x142103fc4: mov r11, qword ptr [rbp - 0x10]
    r11 = v3920;

    // 0x142103fc8: mov rax, r11
    rax = v4996;

    // 0x142103fdf: sub rax, r11
    rax = v5019;

    // 0x142103fe9: imul rax, rcx
    rax = v5021;

    // 0x142103fed: xor r14, r8
    r14 = t44;

    // 0x142103ffc: xor r15, r14
    r15 = t45;

    // 0x142103fff: setne cl
    rcx = t46;

    // 0x142104013: mov r12, rdi
    r12 = v4845;

    // 0x142104016: xor r12, r14
    r12 = t47;

    // 0x142104019: imul r12, r14
    r12 = t48;

    // 0x14210401d: mov rsi, r12
    rsi = v5093;

    // 0x142104020: shr rsi, 0x3c
    rsi = t49;

    // 0x142104024: mov r13, r12
    r13 = v5093;

    // 0x142104029: shr r13, cl
    r13 = t50;

    // 0x14210402c: mov ecx, esi
    rcx = t51;

    // 0x14210402e: shr r13, cl
    r13 = t52;

    // 0x142104031: xor r13, r12
    r13 = t53;

    // 0x142104034: imul r13, r14
    r13 = t54;

    // 0x142104038: xor r13, r8
    r13 = t55;

    // 0x142104047: xor rcx, r13
    rcx = t56;

    // 0x14210404a: setne sil
    rsi = t57;

    // 0x142104055: or rcx, r15
    rcx = t58;

    // 0x142104058: sete r14b
    r14 = t59;

    // 0x14210405c: and r14b, r9b
    r14 = t60;

    // 0x142104069: mov r15, rdi
    r15 = v4845;

    // 0x14210406c: xor r15, r10
    r15 = t61;

    // 0x14210406f: imul r15, r10
    r15 = t62;

    // 0x142104073: mov rsi, r15
    rsi = v5201;

    // 0x142104076: shr rsi, 0x3c
    rsi = t63;

    // 0x14210407a: mov r12, r15
    r12 = v5201;

    // 0x14210407f: shr r12, cl
    r12 = t64;

    // 0x142104082: mov ecx, esi
    rcx = t65;

    // 0x142104084: shr r12, cl
    r12 = t66;

    // 0x142104087: xor r12, r15
    r12 = t67;

    // 0x14210408a: imul r12, r10
    r12 = t68;

    // 0x14210408e: xor r12, r8
    r12 = t69;

    // 0x1421040a3: setne r9b
    r9 = t70;

    // 0x1421040ae: sete sil
    rsi = t71;

    // 0x1421040b2: mov rbx, rsi
    rbx = v5290;

    // 0x1421040bf: xor rdi, r10
    rdi = t72;

    // 0x1421040c2: imul rdi, r10
    rdi = t73;

    // 0x1421040c6: mov rsi, rdi
    rsi = v5303;

    // 0x1421040c9: shr rsi, 0x3c
    rsi = t74;

    // 0x1421040cd: mov r15, rdi
    r15 = v5303;

    // 0x1421040d2: shr r15, cl
    r15 = t75;

    // 0x1421040d5: mov ecx, esi
    rcx = t76;

    // 0x1421040d7: shr r15, cl
    r15 = t77;

    // 0x1421040da: movzx ecx, r14b
    rcx = t78;

    // 0x1421040de: and ebx, ecx
    rbx = t79;

    // 0x1421040e4: xor r15, rdi
    r15 = t80;

    // 0x1421040e7: imul r15, r10
    r15 = t81;

    // 0x1421040eb: xor r15, r8
    r15 = t82;

    // 0x1421040ee: sub r15, r11
    r15 = v5371;

    // 0x1421040f8: mov rcx, r15
    rcx = v5378;

    // 0x1421040fb: sub rcx, rax
    rcx = t83;

    // 0x142104108: add rdx, rcx
    rdx = t84;

    // 0x14210410b: imul rdx, rbx
    rdx = t85;

    // 0x14210410f: mov rbx, rdx
    rbx = v5417;

    // 0x14210411c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3770;

    // 0x142104120: mov r10, r12
    r10 = v5425;

    // 0x142104123: xor r10, r9
    r10 = t86;

    // 0x142104126: imul r10, r9
    r10 = t87;

    // 0x14210412a: mov rsi, r10
    rsi = v5436;

    // 0x14210412d: shr rsi, 0x3c
    rsi = t88;

    // 0x142104131: mov r13, qword ptr [rbp - 0x70]
    r13 = v4530;

    // 0x14210413e: mov r8, r10
    r8 = v5436;

    // 0x142104143: shr r8, cl
    r8 = t89;

    // 0x142104146: mov ecx, esi
    rcx = t90;

    // 0x142104148: shr r8, cl
    r8 = t91;

    // 0x14210414b: add rbx, rax
    rbx = t92;

    // 0x142104158: mov r15, r12
    r15 = v5425;

    // 0x14210415b: xor r15, r14
    r15 = t93;

    // 0x14210415e: imul r15, r14
    r15 = t94;

    // 0x142104162: mov rsi, r15
    rsi = v5508;

    // 0x142104165: shr rsi, 0x3c
    rsi = t95;

    // 0x142104169: mov rax, r15
    rax = v5508;

    // 0x14210416e: shr rax, cl
    rax = t96;

    // 0x142104171: mov ecx, esi
    rcx = t97;

    // 0x142104173: shr rax, cl
    rax = t98;

    // 0x142104176: xor r8, r10
    r8 = t99;

    // 0x142104179: imul r8, r9
    r8 = t100;

    // 0x14210417d: xor rax, r15
    rax = t101;

    // 0x142104180: imul rax, r14
    rax = t102;

    // 0x142104184: xor rax, r8
    rax = t103;

    // 0x142104191: mov r10, r12
    r10 = v5425;

    // 0x142104194: xor r10, r9
    r10 = t104;

    // 0x142104197: imul r10, r9
    r10 = t105;

    // 0x14210419b: mov rsi, r10
    rsi = v5582;

    // 0x14210419e: shr rsi, 0x3c
    rsi = t106;

    // 0x1421041a2: mov r14, r10
    r14 = v5582;

    // 0x1421041a7: shr r14, cl
    r14 = t107;

    // 0x1421041aa: mov ecx, esi
    rcx = t108;

    // 0x1421041ac: shr r14, cl
    r14 = t109;

    // 0x1421041b9: xor rcx, rax
    rcx = t110;

    // 0x1421041bc: xor r14, r10
    r14 = t111;

    // 0x1421041bf: imul r14, r9
    r14 = t112;

    // 0x1421041c3: xor r14, r8
    r14 = t113;

    // 0x1421041d0: xor rsi, r14
    rsi = t114;

    // 0x1421041d6: mov r11, qword ptr [rbp - 0x30]
    r11 = v4519;

    // 0x1421041dd: mov r15, qword ptr [rbp - 0x98]
    r15 = v5000;

    // 0x1421041e4: sub r15, rbx
    r15 = t115;

    // 0x1421041f5: add rdi, r15
    rdi = t116;

    // 0x142104200: imul rdi, rax
    rdi = v5686;

    // 0x142104204: or rsi, rcx
    rsi = t117;

    // 0x142104207: sete r9b
    r9 = t118;

    // 0x142104215: mov rax, r12
    rax = v5425;

    // 0x142104218: mov r14, r12
    r14 = v5425;

    // 0x14210421b: xor r14, r10
    r14 = t119;

    // 0x14210421e: imul r14, r10
    r14 = t120;

    // 0x142104222: mov rsi, r14
    rsi = v5733;

    // 0x142104225: shr rsi, 0x3c
    rsi = t121;

    // 0x142104229: mov r12, r14
    r12 = v5733;

    // 0x14210422e: shr r12, cl
    r12 = t122;

    // 0x142104231: mov ecx, esi
    rcx = t123;

    // 0x142104233: shr r12, cl
    r12 = t124;

    // 0x142104236: and r9b, r11b
    r9 = t125;

    // 0x142104239: xor r12, r14
    r12 = t126;

    // 0x14210423c: imul r12, r10
    r12 = t127;

    // 0x142104240: xor r12, r8
    r12 = t128;

    // 0x142104252: sete sil
    rsi = t129;

    // 0x142104256: mov r14, rsi
    r14 = v5809;

    // 0x142104263: mov r11, rax
    r11 = v5722;

    // 0x142104266: xor r11, r10
    r11 = t130;

    // 0x142104269: imul r11, r10
    r11 = t131;

    // 0x14210426d: mov rsi, r11
    rsi = v5824;

    // 0x142104270: shr rsi, 0x3c
    rsi = t132;

    // 0x142104274: mov r12, r11
    r12 = v5824;

    // 0x142104279: shr r12, cl
    r12 = t133;

    // 0x14210427c: mov ecx, esi
    rcx = t134;

    // 0x14210427e: shr r12, cl
    r12 = t135;

    // 0x142104281: movzx ecx, r9b
    rcx = t136;

    // 0x142104285: and r14d, ecx
    r14 = t137;

    // 0x14210428c: xor r12, r11
    r12 = t138;

    // 0x14210428f: imul r12, r10
    r12 = t139;

    // 0x142104293: xor r12, r8
    r12 = t140;

    // 0x142104296: sub r12, qword ptr [rbp - 0x10]
    r12 = v5892;

    // 0x1421042a1: mov rcx, r12
    rcx = v5899;

    // 0x1421042a4: sub rcx, rbx
    rcx = t141;

    // 0x1421042a7: sub rcx, rdi
    rcx = t142;

    // 0x1421042b4: add r9, rcx
    r9 = t143;

    // 0x1421042b7: imul r9, r14
    r9 = t144;

    // 0x1421042bb: lea rax, [rdi + r9]
    rax = t145;

    // 0x1421042c6: mov rbx, rdi
    rbx = v5707;

    // 0x1421042c9: sub r15, rax
    r15 = t146;

    // 0x1421042d6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3783;

    // 0x1421042da: mov r12, rdi
    r12 = v5975;

    // 0x1421042dd: xor r12, r11
    r12 = t147;

    // 0x1421042e0: imul r12, r11
    r12 = t148;

    // 0x1421042e4: mov rsi, r12
    rsi = v5986;

    // 0x1421042e7: shr rsi, 0x3c
    rsi = t149;

    // 0x1421042ee: mov rax, r13
    rax = v5449;

    // 0x1421042f7: mov r14, r12
    r14 = v5986;

    // 0x1421042fc: shr r14, cl
    r14 = t150;

    // 0x1421042ff: mov ecx, esi
    rcx = t151;

    // 0x142104301: shr r14, cl
    r14 = t152;

    // 0x14210430e: add r10, r15
    r10 = t153;

    // 0x14210431b: mov rsi, rdi
    rsi = v5975;

    // 0x14210431e: xor rsi, r13
    rsi = t154;

    // 0x142104321: imul rsi, r13
    rsi = t155;

    // 0x142104325: mov r8, rsi
    r8 = v6060;

    // 0x142104328: shr r8, 0x3c
    r8 = t156;

    // 0x14210432c: mov r15, rsi
    r15 = v6060;

    // 0x142104331: shr r15, cl
    r15 = t157;

    // 0x142104334: mov ecx, r8d
    rcx = t158;

    // 0x142104337: shr r15, cl
    r15 = t159;

    // 0x14210433a: xor r14, r12
    r14 = t160;

    // 0x14210433d: imul r14, r11
    r14 = t161;

    // 0x142104341: xor r15, rsi
    r15 = t162;

    // 0x142104344: imul r15, r13
    r15 = t163;

    // 0x142104348: xor r15, r14
    r15 = t164;

    // 0x142104355: mov r11, rdi
    r11 = v5975;

    // 0x142104358: xor r11, r8
    r11 = t165;

    // 0x14210435b: imul r11, r8
    r11 = t166;

    // 0x14210435f: mov rsi, r11
    rsi = v6134;

    // 0x142104362: shr rsi, 0x3c
    rsi = t167;

    // 0x142104366: mov r12, r11
    r12 = v6134;

    // 0x14210436b: shr r12, cl
    r12 = t168;

    // 0x14210436e: mov ecx, esi
    rcx = t169;

    // 0x142104370: shr r12, cl
    r12 = t170;

    // 0x14210437d: xor rcx, r15
    rcx = t171;

    // 0x142104380: xor r12, r11
    r12 = t172;

    // 0x142104383: imul r12, r8
    r12 = t173;

    // 0x142104387: xor r12, r14
    r12 = t174;

    // 0x142104394: xor rsi, r12
    rsi = t175;

    // 0x14210439a: mov rax, qword ptr [rbp - 0x60]
    rax = v4080;

    // 0x1421043a5: imul r10, r8
    r10 = v6041;

    // 0x1421043a9: mov r13, r8
    r13 = v6215;

    // 0x1421043ac: or rsi, rcx
    rsi = t176;

    // 0x1421043af: sete r11b
    r11 = t177;

    // 0x1421043bd: mov r15, rdi
    r15 = v5975;

    // 0x1421043c0: xor r15, r8
    r15 = t178;

    // 0x1421043c3: imul r15, r8
    r15 = t179;

    // 0x1421043c7: mov rsi, r15
    rsi = v6243;

    // 0x1421043ca: shr rsi, 0x3c
    rsi = t180;

    // 0x1421043ce: mov r12, r15
    r12 = v6243;

    // 0x1421043d3: shr r12, cl
    r12 = t181;

    // 0x1421043d6: mov ecx, esi
    rcx = t182;

    // 0x1421043d8: shr r12, cl
    r12 = t183;

    // 0x1421043db: and r11b, al
    r11 = t184;

    // 0x1421043de: xor r12, r15
    r12 = t185;

    // 0x1421043e1: imul r12, r8
    r12 = t186;

    // 0x1421043e5: xor r12, r14
    r12 = t187;

    // 0x1421043ff: mov rax, qword ptr [rbp - 0x58]
    rax = v4824;

    // 0x142104413: sete sil
    rsi = t188;

    // 0x142104417: movzx ecx, r11b
    rcx = t189;

    // 0x14210441b: and esi, ecx
    rsi = t190;

    // 0x14210441d: mov r15, rsi
    r15 = v6338;

    // 0x14210442a: xor rdi, rax
    rdi = t191;

    // 0x14210442d: imul rdi, rax
    rdi = t192;

    // 0x142104431: mov rsi, rdi
    rsi = v6356;

    // 0x142104434: shr rsi, 0x3c
    rsi = t193;

    // 0x142104438: mov r11, rdi
    r11 = v6356;

    // 0x14210443d: shr r11, cl
    r11 = t194;

    // 0x142104440: mov ecx, esi
    rcx = t195;

    // 0x142104442: shr r11, cl
    r11 = t196;

    // 0x142104445: xor r11, rdi
    r11 = t197;

    // 0x142104448: imul r11, rax
    r11 = t198;

    // 0x14210444c: xor r11, r14
    r11 = t199;

    // 0x14210444f: sub r11, qword ptr [rbp - 0x10]
    r11 = v6401;

    // 0x142104457: mov rcx, r11
    rcx = v6408;

    // 0x14210445a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5489;

    // 0x14210445e: sub rcx, rdx
    rcx = t200;

    // 0x142104461: sub rcx, rbx
    rcx = t201;

    // 0x142104464: sub rcx, r9
    rcx = t202;

    // 0x142104467: sub rcx, r10
    rcx = t203;

    // 0x142104474: add rax, rcx
    rax = t204;

    // 0x142104477: add rdx, qword ptr [rbp - 0xb8]
    rdx = t205;

    // 0x14210447e: add rdx, qword ptr [rbp - 0xc0]
    rdx = t206;

    // 0x142104485: add rdx, r10
    rdx = t207;

    // 0x142104488: imul rax, r15
    rax = t208;

    // 0x142104496: add rdx, rcx
    rdx = t209;

    // 0x142104499: add rdx, rax
    rdx = t210;

    // 0x1421044a0: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3744;

    // 0x1421044a7: mov rax, qword ptr [rbp - 0x48]
    rax = v3811;

    // 0x1421044ab: sub rax, rdx
    rax = t211;

    // 0x1421044ae: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5029;

    // 0x1421044b2: imul rax, rsi
    rax = v6534;

    // 0x1421044c0: imul rdi, rdx
    rdi = t212;

    // 0x1421044c4: sub rdi, rax
    rdi = t213;

    // 0x1421044c7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5342;

    // 0x1421044cb: imul rdi, rbx
    rdi = t214;

    // 0x1421044cf: add rdi, rax
    rdi = t215;

    // 0x1421044d2: lea rax, [rdi + rdx]
    rax = t216;

    // 0x1421044d6: neg rdi
    rdi = t217;

    // 0x1421044d9: mov rcx, rdi
    rcx = v6578;

    // 0x1421044dc: sub rcx, rdx
    rcx = t218;

    // 0x1421044df: mov r12, qword ptr [rbp - 0x30]
    r12 = v5863;

    // 0x1421044e3: mov r8, r12
    r8 = v6596;

    // 0x1421044e6: mov r10, qword ptr [rbp - 0x80]
    r10 = v5694;

    // 0x1421044ea: or r8, r10
    r8 = t219;

    // 0x1421044ed: mov rdx, rdi
    rdx = v6578;

    // 0x1421044f0: imul rdx, r8
    rdx = t220;

    // 0x1421044f4: mov r11, r8
    r11 = v6602;

    // 0x1421044fb: add rax, rdx
    rax = t221;

    // 0x1421044fe: add rcx, qword ptr [rbp - 0x88]
    rcx = t222;

    // 0x142104505: sub rcx, rdx
    rcx = t223;

    // 0x142104508: sub rdi, rdx
    rdi = t224;

    // 0x14210450b: mov r14, r13
    r14 = v6221;

    // 0x14210450e: imul rcx, r13
    rcx = v6644;

    // 0x142104512: add rax, rcx
    rax = t225;

    // 0x142104515: sub rdi, rcx
    rdi = t226;

    // 0x142104518: imul rdi, r15
    rdi = t227;

    // 0x14210451c: add rdi, rax
    rdi = t228;

    // 0x14210451f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3757;

    // 0x142104526: mov rax, qword ptr [rbp - 0x108]
    rax = v3726;

    // 0x14210452d: sub rax, rdx
    rax = t229;

    // 0x142104530: imul rax, rsi
    rax = v6698;

    // 0x14210453e: imul r13, rdx
    r13 = t230;

    // 0x142104542: sub r13, rax
    r13 = t231;

    // 0x142104545: imul r13, rbx
    r13 = t232;

    // 0x142104549: add r13, rax
    r13 = t233;

    // 0x14210454c: lea rax, [rdx + r13]
    rax = t234;

    // 0x142104550: neg r13
    r13 = t235;

    // 0x142104553: mov rcx, r13
    rcx = v6738;

    // 0x142104556: sub rcx, rdx
    rcx = t236;

    // 0x142104559: add rcx, qword ptr [rbp - 0x38]
    rcx = t237;

    // 0x14210455d: mov rdx, r13
    rdx = v6738;

    // 0x142104560: imul rdx, r11
    rdx = t238;

    // 0x142104564: add rax, rdx
    rax = t239;

    // 0x142104567: sub rcx, rdx
    rcx = t240;

    // 0x14210456a: sub r13, rdx
    r13 = t241;

    // 0x14210456d: imul rcx, r14
    rcx = v6778;

    // 0x142104571: add rax, rcx
    rax = t242;

    // 0x142104574: sub r13, rcx
    r13 = t243;

    // 0x142104577: imul r13, r15
    r13 = t244;

    // 0x14210457b: add r13, rax
    r13 = t245;

    // 0x14210457e: mov rcx, rbx
    rcx = v6562;

    // 0x142104581: or rcx, rsi
    rcx = t246;

    // 0x142104588: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3393;

    // 0x14210458f: imul rcx, rsi
    rcx = t247;

    // 0x14210459d: imul rax, rcx
    rax = t248;

    // 0x1421045ab: imul r9, rcx
    r9 = t249;

    // 0x1421045af: add rax, rsi
    rax = t250;

    // 0x1421045ce: add rcx, r9
    rcx = t251;

    // 0x1421045d1: imul rcx, r10
    rcx = v6884;

    // 0x1421045d5: mov r11, r10
    r11 = v6600;

    // 0x1421045d8: add rax, rcx
    rax = t252;

    // 0x1421045db: sub r9, rcx
    r9 = t253;

    // 0x1421045de: add rdx, r9
    rdx = t254;

    // 0x1421045e1: mov r10, r12
    r10 = v6596;

    // 0x1421045e4: imul rdx, r12
    rdx = t255;

    // 0x1421045e8: add rax, rdx
    rax = t256;

    // 0x1421045eb: sub r9, rdx
    r9 = t257;

    // 0x1421045ee: mov rcx, r15
    rcx = v6345;

    // 0x1421045f1: or rcx, r14
    rcx = t258;

    // 0x1421045fb: imul r9, rcx
    r9 = t259;

    // 0x1421045ff: mov r12, rcx
    r12 = v6946;

    // 0x142104602: add r9, rax
    r9 = t260;

    // 0x142104605: mov r8, qword ptr [rbp - 0x70]
    r8 = v4530;

    // 0x14210460e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3783;

    // 0x142104612: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6316;

    // 0x142104619: sub rdx, rsi
    rdx = v6984;

    // 0x142104622: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4485;

    // 0x142104626: or rcx, rax
    rcx = v6998;

    // 0x142104629: or rcx, r10
    rcx = v6922;

    // 0x14210462c: mov rbx, r10
    rbx = v6922;

    // 0x14210462f: or rcx, r12
    rcx = t261;

    // 0x142104636: imul rcx, rdx
    rcx = t262;

    // 0x14210463a: add rcx, rsi
    rcx = v7041;

    // 0x142104641: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5161;

    // 0x142104648: or rcx, qword ptr [rbp - 0x68]
    rcx = v7064;

    // 0x14210464c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5277;

    // 0x142104653: or r10, rcx
    r10 = t263;

    // 0x142104656: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5069;

    // 0x14210465d: or rdx, r10
    rdx = t264;

    // 0x142104660: mov rcx, r12
    rcx = v6968;

    // 0x142104663: or rcx, r11
    rcx = t265;

    // 0x142104666: or rdx, rbx
    rdx = t266;

    // 0x142104669: mov r11, rbx
    r11 = v7021;

    // 0x14210466c: or rdx, rcx
    rdx = t267;

    // 0x14210466f: mov r10, rdx
    r10 = v7109;

    // 0x14210467c: imul rdx, r10
    rdx = t268;

    // 0x14210468a: add rsi, rdx
    rsi = t269;

    // 0x14210469e: mov r10, qword ptr [rbp - 0x138]
    r10 = v3798;

    // 0x1421046a5: sub r10, rdx
    r10 = t270;

    // 0x1421046b2: add rsi, r10
    rsi = t271;

    // 0x1421046b5: mov r10, qword ptr [rbp - 0x128]
    r10 = v4048;

    // 0x1421046bc: or r10, rax
    r10 = v6998;

    // 0x1421046c3: or r10, r15
    r10 = v6345;

    // 0x1421046c6: imul r10, rsi
    r10 = t272;

    // 0x1421046d7: add rax, r10
    rax = v7201;

    // 0x1421046de: mov rax, qword ptr [rbp - 0x10]
    rax = v6602;

    // 0x1421046e2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2805;

    // 0x1421046f8: add rsi, rdx
    rsi = v7236;

    // 0x1421046fb: mov r10, rsi
    r10 = v7248;

    // 0x1421046fe: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4335;

    // 0x142104705: sub rsi, rdx
    rsi = v7258;

    // 0x142104716: add rsi, rbx
    rsi = v7260;

    // 0x142104719: imul rsi, r14
    rsi = v7274;

    // 0x14210471d: add r10, rsi
    r10 = v7282;

    // 0x142104720: sub rbx, rsi
    rbx = t273;

    // 0x142104723: imul rbx, r15
    rbx = t274;

    // 0x142104727: add rbx, r10
    rbx = t275;

    // 0x142104748: mov rax, rdx
    rax = v7325;

    // 0x14210474b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3837;

    // 0x142104752: sub rax, rdx
    rax = t276;

    // 0x142104755: imul rax, qword ptr [rbp - 0x28]
    rax = v7348;

    // 0x142104764: imul r14, rdx
    r14 = t277;

    // 0x142104768: sub r14, rax
    r14 = t278;

    // 0x14210476b: imul r14, qword ptr [rbp - 0x18]
    r14 = t279;

    // 0x142104770: add r14, rax
    r14 = t280;

    // 0x142104773: add rdx, r14
    rdx = t281;

    // 0x142104776: mov r10, rdx
    r10 = v7386;

    // 0x142104779: or rcx, r11
    rcx = t282;

    // 0x14210477c: neg r14
    r14 = t283;

    // 0x14210477f: imul r14, rcx
    r14 = t284;

    // 0x14210478d: mov r8, qword ptr [rbp - 0x130]
    r8 = v4205;

    // 0x142104794: mov rax, r8
    rax = v7417;

    // 0x142104797: xor rax, rcx
    rax = v7415;

    // 0x14210479e: mov rsi, rax
    rsi = v7428;

    // 0x1421047a5: mov rdx, rax
    rdx = v7428;

    // 0x1421047a8: mov r12b, byte ptr [rbp - 1]
    r12 = t285;

    // 0x1421047ac: mov ecx, r12d
    rcx = t286;

    // 0x1421047b7: add r14, r10
    r14 = t287;

    // 0x1421047c4: mov r10, r8
    r10 = v7417;

    // 0x1421047c7: xor r10, r11
    r10 = v7472;

    // 0x1421047ce: mov r15, r10
    r15 = v7483;

    // 0x1421047d5: mov rsi, r10
    rsi = v7483;

    // 0x1421047d8: mov ecx, r12d
    rcx = t288;

    // 0x142104809: mov r15, r8
    r15 = v7417;

    // 0x14210480c: xor r15, r11
    r15 = v7548;

    // 0x142104813: mov rax, r15
    rax = v7559;

    // 0x14210481a: mov r10, r15
    r10 = v7559;

    // 0x14210481d: mov ecx, r12d
    rcx = t289;

    // 0x142104849: xor r8, r11
    r8 = v7620;

    // 0x142104850: mov rdx, r8
    rdx = v7629;

    // 0x142104857: mov r15, r8
    r15 = v7629;

    // 0x14210485a: mov ecx, r12d
    rcx = t290;

    // 0x14210488c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2803;

    // 0x142104893: mov r8, qword ptr [rbp - 0x40]
    r8 = v7126;

    // 0x142104897: imul r8, rsi
    r8 = t291;

    // 0x1421048a0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1421048a7: mov r11, qword ptr [rbp - 0x20]
    r11 = v6511;

    // 0x1421048be: mov rax, qword ptr [rbp - 0x78]
    rax = v7045;

    // 0x1421048d2: mov rax, qword ptr [rbp - 0x68]
    rax = v7215;

    // 0x1421048f1: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3850;

    // 0x1421048f8: mov rax, rdi
    rax = v7837;

    // 0x1421048fb: and rax, 0xffffffffffffff00
    rax = t292;

    // 0x142104901: or rdx, rax
    rdx = t293;

    // 0x14210490e: imul rcx, rdx
    rcx = t294;

    // 0x142104912: mov rax, rdx
    rax = v7848;

    // 0x14210491f: imul rax, rdx
    rax = t295;

    // 0x142104923: imul rdx, rdi
    rdx = t296;

    // 0x142104927: add rdx, rcx
    rdx = t297;

    // 0x142104932: add rax, rdx
    rax = v7865;

    // 0x142104935: sub rcx, rdx
    rcx = v7857;

    // 0x142104938: mov rdx, rdi
    rdx = v7837;

    // 0x14210493b: add rdx, rcx
    rdx = t298;

    // 0x14210493e: add rcx, qword ptr [rbp - 0x140]
    rcx = t299;

    // 0x142104945: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6828;

    // 0x142104949: imul rdi, rdx
    rdi = t300;

    // 0x14210494d: add rax, rdi
    rax = t301;

    // 0x142104950: sub rcx, rdi
    rcx = t302;

    // 0x142104953: sub rdx, rdi
    rdx = t303;

    // 0x142104956: mov r9, qword ptr [rbp - 0x10]
    r9 = v6602;

    // 0x14210495a: imul rcx, r9
    rcx = t304;

    // 0x14210495e: add rax, rcx
    rax = t305;

    // 0x142104961: sub rdx, rcx
    rdx = t306;

    // 0x142104964: imul rdx, qword ptr [rbp - 0x38]
    rdx = t307;

    // 0x142104969: add rdx, rax
    rdx = t308;

    // 0x142104974: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3863;

    // 0x14210497b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7325;

    // 0x14210497f: sub rdx, rdi
    rdx = t309;

    // 0x142104982: mov r14, qword ptr [rbp - 0x28]
    r14 = v5029;

    // 0x142104986: imul rdx, r14
    rdx = v7998;

    // 0x142104994: imul rax, rdi
    rax = t310;

    // 0x142104998: sub rax, rdx
    rax = t311;

    // 0x14210499b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5342;

    // 0x14210499f: imul rax, rbx
    rax = t312;

    // 0x1421049a3: add rax, rdx
    rax = t313;

    // 0x1421049b4: mov rdx, rsi
    rdx = v7706;

    // 0x1421049b7: sub rdx, rax
    rdx = t314;

    // 0x1421049ba: sub rdx, rdi
    rdx = t315;

    // 0x1421049bd: add rdx, rcx
    rdx = t316;

    // 0x1421049c0: lea rcx, [rax + rdi]
    rcx = t317;

    // 0x1421049c4: neg rax
    rax = t318;

    // 0x1421049c7: mov rdi, r9
    rdi = v7949;

    // 0x1421049ca: imul rdi, rax
    rdi = t319;

    // 0x1421049ce: sub rdx, rdi
    rdx = t320;

    // 0x1421049d1: mov rsi, rdx
    rsi = v8091;

    // 0x1421049de: add rdx, rsi
    rdx = t321;

    // 0x1421049e1: add rcx, rdi
    rcx = t322;

    // 0x1421049e4: sub rax, rdi
    rax = t323;

    // 0x1421049e7: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6660;

    // 0x1421049ee: imul rdx, r15
    rdx = v8103;

    // 0x1421049f2: add rcx, rdx
    rcx = t324;

    // 0x1421049f5: sub rax, rdx
    rax = t325;

    // 0x1421049f8: mov r10, qword ptr [rbp - 0x58]
    r10 = v6345;

    // 0x1421049fc: imul rax, r10
    rax = t326;

    // 0x142104a00: add rax, rcx
    rax = t327;

    // 0x142104a15: add rcx, qword ptr [rbp - 0x110]
    rcx = t328;

    // 0x142104a1c: imul rcx, rbx
    rcx = t329;

    // 0x142104a20: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5000;

    // 0x142104a27: sub rdx, rcx
    rdx = t330;

    // 0x142104a34: add rax, rdx
    rax = t331;

    // 0x142104a37: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5694;

    // 0x142104a3b: imul rax, rsi
    rax = v8200;

    // 0x142104a3f: add rax, rcx
    rax = t332;

    // 0x142104a42: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5899;

    // 0x142104a49: sub rdx, rax
    rdx = t333;

    // 0x142104a56: add rcx, rdx
    rcx = t334;

    // 0x142104a59: mov r8, qword ptr [rbp - 0x30]
    r8 = v5863;

    // 0x142104a5d: imul rcx, r8
    rcx = t335;

    // 0x142104a61: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6408;

    // 0x142104a65: sub rdx, rax
    rdx = t336;

    // 0x142104a68: sub rdx, rcx
    rdx = t337;

    // 0x142104a6b: mov r9, rdx
    r9 = v8258;

    // 0x142104a78: add rdx, r9
    rdx = t338;

    // 0x142104a7b: add rax, qword ptr [rbp - 0xb8]
    rax = t339;

    // 0x142104a82: add rax, rcx
    rax = t340;

    // 0x142104a8f: add rcx, rax
    rcx = t341;

    // 0x142104a92: imul rdx, r10
    rdx = t342;

    // 0x142104a96: add rcx, rdx
    rcx = t343;

    // 0x142104aab: imul rax, r14
    rax = v8327;

    // 0x142104ac0: imul rdi, r14
    rdi = v8335;

    // 0x142104ad1: imul rcx, rbx
    rcx = t344;

    // 0x142104ad5: sub rdi, rcx
    rdi = t345;

    // 0x142104ae2: add rdx, rdi
    rdx = t346;

    // 0x142104ae5: add rdx, 0x2e344
    rdx = t347;

    // 0x142104aec: imul rdx, rsi
    rdx = v8379;

    // 0x142104af0: sub rdi, rdx
    rdi = t348;

    // 0x142104af3: imul r8, rdi
    r8 = t349;

    // 0x142104af7: sub rdi, r8
    rdi = t350;

    // 0x142104afa: mov r9, r8
    r9 = v8399;

    // 0x142104b07: add rsi, rdi
    rsi = t351;

    // 0x142104b0a: imul rsi, r15
    rsi = v8415;

    // 0x142104b0e: sub rdi, rsi
    rdi = t352;

    // 0x142104b11: mov r8, rdi
    r8 = v8427;

    // 0x142104b1e: add rdi, r8
    rdi = t353;

    // 0x142104b21: imul rdi, r10
    rdi = t354;

    // 0x142104b2c: add rax, rcx
    rax = t355;

    // 0x142104b2f: add rax, rdx
    rax = t356;

    // 0x142104b32: add rax, r9
    rax = t357;

    // 0x142104b35: add rax, rsi
    rax = t358;

    // 0x142104b38: add rax, rdi
    rax = t359;

    // 0x142104b45: add rcx, rax
    rcx = t360;

    // 0x142104b48: add rcx, r11
    rcx = t361;

    // 0x142104b52: pop rbp
    rbp = v2057;

    // 0x14049603b: mov rsp, r12
    rsp = v7728;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6686;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6818;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6970;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7776;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7800;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7306;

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
    rbx = v7464;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7975;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8155;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140233e83: mov rdi, r9
    rdi = v8573;

    // 0x140233e86: mov rsi, rdx
    rsi = v8599;

    // 0x140233e89: mov rax, rcx
    rax = v8543;

    // 0x140233e96: mov r9, rcx
    r9 = v8543;

    // 0x140233e99: imul r9, rdx
    r9 = t362;

    // 0x140233e9d: mov r14, r9
    r14 = v8687;

    // 0x140233ea0: shr r14, 0x20
    r14 = t363;

    // 0x140233ea4: mov rcx, r9
    rcx = v8687;

    // 0x140233ea7: shr rcx, 0x3c
    rcx = t364;

    // 0x140233eab: shr r14, cl
    r14 = t365;

    // 0x140233eae: mov rbx, qword ptr [rsp + 0x70]
    rbx = v4335;

    // 0x140233eb3: xor r14, r9
    r14 = t366;

    // 0x140233eb6: imul r14, rdx
    r14 = t367;

    // 0x140233eba: xor r14, rax
    r14 = t368;

    // 0x140233ebd: shl rbx, 0xc
    rbx = t369;

    // 0x140233ec1: or rbx, qword ptr [rsp + 0x78]
    rbx = t370;

    // 0x140233ed0: imul rdx, r14
    rdx = t371;

    // 0x140233ede: xor rcx, rax
    rcx = t372;

    // 0x140233ee1: xor rcx, rdx
    rcx = t373;

    // 0x140233eee: imul rax, r14
    rax = t374;

    // 0x140233ef9: sub r9, rax
    r9 = t375;

    // 0x140233efc: mov rdx, r8
    rdx = v8549;

    // 0x140233eff: mov r8, rbx
    r8 = v8743;

    // 0x140233f02: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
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
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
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

    // 0x1404131a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14229a7af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14229a7c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14210386e: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142103879: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142103890: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1421039cc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x964f68da8a2ba7ea;

    // 0x1421039e9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8a85316b10b59acf;

    // 0x1421039ef: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3194;

    // 0x1421039ff: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8a85316b10b59ad0;

    // 0x142103a05: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3224;

    // 0x142103a10: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2803;

    // 0x142103a1a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3250;

    // 0x142103aef: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3393;

    // 0x142103b0a: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x82;

    // 0x142103b82: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7caa9740cbdfd6b1;

    // 0x142103bad: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t460;
    *(uint8_t*)0x7fff001fed2e = t461;
    *(uint8_t*)0x7fff001fed2d = t462;
    *(uint8_t*)0x7fff001fed2c = t463;
    *(uint8_t*)0x7fff001fed2b = t464;
    *(uint8_t*)0x7fff001fed2a = t465;
    *(uint8_t*)0x7fff001fed29 = t466;
    *(uint64_t*)0x7fff001fed28 = v3726;

    // 0x142103bb8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t467;
    *(uint8_t*)0x7fff001fed3e = t468;
    *(uint8_t*)0x7fff001fed3d = t469;
    *(uint8_t*)0x7fff001fed3c = t470;
    *(uint8_t*)0x7fff001fed3b = t471;
    *(uint8_t*)0x7fff001fed3a = t472;
    *(uint8_t*)0x7fff001fed39 = t473;
    *(uint64_t*)0x7fff001fed38 = v3744;

    // 0x142103bc3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t474;
    *(uint8_t*)0x7fff001fed36 = t475;
    *(uint8_t*)0x7fff001fed35 = t476;
    *(uint8_t*)0x7fff001fed34 = t477;
    *(uint8_t*)0x7fff001fed33 = t478;
    *(uint8_t*)0x7fff001fed32 = t479;
    *(uint8_t*)0x7fff001fed31 = t480;
    *(uint64_t*)0x7fff001fed30 = v3757;

    // 0x142103bce: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t481;
    *(uint8_t*)0x7fff001fedfe = t482;
    *(uint8_t*)0x7fff001fedfd = t483;
    *(uint8_t*)0x7fff001fedfc = t484;
    *(uint8_t*)0x7fff001fedfb = t485;
    *(uint8_t*)0x7fff001fedfa = t486;
    *(uint8_t*)0x7fff001fedf9 = t487;
    *(uint64_t*)0x7fff001fedf8 = v3770;

    // 0x142103be0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3785;

    // 0x142103bee: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t488;
    *(uint8_t*)0x7fff001fecfe = t489;
    *(uint8_t*)0x7fff001fecfd = t490;
    *(uint8_t*)0x7fff001fecfc = t491;
    *(uint8_t*)0x7fff001fecfb = t492;
    *(uint8_t*)0x7fff001fecfa = t493;
    *(uint8_t*)0x7fff001fecf9 = t494;
    *(uint64_t*)0x7fff001fecf8 = v3798;

    // 0x142103bfc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v3811;

    // 0x142103c07: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t502;
    *(uint8_t*)0x7fff001fee16 = t503;
    *(uint8_t*)0x7fff001fee15 = t504;
    *(uint8_t*)0x7fff001fee14 = t505;
    *(uint8_t*)0x7fff001fee13 = t506;
    *(uint8_t*)0x7fff001fee12 = t507;
    *(uint8_t*)0x7fff001fee11 = t508;
    *(uint64_t*)0x7fff001fee10 = v3824;

    // 0x142103c12: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t509;
    *(uint8_t*)0x7fff001fedae = t510;
    *(uint8_t*)0x7fff001fedad = t511;
    *(uint8_t*)0x7fff001fedac = t512;
    *(uint8_t*)0x7fff001fedab = t513;
    *(uint8_t*)0x7fff001fedaa = t514;
    *(uint8_t*)0x7fff001feda9 = t515;
    *(uint64_t*)0x7fff001feda8 = v3837;

    // 0x142103c20: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t516;
    *(uint8_t*)0x7fff001fed96 = t517;
    *(uint8_t*)0x7fff001fed95 = t518;
    *(uint8_t*)0x7fff001fed94 = t519;
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint64_t*)0x7fff001fed90 = v3850;

    // 0x142103c2e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t523;
    *(uint8_t*)0x7fff001fece6 = t524;
    *(uint8_t*)0x7fff001fece5 = t525;
    *(uint8_t*)0x7fff001fece4 = t526;
    *(uint8_t*)0x7fff001fece3 = t527;
    *(uint8_t*)0x7fff001fece2 = t528;
    *(uint8_t*)0x7fff001fece1 = t529;
    *(uint64_t*)0x7fff001fece0 = v3863;

    // 0x142103c63: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3902;

    // 0x142103c6e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3920;

    // 0x142103c75: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x6;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0x3c;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0x17;
    *(uint8_t*)0x7fff001fed7a = 0x6;
    *(uint8_t*)0x7fff001fed79 = 0x17;
    *(uint64_t*)0x7fff001fed78 = v3935;

    // 0x142103c80: cmp rbx, rdi
    *(bytes<0>*)<sym> = v3895;

    // 0x142103cc0: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x902bfe17396b45;

    // 0x142103cc7: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4048;

    // 0x142103cdb: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x902bfe17396b46;

    // 0x142103cee: mov r14d, ebx
    *(bytes<0>*)<sym> = t530;

    // 0x142103cf1: and r14d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x142103cf4: lea edi, [r12 + 0x3d]
    *(bytes<0>*)<sym> = t532;

    // 0x142103cf9: and edi, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x142103cff: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t534;
    *(uint8_t*)0x7fff001fedf6 = t535;
    *(uint8_t*)0x7fff001fedf5 = t536;
    *(uint8_t*)0x7fff001fedf4 = t537;
    *(uint8_t*)0x7fff001fedf3 = t538;
    *(uint8_t*)0x7fff001fedf2 = t539;
    *(uint8_t*)0x7fff001fedf1 = t540;
    *(uint64_t*)0x7fff001fedf0 = v3783;

    // 0x142103d07: mov r12d, r15d
    *(bytes<0>*)<sym> = t541;

    // 0x142103d0a: and r12d, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x142103d0d: cmp edi, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x142103d10: adc r15d, 0
    *(bytes<0>*)<sym> = t544;

    // 0x142103d14: and r8d, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x142103d25: cmp r8d, r12d
    *(bytes<0>*)<sym> = t546;

    // 0x142103d34: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4205;

    // 0x142103d48: movzx edx, r14w
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x142103d5e: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint8_t*)0x40 = 0x0;
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint64_t*)0x3d = v4258;

    // 0x142103da5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t549;
    *(uint8_t*)0x7fff001fed1e = t550;
    *(uint8_t*)0x7fff001fed1d = t551;
    *(uint8_t*)0x7fff001fed1c = t552;
    *(uint8_t*)0x7fff001fed1b = t553;
    *(uint8_t*)0x7fff001fed1a = t554;
    *(uint8_t*)0x7fff001fed19 = t555;
    *(uint64_t*)0x7fff001fed18 = v4335;

    // 0x142103db0: mov qword ptr [rdi + r10], rax
    *(uint8_t*)0x7fff001ff027 = t549;
    *(uint8_t*)0x7fff001ff026 = t550;
    *(uint8_t*)0x7fff001ff025 = t551;
    *(uint8_t*)0x7fff001ff024 = t552;
    *(uint8_t*)0x7fff001ff023 = t553;
    *(uint8_t*)0x7fff001ff022 = t554;
    *(uint8_t*)0x7fff001ff021 = t555;
    *(uint64_t*)0x7fff001ff020 = v4335;

    // 0x142103de4: and ecx, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x142103de7: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0x7fff001ff02f = t557;
    *(uint8_t*)0x7fff001ff02e = t558;
    *(uint8_t*)0x7fff001ff02d = t559;
    *(uint8_t*)0x7fff001ff02c = t560;
    *(uint8_t*)0x7fff001ff02b = t561;
    *(uint8_t*)0x7fff001ff02a = t562;
    *(uint8_t*)0x7fff001ff029 = t563;
    *(uint64_t*)0x7fff001ff028 = v4417;

    // 0x142103e1b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7756089d01ab740d;

    // 0x142103e24: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4485;

    // 0x142103e34: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7756089d01ab740e;

    // 0x142103e62: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t564;
    *(uint8_t*)0x7fff001fecf6 = t565;
    *(uint8_t*)0x7fff001fecf5 = t566;
    *(uint8_t*)0x7fff001fecf4 = t567;
    *(uint8_t*)0x7fff001fecf3 = t568;
    *(uint8_t*)0x7fff001fecf2 = t569;
    *(uint8_t*)0x7fff001fecf1 = t570;
    *(uint64_t*)0x7fff001fecf0 = v4542;

    // 0x142103e7d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4519;

    // 0x142103f0f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4080;

    // 0x142103f13: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v4740;

    // 0x142103f48: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4824;

    // 0x142103f6e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xdd;
    *(uint8_t*)0x7fff001fedc6 = 0x91;
    *(uint8_t*)0x7fff001fedc5 = 0x99;
    *(uint8_t*)0x7fff001fedc4 = 0xc3;
    *(uint8_t*)0x7fff001fedc3 = 0xd5;
    *(uint8_t*)0x7fff001fedc2 = 0x74;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v4530;

    // 0x142103f80: mov ecx, esi
    *(bytes<0>*)<sym> = t571;

    // 0x142103faf: mov ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x142103fce: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5000;

    // 0x142103fe5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5029;

    // 0x142104002: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5069;

    // 0x14210402c: mov ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x14210404e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5161;

    // 0x142104082: mov ecx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x1421040a0: cmp r12, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x1421040a7: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5277;

    // 0x1421040d5: mov ecx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x1421040da: movzx ecx, r14b
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x1421040de: and ebx, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x1421040e0: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t580;
    *(uint8_t*)0x7fff001fee1e = t581;
    *(uint8_t*)0x7fff001fee1d = t582;
    *(uint8_t*)0x7fff001fee1c = t583;
    *(uint8_t*)0x7fff001fee1b = t584;
    *(uint8_t*)0x7fff001fee1a = t585;
    *(uint8_t*)0x7fff001fee19 = t586;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x1421040f1: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t587;
    *(uint8_t*)0x7fff001fed26 = t588;
    *(uint8_t*)0x7fff001fed25 = t589;
    *(uint8_t*)0x7fff001fed24 = t590;
    *(uint8_t*)0x7fff001fed23 = t591;
    *(uint8_t*)0x7fff001fed22 = t592;
    *(uint8_t*)0x7fff001fed21 = t593;
    *(uint64_t*)0x7fff001fed20 = v5378;

    // 0x142104146: mov ecx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x142104171: mov ecx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x1421041aa: mov ecx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x1421041e7: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v5489;

    // 0x1421041fc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5694;

    // 0x142104231: mov ecx, esi
    *(bytes<0>*)<sym> = t604;

    // 0x14210424f: cmp r12, rcx
    *(bytes<0>*)<sym> = t605;

    // 0x14210427c: mov ecx, esi
    *(bytes<0>*)<sym> = t606;

    // 0x142104281: movzx ecx, r9b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x142104285: and r14d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x142104288: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t610;
    *(uint8_t*)0x7fff001fee06 = t611;
    *(uint8_t*)0x7fff001fee05 = t612;
    *(uint8_t*)0x7fff001fee04 = t613;
    *(uint8_t*)0x7fff001fee03 = t614;
    *(uint8_t*)0x7fff001fee02 = t615;
    *(uint8_t*)0x7fff001fee01 = t616;
    *(uint64_t*)0x7fff001fee00 = v5863;

    // 0x14210429a: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t617;
    *(uint8_t*)0x7fff001fed46 = t618;
    *(uint8_t*)0x7fff001fed45 = t619;
    *(uint8_t*)0x7fff001fed44 = t620;
    *(uint8_t*)0x7fff001fed43 = t621;
    *(uint8_t*)0x7fff001fed42 = t622;
    *(uint8_t*)0x7fff001fed41 = t623;
    *(uint64_t*)0x7fff001fed40 = v5899;

    // 0x1421042bf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t624;
    *(uint8_t*)0x7fff001fed76 = t625;
    *(uint8_t*)0x7fff001fed75 = t626;
    *(uint8_t*)0x7fff001fed74 = t627;
    *(uint8_t*)0x7fff001fed73 = t628;
    *(uint8_t*)0x7fff001fed72 = t629;
    *(uint8_t*)0x7fff001fed71 = t630;
    *(uint64_t*)0x7fff001fed70 = v5950;

    // 0x1421042ff: mov ecx, esi
    *(bytes<0>*)<sym> = t631;

    // 0x142104334: mov ecx, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x14210436e: mov ecx, esi
    *(bytes<0>*)<sym> = t633;

    // 0x1421043d6: mov ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x1421043f2: cmp r12, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x142104407: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6316;

    // 0x142104417: movzx ecx, r11b
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x14210441b: and esi, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x142104440: mov ecx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x142104453: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t640;
    *(uint8_t*)0x7fff001fedd6 = t641;
    *(uint8_t*)0x7fff001fedd5 = t642;
    *(uint8_t*)0x7fff001fedd4 = t643;
    *(uint8_t*)0x7fff001fedd3 = t644;
    *(uint8_t*)0x7fff001fedd2 = t645;
    *(uint8_t*)0x7fff001fedd1 = t646;
    *(uint64_t*)0x7fff001fedd0 = v6408;

    // 0x14210449c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t647;
    *(uint8_t*)0x7fff001fee16 = t648;
    *(uint8_t*)0x7fff001fee15 = t649;
    *(uint8_t*)0x7fff001fee14 = t650;
    *(uint8_t*)0x7fff001fee13 = t651;
    *(uint8_t*)0x7fff001fee12 = t652;
    *(uint8_t*)0x7fff001fee11 = t653;
    *(uint64_t*)0x7fff001fee10 = v6511;

    // 0x1421044f7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t654;
    *(uint8_t*)0x7fff001fee26 = t655;
    *(uint8_t*)0x7fff001fee25 = t656;
    *(uint8_t*)0x7fff001fee24 = t657;
    *(uint8_t*)0x7fff001fee23 = t658;
    *(uint8_t*)0x7fff001fee22 = t659;
    *(uint8_t*)0x7fff001fee21 = t660;
    *(uint64_t*)0x7fff001fee20 = v6602;

    // 0x142104584: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t661;
    *(uint8_t*)0x7fff001fedee = t662;
    *(uint8_t*)0x7fff001feded = t663;
    *(uint8_t*)0x7fff001fedec = t664;
    *(uint8_t*)0x7fff001fedeb = t665;
    *(uint8_t*)0x7fff001fedea = t666;
    *(uint8_t*)0x7fff001fede9 = t667;
    *(uint64_t*)0x7fff001fede8 = v6828;

    // 0x1421045f4: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6660;

    // 0x142104632: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t668;
    *(uint8_t*)0x7fff001fedfe = t669;
    *(uint8_t*)0x7fff001fedfd = t670;
    *(uint8_t*)0x7fff001fedfc = t671;
    *(uint8_t*)0x7fff001fedfb = t672;
    *(uint8_t*)0x7fff001fedfa = t673;
    *(uint8_t*)0x7fff001fedf9 = t674;
    *(uint64_t*)0x7fff001fedf8 = v6968;

    // 0x14210463d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t675;
    *(uint8_t*)0x7fff001fedbe = t676;
    *(uint8_t*)0x7fff001fedbd = t677;
    *(uint8_t*)0x7fff001fedbc = t678;
    *(uint8_t*)0x7fff001fedbb = t679;
    *(uint8_t*)0x7fff001fedba = t680;
    *(uint8_t*)0x7fff001fedb9 = t681;
    *(uint64_t*)0x7fff001fedb8 = v7045;

    // 0x14210468d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t682;
    *(uint8_t*)0x7fff001fedf6 = t683;
    *(uint8_t*)0x7fff001fedf5 = t684;
    *(uint8_t*)0x7fff001fedf4 = t685;
    *(uint8_t*)0x7fff001fedf3 = t686;
    *(uint8_t*)0x7fff001fedf2 = t687;
    *(uint8_t*)0x7fff001fedf1 = t688;
    *(uint64_t*)0x7fff001fedf0 = v7126;

    // 0x1421046bf: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t689;
    *(uint8_t*)0x7fff001fedde = t690;
    *(uint8_t*)0x7fff001feddd = t691;
    *(uint8_t*)0x7fff001feddc = t692;
    *(uint8_t*)0x7fff001feddb = t693;
    *(uint8_t*)0x7fff001fedda = t694;
    *(uint8_t*)0x7fff001fedd9 = t695;
    *(uint64_t*)0x7fff001fedd8 = v6345;

    // 0x1421046da: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t696;
    *(uint8_t*)0x7fff001fedce = t697;
    *(uint8_t*)0x7fff001fedcd = t698;
    *(uint8_t*)0x7fff001fedcc = t699;
    *(uint8_t*)0x7fff001fedcb = t700;
    *(uint8_t*)0x7fff001fedca = t701;
    *(uint8_t*)0x7fff001fedc9 = t702;
    *(uint64_t*)0x7fff001fedc8 = v7215;

    // 0x142104744: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xb7;
    *(uint8_t*)0x7fff001fede6 = 0x41;
    *(uint8_t*)0x7fff001fede5 = 0xf7;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0xef;
    *(uint8_t*)0x7fff001fede2 = 0xb4;
    *(uint8_t*)0x7fff001fede1 = 0x8;
    *(uint64_t*)0x7fff001fede0 = v7325;

    // 0x1421047ac: mov ecx, r12d
    *(bytes<0>*)<sym> = t703;

    // 0x1421047d8: mov ecx, r12d
    *(bytes<0>*)<sym> = t703;

    // 0x14210481d: mov ecx, r12d
    *(bytes<0>*)<sym> = t703;

    // 0x14210485a: mov ecx, r12d
    *(bytes<0>*)<sym> = t703;

    // 0x1421048ab: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v7730;

    // 0x1421048af: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v6686;

    // 0x1421048b4: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t718;
    *(uint8_t*)0x7fff001fee76 = t719;
    *(uint8_t*)0x7fff001fee75 = t720;
    *(uint8_t*)0x7fff001fee74 = t721;
    *(uint8_t*)0x7fff001fee73 = t722;
    *(uint8_t*)0x7fff001fee72 = t723;
    *(uint8_t*)0x7fff001fee71 = t724;
    *(uint64_t*)0x7fff001fee70 = v6818;

    // 0x1421048b9: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t725;
    *(uint8_t*)0x7fff001fee8e = t726;
    *(uint8_t*)0x7fff001fee8d = t727;
    *(uint8_t*)0x7fff001fee8c = t728;
    *(uint8_t*)0x7fff001fee8b = t729;
    *(uint8_t*)0x7fff001fee8a = t730;
    *(uint8_t*)0x7fff001fee89 = t731;
    *(uint64_t*)0x7fff001fee88 = v6970;

    // 0x1421048c2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t732;
    *(uint8_t*)0x7fff001feece = t733;
    *(uint8_t*)0x7fff001feecd = t734;
    *(uint8_t*)0x7fff001feecc = t735;
    *(uint8_t*)0x7fff001feecb = t736;
    *(uint8_t*)0x7fff001feeca = t737;
    *(uint8_t*)0x7fff001feec9 = t738;
    *(uint64_t*)0x7fff001feec8 = v7776;

    // 0x1421048ca: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t739;
    *(uint8_t*)0x7fff001feeee = t740;
    *(uint8_t*)0x7fff001feeed = t741;
    *(uint8_t*)0x7fff001feeec = t742;
    *(uint8_t*)0x7fff001feeeb = t743;
    *(uint8_t*)0x7fff001feeea = t744;
    *(uint8_t*)0x7fff001feee9 = t745;
    *(uint64_t*)0x7fff001feee8 = v7710;

    // 0x1421048d6: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t746;
    *(uint8_t*)0x7fff001fef2e = t747;
    *(uint8_t*)0x7fff001fef2d = t748;
    *(uint8_t*)0x7fff001fef2c = t749;
    *(uint8_t*)0x7fff001fef2b = t750;
    *(uint8_t*)0x7fff001fef2a = t751;
    *(uint8_t*)0x7fff001fef29 = t752;
    *(uint64_t*)0x7fff001fef28 = v7800;

    // 0x1421048de: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t753;
    *(uint8_t*)0x7fff001fef36 = t754;
    *(uint8_t*)0x7fff001fef35 = t755;
    *(uint8_t*)0x7fff001fef34 = t756;
    *(uint8_t*)0x7fff001fef33 = t757;
    *(uint8_t*)0x7fff001fef32 = t758;
    *(uint8_t*)0x7fff001fef31 = t759;
    *(uint64_t*)0x7fff001fef30 = v7306;

    // 0x1421048e6: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t760;
    *(uint8_t*)0x7fff001fef96 = t761;
    *(uint8_t*)0x7fff001fef95 = t762;
    *(uint8_t*)0x7fff001fef94 = t763;
    *(uint8_t*)0x7fff001fef93 = t764;
    *(uint8_t*)0x7fff001fef92 = t765;
    *(uint8_t*)0x7fff001fef91 = t766;
    *(uint64_t*)0x7fff001fef90 = v7464;

    // 0x14210496c: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t767;
    *(uint8_t*)0x7fff001fef9e = t768;
    *(uint8_t*)0x7fff001fef9d = t769;
    *(uint8_t*)0x7fff001fef9c = t770;
    *(uint8_t*)0x7fff001fef9b = t771;
    *(uint8_t*)0x7fff001fef9a = t772;
    *(uint8_t*)0x7fff001fef99 = t773;
    *(uint64_t*)0x7fff001fef98 = v7975;

    // 0x142104a03: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t774;
    *(uint8_t*)0x7fff001fefb6 = t775;
    *(uint8_t*)0x7fff001fefb5 = t776;
    *(uint8_t*)0x7fff001fefb4 = t777;
    *(uint8_t*)0x7fff001fefb3 = t778;
    *(uint8_t*)0x7fff001fefb2 = t779;
    *(uint8_t*)0x7fff001fefb1 = t780;
    *(uint64_t*)0x7fff001fefb0 = v8155;

    // 0x142104a99: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t781;
    *(uint8_t*)0x7fff001fefde = t782;
    *(uint8_t*)0x7fff001fefdd = t783;
    *(uint8_t*)0x7fff001fefdc = t784;
    *(uint8_t*)0x7fff001fefdb = t785;
    *(uint8_t*)0x7fff001fefda = t786;
    *(uint8_t*)0x7fff001fefd9 = t787;
    *(uint64_t*)0x7fff001fefd8 = v8308;

    // 0x14049603e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x140496043;

    // 0x14049604b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x14049604f;

    // 0x140233e7a: push r14
    *(uint8_t*)0x7fff001feff7 = t788;
    *(uint8_t*)0x7fff001feff6 = t789;
    *(uint8_t*)0x7fff001feff5 = t790;
    *(uint8_t*)0x7fff001feff4 = t791;
    *(uint8_t*)0x7fff001feff3 = t792;
    *(uint8_t*)0x7fff001feff2 = t793;
    *(uint8_t*)0x7fff001feff1 = t794;
    *(uint64_t*)0x7fff001feff0 = v8555;

    // 0x140233e7c: push rsi
    *(uint8_t*)0x7fff001fefef = t795;
    *(uint8_t*)0x7fff001fefee = t796;
    *(uint8_t*)0x7fff001fefed = t797;
    *(uint8_t*)0x7fff001fefec = t798;
    *(uint8_t*)0x7fff001fefeb = t799;
    *(uint8_t*)0x7fff001fefea = t800;
    *(uint8_t*)0x7fff001fefe9 = t801;
    *(uint64_t*)0x7fff001fefe8 = v8563;

    // 0x140233e7d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t802;
    *(uint8_t*)0x7fff001fefe6 = t803;
    *(uint8_t*)0x7fff001fefe5 = t804;
    *(uint8_t*)0x7fff001fefe4 = t805;
    *(uint8_t*)0x7fff001fefe3 = t806;
    *(uint8_t*)0x7fff001fefe2 = t807;
    *(uint8_t*)0x7fff001fefe1 = t808;
    *(uint64_t*)0x7fff001fefe0 = v8595;

    // 0x140233e7e: push rbx
    *(uint8_t*)0x7fff001fefdf = t809;
    *(uint8_t*)0x7fff001fefde = t810;
    *(uint8_t*)0x7fff001fefdd = t811;
    *(uint8_t*)0x7fff001fefdc = t812;
    *(uint8_t*)0x7fff001fefdb = t813;
    *(uint8_t*)0x7fff001fefda = t814;
    *(uint8_t*)0x7fff001fefd9 = t815;
    *(uint64_t*)0x7fff001fefd8 = v8593;

    // 0x140233f02: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x23;
    *(uint8_t*)0x7fff001fefa9 = 0x3f;
    *(uint64_t*)0x7fff001fefa8 = 0x140233f05;

    // 0x3491a2d40f4929f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x3491a2d40f4929f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x3491a2d40f4929f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x3491a2d40f4929f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x3491a2d40f4929fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x3491a2d40f4929fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x3491a2d40f4929fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x3491a2d40f492a00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x3491a2d40f492a02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x3491a2d40f492a04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x3491a2d40f492a06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x3491a2d40f492a08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x3491a2d40f492a0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x3491a2d40f492a0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x3491a2d40f492a0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x3491a2d40f492a10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x3491a2d40f492a12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x3491a2d40f492a14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x3491a2d40f492a16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x3491a2d40f492a18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x3491a2d40f492a1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x3491a2d40f492a1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x3491a2d40f492a1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x3491a2d40f492a20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x3491a2d40f492a22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x3491a2d40f492a24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x3491a2d40f492a26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x3491a2d40f492a28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x3491a2d40f492a2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x3491a2d40f492a2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x3491a2d40f492a2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x3491a2d40f492a30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x3491a2d40f492a32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x3491a2d40f492a34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x3491a2d40f492a36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x3491a2d40f492a38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x3491a2d40f492a3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x3491a2d40f492a3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x3491a2d40f492a3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x3491a2d40f492a40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x3491a2d40f492a42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x3491a2d40f492a44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x3491a2d40f492a46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;
```

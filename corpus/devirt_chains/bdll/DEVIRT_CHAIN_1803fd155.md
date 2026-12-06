# Devirtualized pseudocode — chain bdll_1803fd155

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd155` |
| seed | `0xb79d111387d997dd` |
| insns_emulated | `3697` |
| expected_insns | `971` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b1c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 970 |
| raw mem_writes | 6528 |
| stmts after lifting | 2376 |
| constant-only writes before fold | 1047 |
| constant-only writes after fold  | 1047 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b1e
```

## CSE common sub-expressions

```
    t1 = (v3317 + v3298)
    t2 = zext<?>(v3614)
    t3 = zext<?>(v3617)
    t4 = zext<?>(v3625)
    t5 = zext<?>(v3628)
    t6 = (v3636 >> 0x15)
    t7 = zext<?>(v3658)
    t8 = zext<?>(v3661)
    t9 = zext<?>(v3677)
   t10 = zext<?>(v3680)
   t11 = (v3681 << 0x15)
   t12 = (v3629 | v3691)
   t13 = zext<?>(v3705)
   t14 = (v3715 >> 0x2a)
   t15 = zext<?>(v3746)
   t16 = zext<?>(v3749)
   t17 = zext<?>(v3765)
   t18 = zext<?>(v3768)
   t19 = (v3769 << 0x2a)
   t20 = (v3698 & v3786)
   t21 = (v3788 | v3779)
   t22 = zext<?>(v3802)
   t23 = (v3810 >> 0x3f)
   t24 = concat(0xb584d5603facf8, (((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0))
   t25 = ((extract<0:0>((v3795 >> 0x3f)) == 0) ? v3795 : (v3795 & (v3795 - 0x8000000000000000)))
   t26 = (v3864 + v3862)
   t27 = concat(0xb584d5603facf8, ((((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3819)))
   t28 = zext<?>(v3888)
   t29 = (v3889 << 0x3f)
   t30 = (v3872 + v3891)
   t31 = (v3898 - v3340)
   t32 = (v3906 + v3914)
   t33 = -(v3926)
   t34 = (v3969 + v3926)
   t35 = (v3985 + v3993)
   t36 = (v4578 ^ v4574)
   t37 = (v4580 * v4574)
   t38 = (v4591 >> 0x3c)
   t39 = (v4600 >> 0x20)
   t40 = (v4602 >> (zext<64>(extract<7:0>(v4593)) & 0x3f))
   t41 = (v4609 ^ v4587)
   t42 = (v4627 * v4574)
   t43 = (v4640 ^ v4638)
   t44 = (v4642 * v4638)
   t45 = (v4653 >> 0x3c)
   t46 = (v4662 >> 0x20)
   t47 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t48 = (v4671 ^ v4649)
   t49 = (v4678 * v4638)
   t50 = (v4634 ^ v4685)
   t51 = (v4698 ^ v4696)
   t52 = (v4700 * v4696)
   t53 = (v4711 >> 0x3c)
   t54 = (v4720 >> 0x20)
   t55 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t56 = (v4736 ^ v4689)
   t57 = (v4729 ^ v4707)
   t58 = (v4745 * v4696)
   t59 = (v4752 ^ v4685)
   t60 = (v4763 ^ v4756)
   t61 = (v4765 | v4738)
   t62 = (v4781 ^ v4779)
   t63 = (v4783 * v4779)
   t64 = (v4794 >> 0x3c)
   t65 = (v4803 >> 0x20)
   t66 = (v4805 >> (zext<64>(extract<7:0>(v4796)) & 0x3f))
   t67 = (v4812 ^ v4790)
   t68 = (v4819 * v4779)
   t69 = (v4826 ^ v4685)
   t70 = (v4837 ^ v4830)
   t71 = (v4839 | v4772)
   t72 = concat(0x0, ((v4905 == 1) ? 0x1 : 0x0))
   t73 = (v4998 ^ v4996)
   t74 = (v5000 * v4996)
   t75 = (v5011 >> 0x3c)
   t76 = (v5020 >> 0x20)
   t77 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t78 = zext<?>(v5049)
   t79 = (v5029 ^ v5007)
   t80 = (v5070 * v4996)
   t81 = (v5077 ^ v4685)
   t82 = (v5107 - v5099)
   t83 = (v5117 + v5109)
   t84 = (v5127 * v3586)
   t85 = (v5135 ^ v5133)
   t86 = (v5139 * v5133)
   t87 = (v5150 >> 0x3c)
   t88 = (v5159 >> 0x20)
   t89 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
   t90 = (v5119 * v5057)
   t91 = (v5175 + v5099)
   t92 = (v5168 ^ v5146)
   t93 = (v5187 * v5133)
   t94 = (v5137 ^ v5198)
   t95 = (v5202 * v5198)
   t96 = (v5213 >> 0x3c)
   t97 = (v5222 >> 0x20)
   t98 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t99 = (v5231 ^ v5209)
  t100 = (v5238 * v5198)
  t101 = (v5245 ^ v5194)
  t102 = (v5258 ^ v5256)
  t103 = (v5262 * v5256)
  t104 = (v5273 >> 0x3c)
  t105 = (v5282 >> 0x20)
  t106 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t107 = (v5298 ^ v5249)
  t108 = (v5291 ^ v5269)
  t109 = (v5307 * v5256)
  t110 = (v5314 ^ v5194)
  t111 = (v5325 ^ v5318)
  t112 = (v5345 - v5179)
  t113 = (v5327 | v5300)
  t114 = concat(extract<63:8>(v5372), ((v5377 == 1) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v5372), (((v5377 == 1) ? 0x1 : 0x0) & 0x1))
  t116 = (v5390 ^ v5388)
  t117 = (v5403 * v5388)
  t118 = (v5414 >> 0x3c)
  t119 = (v5423 >> 0x20)
  t120 = (v5425 >> (zext<64>(extract<7:0>(v5416)) & 0x3f))
  t121 = (v5432 ^ v5410)
  t122 = (v5439 * v5388)
  t123 = (v5446 ^ v5194)
  t124 = concat(0x0, ((v5465 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5472)
  t126 = zext<?>(v5475)
  t127 = (v5485 ^ v5483)
  t128 = (v5487 * v5483)
  t129 = (v5498 >> 0x3c)
  t130 = (v5507 >> 0x20)
  t131 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
  t132 = (v5516 ^ v5494)
  t133 = (v5523 * v5483)
  t134 = (v5530 ^ v5194)
  t135 = (v5534 - v5179)
  t136 = (v5541 - v5368)
  t137 = (v5557 + v5549)
  t138 = (v5571 ^ v5567)
  t139 = (v5573 * v5567)
  t140 = (v5584 >> 0x3c)
  t141 = (v5593 >> 0x20)
  t142 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
  t143 = (v5602 ^ v5580)
  t144 = (v5618 ^ v5616)
  t145 = (v5620 * v5616)
  t146 = (v5631 >> 0x3c)
  t147 = (v5640 >> 0x20)
  t148 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
  t149 = (v5609 * v5567)
  t150 = (v5649 ^ v5627)
  t151 = (v5660 * v5616)
  t152 = (v5667 ^ v5656)
  t153 = (v5680 ^ v5678)
  t154 = (v5682 * v5678)
  t155 = (v5693 >> 0x3c)
  t156 = (v5702 >> 0x20)
  t157 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t158 = (v5718 ^ v5671)
  t159 = (v5711 ^ v5689)
  t160 = (v5727 * v5678)
  t161 = (v5734 ^ v5656)
  t162 = (v5745 ^ v5738)
  t163 = (v5747 | v5720)
  t164 = (v5763 ^ v5761)
  t165 = (v5765 * v5761)
  t166 = (v5776 >> 0x3c)
  t167 = (v5785 >> 0x20)
  t168 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
  t169 = (v5794 ^ v5772)
  t170 = (v5801 * v5761)
  t171 = (v5808 ^ v5656)
  t172 = (v5819 ^ v5812)
  t173 = (v5559 * v5476)
  t174 = (v5368 + v5828)
  t175 = (v5843 + v5179)
  t176 = (v5853 - v5845)
  t177 = (v5821 | v5754)
  t178 = concat(0x0, ((v5885 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5906)
  t180 = (v5569 ^ v5916)
  t181 = (v5918 * v5916)
  t182 = (v5929 >> 0x3c)
  t183 = (v5938 >> 0x20)
  t184 = (v5940 >> (zext<64>(extract<7:0>(v5931)) & 0x3f))
  t185 = (v5947 ^ v5925)
  t186 = (v5954 * v5916)
  t187 = (v5961 ^ v5656)
  t188 = (v5983 - v5179)
  t189 = (v5985 - v5368)
  t190 = (v5993 - v5828)
  t191 = (v6001 - v5876)
  t192 = (v6017 + v6009)
  t193 = (v5845 + v3428)
  t194 = (v6027 + v5876)
  t195 = (v6043 + v6035)
  t196 = (v6019 * v5914)
  t197 = (v6045 + v6066)
  t198 = (v6093 - v6095)
  t199 = (v6105 | v4850)
  t200 = (v6097 * v6107)
  t201 = (v6125 + v6095)
  t202 = (v6137 * v6091)
  t203 = (v6156 | v5355)
  t204 = (v6139 - v6129)
  t205 = (v6176 * v6158)
  t206 = (v6207 >> 0x9)
  t207 = (v6216 - v6129)
  t208 = (v6129 + v6184)
  t209 = (v6218 - v6184)
  t210 = (v6244 | v6246)
  t211 = (v6234 * v6248)
  t212 = (v6266 + v6226)
  t213 = zext<?>(v6302)
  t214 = zext<?>(v6307)
  t215 = concat(0x0, ((v6324 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6334)
  t217 = (v6343 << 0x15)
  t218 = (v6308 | v6345)
  t219 = concat(0x0, ((v6371 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6375)
  t221 = zext<?>(v6383)
  t222 = (v6352 & v6392)
  t223 = zext<?>(v6401)
  t224 = (v6384 << 0x2a)
  t225 = (v6394 | v6409)
  t226 = concat(extract<63:8>(v6078), ((v6428 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((v6324 == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)))
  t228 = concat(0x0, ((((v6324 == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)) ^ v3829))
  t229 = zext<?>(v6447)
  t230 = (v6448 << 0x3f)
  t231 = ((extract<0:0>((v6416 >> 0x3f)) == 0) ? v6416 : (v6416 & (v6416 - 0x8000000000000000)))
  t232 = (v6458 | v6450)
  t233 = zext<?>(v6480)
  t234 = (v6501 - v6460)
  t235 = (v6503 * v6494)
  t236 = (v6517 | v6515)
  t237 = (v6515 + v6481)
  t238 = -(v6519)
  t239 = (v6534 + v6481)
  t240 = (v6542 + 0x1ff)
  t241 = concat(0x0, (((~(v6567) & ~(v6571)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v6583)
  t243 = (v6592 & v6550)
  t244 = (v6584 << 0x29)
  t245 = (v6594 | v6601)
  t246 = (v6608 - v6460)
  t247 = (v6615 - v6511)
  t248 = (v6623 * v6631)
  t249 = (v6633 + v6511)
  t250 = (v6637 + v6460)
  t251 = (v6666 + v6664)
  t252 = (v6676 - v6678)
  t253 = (v6680 * v6494)
  t254 = (v6494 * v6668)
  t255 = (v6696 + v6698)
  t256 = (v6700 - v6692)
  t257 = (v6708 + v6664)
  t258 = (v6668 - v6692)
  t259 = (v6726 + v6692)
  t260 = (v6734 - v6750)
  t261 = (v6742 + v6750)
  t262 = (v6772 + v6770)
  t263 = (v6754 * v5914)
  t264 = (v6774 + v6782)
  t265 = (v6814 - v6688)
  t266 = (v6830 + v6822)
  t267 = (v6688 + v6678)
  t268 = (v6832 * v6631)
  t269 = (v6848 + v6840)
  t270 = (v6698 - v6875)
  t271 = (v6889 * v6897)
  t272 = (v6914 + v6899)
  t273 = (v6930 | v5050)
  t274 = (v6937 | v6852)
  t275 = (v6946 | v6953)
  t276 = (v6885 * v6955)
  t277 = (v6962 + v6875)
  t278 = (v6209 - v6985)
  t279 = (v6987 * v6852)
  t280 = (v6995 + v6985)
  t281 = (v7020 * v7022)
  t282 = (v7022 - v7028)
  t283 = (v6897 * v7030)
  t284 = (v7024 - v7028)
  t285 = (v7028 + v7038)
  t286 = (v7042 - v7038)
  t287 = (v7030 - v7038)
  t288 = (v7058 * v7074)
  t289 = (v7050 + v7076)
  t290 = (v7066 - v7076)
  t291 = (v7088 * v6852)
  t292 = (v7096 + v7080)
  t293 = (v7123 * v6955)
  t294 = (v7131 + v7121)
  t295 = (v7154 - v7156)
  t296 = (v7158 * v6955)
  t297 = (v7166 + v7156)
  t298 = (v7189 - v7191)
  t299 = (v7193 * v6955)
  t300 = (v7201 + v7191)
  t301 = (v7234 | v6953)
  t302 = (v7241 * v7226)
  t303 = (v7250 + v6875)
  t304 = (v7296 * v7304)
  t305 = (v7310 * v7304)
  t306 = (v7316 - v7318)
  t307 = (v7304 * v7320)
  t308 = (v7332 - v7318)
  t309 = (v7334 - v7328)
  t310 = (v7342 * v7074)
  t311 = (v7318 + v7328)
  t312 = (v7320 - v7328)
  t313 = (v7354 + v7350)
  t314 = (v7362 - v7350)
  t315 = (v7378 * v6944)
  t316 = (v7386 + v7370)
  t317 = (v7411 + v7409)
  t318 = (v7413 - v7284)
  t319 = (v7306 + v7284)
  t320 = (v7421 - v7306)
  t321 = (v7439 + v7431)
  t322 = (v7441 * v7449)
  t323 = (v7451 + v7429)
  t324 = (v7503 + v5081)
  t325 = (v7525 - v7521)
  t326 = (v7541 + v7533)
  t327 = (v7543 * v5050)
  t328 = (v7565 + v7551)
  t329 = (v7611 - v6926)
  t330 = (v7621 + v7613)
  t331 = (v7623 * v7248)
  t332 = (v7613 - v7631)
  t333 = (v7643 + v7635)
  t334 = (v7635 - v7653)
  t335 = (v7667 + v7665)
  t336 = (v7669 * v7449)
  t337 = (v7312 + v7483)
  t338 = (v7681 + v6926)
  t339 = (v7689 + v7631)
  t340 = (v7697 + v7653)
  t341 = (v7705 + v7677)
  t342 = (v7721 + v7713)
  t343 = (v7723 + v6070)
  t344 = (v7941 * v7939)
  t345 = (v7947 >> 0x20)
  t346 = (v7956 >> 0x3c)
  t347 = zext<?>(v7967)
  t348 = (v7965 >> (zext<64>(extract<7:0>(v7958)) & 0x3f))
  t349 = (v7970 ^ v7943)
  t350 = (v7977 * v7939)
  t351 = (v7984 ^ v7937)
  t352 = (v7935 << 0x9)
  t353 = (v7995 | v7771)
  t354 = zext<?>(v8010)
  t355 = (v7949 >> (zext<64>(extract<7:0>(v7958)) & 0x3f))
  t356 = (v7943 ^ v8013)
  t357 = (v8020 * v7939)
  t358 = (v8027 ^ v7937)
  t359 = (v8038 * v7988)
  t360 = -(v8040)
  t361 = (v8056 * v7988)
  t362 = -(v8058)
  t363 = (v8074 * v7988)
  t364 = -(v8076)
  t365 = (v8092 * v7988)
  t366 = -(v8094)
  t367 = (v8110 * v8031)
  t368 = (v8116 ^ v7937)
  t369 = (v8118 ^ v8112)
  t370 = (v8132 * v7988)
  t371 = (v8138 - v8134)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2050)
  t380 = extract<55:48>(v2050)
  t381 = extract<47:40>(v2050)
  t382 = extract<39:32>(v2050)
  t383 = extract<31:24>(v2050)
  t384 = extract<23:16>(v2050)
  t385 = extract<15:8>(v2050)
  t386 = extract<63:56>(v2056)
  t387 = extract<55:48>(v2056)
  t388 = extract<47:40>(v2056)
  t389 = extract<39:32>(v2056)
  t390 = extract<31:24>(v2056)
  t391 = extract<23:16>(v2056)
  t392 = extract<15:8>(v2056)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2055)
  t408 = extract<55:48>(v2055)
  t409 = extract<47:40>(v2055)
  t410 = extract<39:32>(v2055)
  t411 = extract<31:24>(v2055)
  t412 = extract<23:16>(v2055)
  t413 = extract<15:8>(v2055)
  t414 = extract<63:56>(v2054)
  t415 = extract<55:48>(v2054)
  t416 = extract<47:40>(v2054)
  t417 = extract<39:32>(v2054)
  t418 = extract<31:24>(v2054)
  t419 = extract<23:16>(v2054)
  t420 = extract<15:8>(v2054)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2247)
  t429 = extract<55:48>(v2247)
  t430 = extract<47:40>(v2247)
  t431 = extract<39:32>(v2247)
  t432 = extract<31:24>(v2247)
  t433 = extract<23:16>(v2247)
  t434 = extract<15:8>(v2247)
  t435 = extract<63:56>(v2058)
  t436 = extract<55:48>(v2058)
  t437 = extract<47:40>(v2058)
  t438 = extract<39:32>(v2058)
  t439 = extract<31:24>(v2058)
  t440 = extract<23:16>(v2058)
  t441 = extract<15:8>(v2058)
  t442 = extract<63:56>(v2053)
  t443 = extract<55:48>(v2053)
  t444 = extract<47:40>(v2053)
  t445 = extract<39:32>(v2053)
  t446 = extract<31:24>(v2053)
  t447 = extract<23:16>(v2053)
  t448 = extract<15:8>(v2053)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v3319)
  t457 = extract<55:48>(v3319)
  t458 = extract<47:40>(v3319)
  t459 = extract<39:32>(v3319)
  t460 = extract<31:24>(v3319)
  t461 = extract<23:16>(v3319)
  t462 = extract<15:8>(v3319)
  t463 = extract<63:56>(v3441)
  t464 = extract<55:48>(v3441)
  t465 = extract<47:40>(v3441)
  t466 = extract<39:32>(v3441)
  t467 = extract<31:24>(v3441)
  t468 = extract<23:16>(v3441)
  t469 = extract<15:8>(v3441)
  t470 = extract<63:56>(v3454)
  t471 = extract<55:48>(v3454)
  t472 = extract<47:40>(v3454)
  t473 = extract<39:32>(v3454)
  t474 = extract<31:24>(v3454)
  t475 = extract<23:16>(v3454)
  t476 = extract<15:8>(v3454)
  t477 = extract<63:56>(v3480)
  t478 = extract<55:48>(v3480)
  t479 = extract<47:40>(v3480)
  t480 = extract<39:32>(v3480)
  t481 = extract<31:24>(v3480)
  t482 = extract<23:16>(v3480)
  t483 = extract<15:8>(v3480)
  t484 = extract<63:56>(v3495)
  t485 = extract<55:48>(v3495)
  t486 = extract<47:40>(v3495)
  t487 = extract<39:32>(v3495)
  t488 = extract<31:24>(v3495)
  t489 = extract<23:16>(v3495)
  t490 = extract<15:8>(v3495)
  t491 = extract<63:56>(v3508)
  t492 = extract<55:48>(v3508)
  t493 = extract<47:40>(v3508)
  t494 = extract<39:32>(v3508)
  t495 = extract<31:24>(v3508)
  t496 = extract<23:16>(v3508)
  t497 = extract<15:8>(v3508)
  t498 = extract<63:56>(v3521)
  t499 = extract<55:48>(v3521)
  t500 = extract<47:40>(v3521)
  t501 = extract<39:32>(v3521)
  t502 = extract<31:24>(v3521)
  t503 = extract<23:16>(v3521)
  t504 = extract<15:8>(v3521)
  t505 = extract<63:56>(v3547)
  t506 = extract<55:48>(v3547)
  t507 = extract<47:40>(v3547)
  t508 = extract<39:32>(v3547)
  t509 = extract<31:24>(v3547)
  t510 = extract<23:16>(v3547)
  t511 = extract<15:8>(v3547)
  t512 = extract<63:56>(v3560)
  t513 = extract<55:48>(v3560)
  t514 = extract<47:40>(v3560)
  t515 = extract<39:32>(v3560)
  t516 = extract<31:24>(v3560)
  t517 = extract<23:16>(v3560)
  t518 = extract<15:8>(v3560)
  t519 = extract<63:56>(v3586)
  t520 = extract<55:48>(v3586)
  t521 = extract<47:40>(v3586)
  t522 = extract<39:32>(v3586)
  t523 = extract<31:24>(v3586)
  t524 = extract<23:16>(v3586)
  t525 = extract<15:8>(v3586)
  t526 = extract<31:0>(v3493)
  t527 = (v3614 & 0x1fffff)
  t528 = extract<31:0>((0x10 + v3493))
  t529 = (v3625 & 0x1fffff)
  t530 = extract<63:56>(v3640)
  t531 = extract<55:48>(v3640)
  t532 = extract<47:40>(v3640)
  t533 = extract<39:32>(v3640)
  t534 = extract<31:24>(v3640)
  t535 = extract<23:16>(v3640)
  t536 = extract<15:8>(v3640)
  t537 = extract<31:0>(v3640)
  t538 = (v3658 & 0x1fffff)
  t539 = (v3628 - v3617)
  t540 = (v3677 + zext<?>(v3671))
  t541 = (v3680 & 0x1fffff)
  t542 = extract<63:56>(v3638)
  t543 = extract<55:48>(v3638)
  t544 = extract<47:40>(v3638)
  t545 = extract<39:32>(v3638)
  t546 = extract<31:24>(v3638)
  t547 = extract<23:16>(v3638)
  t548 = extract<15:8>(v3638)
  t549 = extract<63:56>(v3728)
  t550 = extract<55:48>(v3728)
  t551 = extract<47:40>(v3728)
  t552 = extract<39:32>(v3728)
  t553 = extract<31:24>(v3728)
  t554 = extract<23:16>(v3728)
  t555 = extract<15:8>(v3728)
  t556 = extract<31:0>(v3728)
  t557 = (v3746 & 0x1fffff)
  t558 = (v3705 - v3661)
  t559 = (v3765 + zext<?>(v3759))
  t560 = (v3768 & 0x1fffff)
  t561 = extract<63:56>(v3812)
  t562 = extract<55:48>(v3812)
  t563 = extract<47:40>(v3812)
  t564 = extract<39:32>(v3812)
  t565 = extract<31:24>(v3812)
  t566 = extract<23:16>(v3812)
  t567 = extract<15:8>(v3812)
  t568 = (v3749 - v3802)
  t569 = ((((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3819))
  t570 = zext<?>(v3887)
  t571 = extract<63:56>(v3997)
  t572 = extract<55:48>(v3997)
  t573 = extract<47:40>(v3997)
  t574 = extract<39:32>(v3997)
  t575 = extract<31:24>(v3997)
  t576 = extract<23:16>(v3997)
  t577 = extract<15:8>(v3997)
  t578 = (extract<31:0>(v4994) & 0x1)
  t579 = extract<63:56>(v5050)
  t580 = extract<55:48>(v5050)
  t581 = extract<47:40>(v5050)
  t582 = extract<39:32>(v5050)
  t583 = extract<31:24>(v5049)
  t584 = extract<23:16>(v5049)
  t585 = extract<15:8>(v5049)
  t586 = extract<63:56>(v5081)
  t587 = extract<55:48>(v5081)
  t588 = extract<47:40>(v5081)
  t589 = extract<39:32>(v5081)
  t590 = extract<31:24>(v5081)
  t591 = extract<23:16>(v5081)
  t592 = extract<15:8>(v5081)
  t593 = extract<63:56>(v5260)
  t594 = extract<55:48>(v5260)
  t595 = extract<47:40>(v5260)
  t596 = extract<39:32>(v5260)
  t597 = extract<31:24>(v5260)
  t598 = extract<23:16>(v5260)
  t599 = extract<15:8>(v5260)
  t600 = (v5450 - v5457)
  t601 = (((v5377 == 1) ? 0x1 : 0x0) & 0x1)
  t602 = zext<?>(v5471)
  t603 = (extract<31:0>(v5469) & v5472)
  t604 = (extract<31:0>(v5904) & 0x1)
  t605 = extract<63:56>(v5965)
  t606 = extract<55:48>(v5965)
  t607 = extract<47:40>(v5965)
  t608 = extract<39:32>(v5965)
  t609 = extract<31:24>(v5965)
  t610 = extract<23:16>(v5965)
  t611 = extract<15:8>(v5965)
  t612 = extract<63:56>(v5914)
  t613 = extract<55:48>(v5914)
  t614 = extract<47:40>(v5914)
  t615 = extract<39:32>(v5914)
  t616 = extract<31:24>(v5906)
  t617 = extract<23:16>(v5906)
  t618 = extract<15:8>(v5906)
  t619 = extract<63:56>(v6070)
  t620 = extract<55:48>(v6070)
  t621 = extract<47:40>(v6070)
  t622 = extract<39:32>(v6070)
  t623 = extract<31:24>(v6070)
  t624 = extract<23:16>(v6070)
  t625 = extract<15:8>(v6070)
  t626 = extract<63:56>(v6107)
  t627 = extract<55:48>(v6107)
  t628 = extract<47:40>(v6107)
  t629 = extract<39:32>(v6107)
  t630 = extract<31:24>(v6107)
  t631 = extract<23:16>(v6107)
  t632 = extract<15:8>(v6107)
  t633 = extract<63:56>(v5476)
  t634 = extract<55:48>(v5476)
  t635 = extract<47:40>(v5476)
  t636 = extract<39:32>(v5476)
  t637 = extract<31:24>(v5475)
  t638 = extract<23:16>(v5475)
  t639 = extract<15:8>(v5475)
  t640 = extract<63:56>(v6158)
  t641 = extract<55:48>(v6158)
  t642 = extract<47:40>(v6158)
  t643 = extract<39:32>(v6158)
  t644 = extract<31:24>(v6158)
  t645 = extract<23:16>(v6158)
  t646 = extract<15:8>(v6158)
  t647 = extract<63:56>(v6248)
  t648 = extract<55:48>(v6248)
  t649 = extract<47:40>(v6248)
  t650 = extract<39:32>(v6248)
  t651 = extract<31:24>(v6248)
  t652 = extract<23:16>(v6248)
  t653 = extract<15:8>(v6248)
  t654 = extract<63:56>(v6078)
  t655 = extract<55:48>(v6078)
  t656 = extract<47:40>(v6078)
  t657 = extract<39:32>(v6078)
  t658 = extract<31:24>(v6078)
  t659 = extract<23:16>(v6078)
  t660 = extract<15:8>(v6078)
  t661 = extract<63:56>(v6270)
  t662 = extract<55:48>(v6270)
  t663 = extract<47:40>(v6270)
  t664 = extract<39:32>(v6270)
  t665 = extract<31:24>(v6270)
  t666 = extract<23:16>(v6270)
  t667 = extract<15:8>(v6270)
  t668 = extract<31:0>((0x18 + v6300))
  t669 = (v6302 & 0x1fffff)
  t670 = (v6307 - 0x18)
  t671 = (extract<31:0>(v6332) + extract<31:0>(v6330))
  t672 = (v6334 & 0x1fffff)
  t673 = (extract<31:0>(v6373) & extract<31:0>(v6330))
  t674 = (v6375 + extract<31:0>(v3728))
  t675 = (v6334 | v6383)
  t676 = (v6401 & 0x1fffff)
  t677 = ((((v6324 == 1) ? 0x1 : 0x0) & ((v6428 == 1) ? 0x1 : 0x0)) ^ v3829)
  t678 = zext<?>(v6446)
  t679 = extract<31:0>(v6091)
  t680 = (v6481 - v6526)
  t681 = (v6526 - v6550)
  t682 = (extract<31:0>(v6573) - zext<?>(v6577))
  t683 = extract<63:56>(v6645)
  t684 = extract<55:48>(v6645)
  t685 = extract<47:40>(v6645)
  t686 = extract<39:32>(v6645)
  t687 = extract<31:24>(v6645)
  t688 = extract<23:16>(v6645)
  t689 = extract<15:8>(v6645)
  t690 = extract<63:56>(v6786)
  t691 = extract<55:48>(v6786)
  t692 = extract<47:40>(v6786)
  t693 = extract<39:32>(v6786)
  t694 = extract<31:24>(v6786)
  t695 = extract<23:16>(v6786)
  t696 = extract<15:8>(v6786)
  t697 = extract<63:56>(v6854)
  t698 = extract<55:48>(v6854)
  t699 = extract<47:40>(v6854)
  t700 = extract<39:32>(v6854)
  t701 = extract<31:24>(v6854)
  t702 = extract<23:16>(v6854)
  t703 = extract<15:8>(v6854)
  t704 = extract<63:56>(v6899)
  t705 = extract<55:48>(v6899)
  t706 = extract<47:40>(v6899)
  t707 = extract<39:32>(v6899)
  t708 = extract<31:24>(v6899)
  t709 = extract<23:16>(v6899)
  t710 = extract<15:8>(v6899)
  t711 = extract<63:56>(v6966)
  t712 = extract<55:48>(v6966)
  t713 = extract<47:40>(v6966)
  t714 = extract<39:32>(v6966)
  t715 = extract<31:24>(v6966)
  t716 = extract<23:16>(v6966)
  t717 = extract<15:8>(v6966)
  t718 = extract<63:56>(v6999)
  t719 = extract<55:48>(v6999)
  t720 = extract<47:40>(v6999)
  t721 = extract<39:32>(v6999)
  t722 = extract<31:24>(v6999)
  t723 = extract<23:16>(v6999)
  t724 = extract<15:8>(v6999)
  t725 = extract<63:56>(v7100)
  t726 = extract<55:48>(v7100)
  t727 = extract<47:40>(v7100)
  t728 = extract<39:32>(v7100)
  t729 = extract<31:24>(v7100)
  t730 = extract<23:16>(v7100)
  t731 = extract<15:8>(v7100)
  t732 = extract<63:56>(v7135)
  t733 = extract<55:48>(v7135)
  t734 = extract<47:40>(v7135)
  t735 = extract<39:32>(v7135)
  t736 = extract<31:24>(v7135)
  t737 = extract<23:16>(v7135)
  t738 = extract<15:8>(v7135)
  t739 = extract<63:56>(v7170)
  t740 = extract<55:48>(v7170)
  t741 = extract<47:40>(v7170)
  t742 = extract<39:32>(v7170)
  t743 = extract<31:24>(v7170)
  t744 = extract<23:16>(v7170)
  t745 = extract<15:8>(v7170)
  t746 = extract<63:56>(v7205)
  t747 = extract<55:48>(v7205)
  t748 = extract<47:40>(v7205)
  t749 = extract<39:32>(v7205)
  t750 = extract<31:24>(v7205)
  t751 = extract<23:16>(v7205)
  t752 = extract<15:8>(v7205)
  t753 = extract<63:56>(v7254)
  t754 = extract<55:48>(v7254)
  t755 = extract<47:40>(v7254)
  t756 = extract<39:32>(v7254)
  t757 = extract<31:24>(v7254)
  t758 = extract<23:16>(v7254)
  t759 = extract<15:8>(v7254)
  t760 = extract<63:56>(v7390)
  t761 = extract<55:48>(v7390)
  t762 = extract<47:40>(v7390)
  t763 = extract<39:32>(v7390)
  t764 = extract<31:24>(v7390)
  t765 = extract<23:16>(v7390)
  t766 = extract<15:8>(v7390)
  t767 = extract<63:56>(v7455)
  t768 = extract<55:48>(v7455)
  t769 = extract<47:40>(v7455)
  t770 = extract<39:32>(v7455)
  t771 = extract<31:24>(v7455)
  t772 = extract<23:16>(v7455)
  t773 = extract<15:8>(v7455)
  t774 = extract<63:56>(v7573)
  t775 = extract<55:48>(v7573)
  t776 = extract<47:40>(v7573)
  t777 = extract<39:32>(v7573)
  t778 = extract<31:24>(v7573)
  t779 = extract<23:16>(v7573)
  t780 = extract<15:8>(v7573)
  t781 = extract<63:56>(v7787)
  t782 = extract<55:48>(v7787)
  t783 = extract<47:40>(v7787)
  t784 = extract<39:32>(v7787)
  t785 = extract<31:24>(v7787)
  t786 = extract<23:16>(v7787)
  t787 = extract<15:8>(v7787)
  t788 = extract<63:56>(v7791)
  t789 = extract<55:48>(v7791)
  t790 = extract<47:40>(v7791)
  t791 = extract<39:32>(v7791)
  t792 = extract<31:24>(v7791)
  t793 = extract<23:16>(v7791)
  t794 = extract<15:8>(v7791)
  t795 = extract<63:56>(v7811)
  t796 = extract<55:48>(v7811)
  t797 = extract<47:40>(v7811)
  t798 = extract<39:32>(v7811)
  t799 = extract<31:24>(v7811)
  t800 = extract<23:16>(v7811)
  t801 = extract<15:8>(v7811)
  t802 = extract<63:56>(v7801)
  t803 = extract<55:48>(v7801)
  t804 = extract<47:40>(v7801)
  t805 = extract<39:32>(v7801)
  t806 = extract<31:24>(v7801)
  t807 = extract<23:16>(v7801)
  t808 = extract<15:8>(v7801)
  t809 = extract<63:56>(v7807)
  t810 = extract<55:48>(v7807)
  t811 = extract<47:40>(v7807)
  t812 = extract<39:32>(v7807)
  t813 = extract<31:24>(v7807)
  t814 = extract<23:16>(v7807)
  t815 = extract<15:8>(v7807)
  t816 = extract<63:56>(v7765)
  t817 = extract<55:48>(v7765)
  t818 = extract<47:40>(v7765)
  t819 = extract<39:32>(v7765)
  t820 = extract<31:24>(v7765)
  t821 = extract<23:16>(v7765)
  t822 = extract<15:8>(v7765)
  t823 = extract<63:56>(v7799)
  t824 = extract<55:48>(v7799)
  t825 = extract<47:40>(v7799)
  t826 = extract<39:32>(v7799)
  t827 = extract<31:24>(v7799)
  t828 = extract<23:16>(v7799)
  t829 = extract<15:8>(v7799)
  t830 = extract<31:0>(v7958)
  t831 = extract<7:0>(v8134)
  t832 = (0x2 * extract<7:0>(v8134))
  t833 = (0x3 * extract<7:0>(v8134))
  t834 = (0x4 * extract<7:0>(v8134))
  t835 = (0x5 * extract<7:0>(v8134))
  t836 = (0x6 * extract<7:0>(v8134))
  t837 = (0x7 * extract<7:0>(v8134))
  t838 = (0x8 * extract<7:0>(v8134))
  t839 = (0x9 * extract<7:0>(v8134))
  t840 = (0xa * extract<7:0>(v8134))
  t841 = (0xb * extract<7:0>(v8134))
  t842 = (0xc * extract<7:0>(v8134))
  t843 = (0xd * extract<7:0>(v8134))
  t844 = (0xe * extract<7:0>(v8134))
  t845 = (0xf * extract<7:0>(v8134))
  t846 = (0x10 * extract<7:0>(v8134))
  t847 = (0x11 * extract<7:0>(v8134))
  t848 = (0x12 * extract<7:0>(v8134))
  t849 = (0x13 * extract<7:0>(v8134))
  t850 = (0x14 * extract<7:0>(v8134))
  t851 = (0x15 * extract<7:0>(v8134))
  t852 = (0x16 * extract<7:0>(v8134))
  t853 = (0x17 * extract<7:0>(v8134))
  t854 = (0x18 * extract<7:0>(v8134))
  t855 = (0x19 * extract<7:0>(v8134))
  t856 = (0x1a * extract<7:0>(v8134))
  t857 = (0x1b * extract<7:0>(v8134))
  t858 = (0x1c * extract<7:0>(v8134))
  t859 = (0x1d * extract<7:0>(v8134))
  t860 = (0x1e * extract<7:0>(v8134))
  t861 = (0x1f * extract<7:0>(v8134))
  t862 = (0x20 * extract<7:0>(v8134))
  t863 = (0x21 * extract<7:0>(v8134))
  t864 = (0x22 * extract<7:0>(v8134))
  t865 = (0x23 * extract<7:0>(v8134))
  t866 = (0x24 * extract<7:0>(v8134))
  t867 = (0x25 * extract<7:0>(v8134))
  t868 = (0x26 * extract<7:0>(v8134))
  t869 = (0x27 * extract<7:0>(v8134))
  t870 = (0x28 * extract<7:0>(v8134))
  t871 = (0x29 * extract<7:0>(v8134))
  t872 = (0x2a * extract<7:0>(v8134))
  t873 = (0x2b * extract<7:0>(v8134))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bf3905: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180590bb6: mov rbp, rsp
    rbp = v2770;

    // 0x180590bc0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x180590be7: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180590bf9: mov rax, rdi
    rax = v2826;

    // 0x180590c0c: imul rcx, rdx
    rcx = v2846;

    // 0x180590c41: mov rax, rdi
    rax = v2826;

    // 0x180590c54: imul rcx, rdx
    rcx = v2925;

    // 0x180590c6b: mov rax, rdi
    rax = v2826;

    // 0x180590c7e: imul rcx, rdx
    rcx = v2974;

    // 0x180590c95: mov rax, rdi
    rax = v2826;

    // 0x180590ca8: imul rcx, rdx
    rcx = v3023;

    // 0x180590cc3: mov rax, rdi
    rax = v2826;

    // 0x180590cd6: imul rcx, rdx
    rcx = v3083;

    // 0x180590cf1: mov rax, rdi
    rax = v2826;

    // 0x180590d04: imul rcx, rdx
    rcx = v3143;

    // 0x180590d1f: mov rax, rdi
    rax = v2826;

    // 0x180590d32: imul rcx, rdx
    rcx = v3203;

    // 0x180590d44: mov rax, rbx
    rax = v2822;

    // 0x180590d54: mov rcx, r8
    rcx = v2792;

    // 0x180590d65: mov rbx, rax
    rbx = v3255;

    // 0x180590d72: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180590d77: add r8, rbx
    r8 = t1;

    // 0x180590d8e: mov r8, rdi
    r8 = v2826;

    // 0x180590da1: mov rbx, r8
    rbx = v3359;

    // 0x180590da4: imul rbx, rdx
    rbx = v3367;

    // 0x180590dd6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180590de1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180590ded: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180590df9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180590e05: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180590e11: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180590e19: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180590e25: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180590e34: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180590e52: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180590e61: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180590e70: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180590e7f: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180590e9f: mov r10d, edx
    r10 = t2;

    // 0x180590ea2: and r10d, r12d
    r10 = t3;

    // 0x180590ea5: lea esi, [rdx + 0x10]
    rsi = t4;

    // 0x180590ea8: and esi, r12d
    rsi = t5;

    // 0x180590eab: mov rcx, rdx
    rcx = v3493;

    // 0x180590eae: mov r13, rdx
    r13 = v3493;

    // 0x180590eb1: shr rcx, 0x15
    rcx = t6;

    // 0x180590ebc: mov edx, ecx
    rdx = t7;

    // 0x180590ebe: and edx, r12d
    rdx = t8;

    // 0x180590ec4: mov r10d, ecx
    r10 = t9;

    // 0x180590ec7: adc r10d, 0
    r10 = t10;

    // 0x180590ecb: mov ecx, r10d
    rcx = t10;

    // 0x180590ece: shl r10, 0x15
    r10 = t11;

    // 0x180590ed2: or rsi, r10
    rsi = t12;

    // 0x180590ed5: and ecx, r12d
    rcx = t13;

    // 0x180590ede: mov r12, r13
    r12 = v3638;

    // 0x180590ee8: shr r12, 0x2a
    r12 = t14;

    // 0x180590ef3: mov r10d, r12d
    r10 = t15;

    // 0x180590ef6: and r10d, r14d
    r10 = t16;

    // 0x180590efb: mov ecx, r12d
    rcx = t17;

    // 0x180590efe: adc ecx, 0
    rcx = t18;

    // 0x180590f01: mov edx, ecx
    rdx = t18;

    // 0x180590f03: shl rcx, 0x2a
    rcx = t19;

    // 0x180590f11: and rsi, r12
    rsi = t20;

    // 0x180590f14: or rsi, rcx
    rsi = t21;

    // 0x180590f17: and edx, r14d
    rdx = t22;

    // 0x180590f1a: mov rcx, r13
    rcx = v3638;

    // 0x180590f1d: shr rcx, 0x3f
    rcx = t23;

    // 0x180590f21: mov r14, rcx
    r14 = v3812;

    // 0x180590f38: mov rcx, qword ptr [rcx + r11]
    rcx = v2896;

    // 0x180590f43: seta cl
    rcx = t24;

    // 0x180590f50: mov r9, qword ptr [rdx + r9]
    r9 = v2896;

    // 0x180590f54: btr rsi, 0x3f
    rsi = t25;

    // 0x180590f5c: add rax, rsi
    rax = t26;

    // 0x180590f5f: xor cl, r14b
    rcx = t27;

    // 0x180590f62: movzx ecx, cl
    rcx = t28;

    // 0x180590f65: shl rcx, 0x3f
    rcx = t29;

    // 0x180590f69: add rax, rcx
    rax = t30;

    // 0x180590f6c: sub rax, r15
    rax = t31;

    // 0x180590f79: add rax, rcx
    rax = t32;

    // 0x180590f7c: mov r11, qword ptr [rbp - 8]
    r11 = v3404;

    // 0x180590f80: imul rax, r11
    rax = v3916;

    // 0x180590f91: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x180590f9f: mov r14, qword ptr [rbp - 0x78]
    r14 = v2822;

    // 0x180590fa9: sub r8, rax
    r8 = t33;

    // 0x180590fac: add r15, rax
    r15 = t34;

    // 0x180590faf: imul r8, r12
    r8 = v3977;

    // 0x180590fb3: add r15, r8
    r15 = t35;

    // 0x180590fc7: mov rcx, rdi
    rcx = v2826;

    // 0x180590fe7: imul rcx, rdx
    rcx = v4037;

    // 0x18059100e: mov rdx, rcx
    rdx = v4106;

    // 0x180591011: mov r15, qword ptr [rbp - 0x50]
    r15 = v2820;

    // 0x180591015: imul rdx, r15
    rdx = v4114;

    // 0x180591042: imul rdi, r11
    rdi = v4149;

    // 0x18059104c: imul rcx, r12
    rcx = v4185;

    // 0x18059105d: mov rsi, r9
    rsi = v3859;

    // 0x180591060: mov r8, r9
    r8 = v3859;

    // 0x18059106a: mov rcx, r8
    rcx = v4226;

    // 0x180591071: mov rdi, r8
    rdi = v4226;

    // 0x180591085: mov r11, rsi
    r11 = v4215;

    // 0x180591088: mov rbx, rsi
    rbx = v4215;

    // 0x180591092: mov rcx, r11
    rcx = v4268;

    // 0x180591099: mov rsi, r11
    rsi = v4268;

    // 0x1805910cb: mov r8, rbx
    r8 = v4259;

    // 0x1805910d5: mov rcx, r8
    rcx = v4347;

    // 0x1805910dc: mov r9, r8
    r9 = v4347;

    // 0x180591107: mov r9, rbx
    r9 = v4259;

    // 0x180591118: mov rcx, r9
    rcx = v4425;

    // 0x18059111f: mov r11, r9
    r11 = v4425;

    // 0x180591154: mov r9, rbx
    r9 = v4259;

    // 0x18059115e: mov rcx, r9
    rcx = v4508;

    // 0x180591165: mov r11, r9
    r11 = v4508;

    // 0x180591195: mov r11, qword ptr [rbp - 0x68]
    r11 = v3480;

    // 0x180591199: mov r9, r11
    r9 = v4576;

    // 0x18059119c: xor r9, rdi
    r9 = t36;

    // 0x18059119f: imul r9, rdi
    r9 = t37;

    // 0x1805911a3: mov rcx, r9
    rcx = v4587;

    // 0x1805911a6: shr rcx, 0x3c
    rcx = t38;

    // 0x1805911aa: mov rsi, r9
    rsi = v4587;

    // 0x1805911ad: shr rsi, 0x20
    rsi = t39;

    // 0x1805911b1: shr rsi, cl
    rsi = t40;

    // 0x1805911bb: xor rsi, r9
    rsi = t41;

    // 0x1805911be: imul rsi, rdi
    rsi = t42;

    // 0x1805911cc: mov r8, r11
    r8 = v4576;

    // 0x1805911cf: xor r8, rdi
    r8 = t43;

    // 0x1805911d2: imul r8, rdi
    r8 = t44;

    // 0x1805911d6: mov rcx, r8
    rcx = v4649;

    // 0x1805911d9: shr rcx, 0x3c
    rcx = t45;

    // 0x1805911dd: mov rdx, r8
    rdx = v4649;

    // 0x1805911e0: shr rdx, 0x20
    rdx = t46;

    // 0x1805911e4: shr rdx, cl
    rdx = t47;

    // 0x1805911e7: xor rdx, r8
    rdx = t48;

    // 0x1805911ea: imul rdx, rdi
    rdx = t49;

    // 0x1805911ee: xor rsi, rdx
    rsi = t50;

    // 0x1805911fb: mov r8, r11
    r8 = v4576;

    // 0x1805911fe: xor r8, rdi
    r8 = t51;

    // 0x180591201: imul r8, rdi
    r8 = t52;

    // 0x180591205: mov rcx, r8
    rcx = v4707;

    // 0x180591208: shr rcx, 0x3c
    rcx = t53;

    // 0x18059120c: mov r9, r8
    r9 = v4707;

    // 0x18059120f: shr r9, 0x20
    r9 = t54;

    // 0x180591213: shr r9, cl
    r9 = t55;

    // 0x180591220: xor rcx, rsi
    rcx = t56;

    // 0x180591223: xor r9, r8
    r9 = t57;

    // 0x180591226: imul r9, rdi
    r9 = t58;

    // 0x18059122a: xor r9, rdx
    r9 = t59;

    // 0x180591237: xor rsi, r9
    rsi = t60;

    // 0x18059123a: or rsi, rcx
    rsi = t61;

    // 0x180591247: mov r8, r11
    r8 = v4576;

    // 0x18059124a: xor r8, rdi
    r8 = t62;

    // 0x18059124d: imul r8, rdi
    r8 = t63;

    // 0x180591251: mov rcx, r8
    rcx = v4790;

    // 0x180591254: shr rcx, 0x3c
    rcx = t64;

    // 0x180591258: mov r9, r8
    r9 = v4790;

    // 0x18059125b: shr r9, 0x20
    r9 = t65;

    // 0x18059125f: shr r9, cl
    r9 = t66;

    // 0x180591262: xor r9, r8
    r9 = t67;

    // 0x180591265: imul r9, rdi
    r9 = t68;

    // 0x180591269: xor r9, rdx
    r9 = t69;

    // 0x180591276: xor rcx, r9
    rcx = t70;

    // 0x18059127c: mov r12, r13
    r12 = v3939;

    // 0x180591297: sub r8, rbx
    r8 = v4868;

    // 0x18059129a: imul r8, rdi
    r8 = v4881;

    // 0x1805912a0: or rcx, rsi
    rcx = t71;

    // 0x1805912ad: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3043;

    // 0x1805912b1: mov rcx, qword ptr [rcx + rsi]
    rcx = v2896;

    // 0x1805912c3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3103;

    // 0x1805912c7: mov rcx, qword ptr [rcx + rsi]
    rcx = v2896;

    // 0x1805912dc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3163;

    // 0x1805912e0: mov rcx, qword ptr [rcx + rsi]
    rcx = v2896;

    // 0x1805912f5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3234;

    // 0x1805912f9: mov rcx, qword ptr [rcx + rsi]
    rcx = v2896;

    // 0x18059130e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3997;

    // 0x180591312: mov r14, qword ptr [rcx + rsi]
    r14 = v2896;

    // 0x18059131d: sete dil
    rdi = t72;

    // 0x180591321: mov r9, rdi
    r9 = v4992;

    // 0x18059132e: mov rdi, r11
    rdi = v4576;

    // 0x180591331: xor rdi, rsi
    rdi = t73;

    // 0x180591334: imul rdi, rsi
    rdi = t74;

    // 0x180591338: mov rcx, rdi
    rcx = v5007;

    // 0x18059133b: shr rcx, 0x3c
    rcx = t75;

    // 0x18059133f: mov r11, rdi
    r11 = v5007;

    // 0x180591342: shr r11, 0x20
    r11 = t76;

    // 0x180591346: shr r11, cl
    r11 = t77;

    // 0x180591357: and r9d, r15d
    r9 = t78;

    // 0x18059135a: mov r14, r9
    r14 = v5050;

    // 0x180591361: xor r11, rdi
    r11 = t79;

    // 0x180591364: imul r11, rsi
    r11 = t80;

    // 0x180591368: xor r11, rdx
    r11 = t81;

    // 0x18059136f: add r8, rbx
    r8 = v4889;

    // 0x180591372: mov rax, r11
    rax = v5081;

    // 0x180591375: sub rax, r8
    rax = t82;

    // 0x180591382: add r9, rax
    r9 = t83;

    // 0x18059138f: imul rax, qword ptr [rbp - 0x80]
    rax = t84;

    // 0x18059139e: mov rsi, rax
    rsi = v5129;

    // 0x1805913a1: mov rdi, rax
    rdi = v5129;

    // 0x1805913a4: xor rsi, rdx
    rsi = t85;

    // 0x1805913a7: imul rsi, rdx
    rsi = t86;

    // 0x1805913ab: mov rcx, rsi
    rcx = v5146;

    // 0x1805913ae: shr rcx, 0x3c
    rcx = t87;

    // 0x1805913b2: mov rax, rsi
    rax = v5146;

    // 0x1805913b5: shr rax, 0x20
    rax = t88;

    // 0x1805913b9: shr rax, cl
    rax = t89;

    // 0x1805913bc: imul r9, r14
    r9 = t90;

    // 0x1805913c0: add r9, r8
    r9 = t91;

    // 0x1805913c3: xor rax, rsi
    rax = t92;

    // 0x1805913c6: imul rax, rdx
    rax = t93;

    // 0x1805913d4: mov r8, rdi
    r8 = v5137;

    // 0x1805913d7: xor rdi, rsi
    rdi = t94;

    // 0x1805913da: imul rdi, rsi
    rdi = t95;

    // 0x1805913de: mov rcx, rdi
    rcx = v5209;

    // 0x1805913e1: shr rcx, 0x3c
    rcx = t96;

    // 0x1805913e5: mov rdx, rdi
    rdx = v5209;

    // 0x1805913e8: shr rdx, 0x20
    rdx = t97;

    // 0x1805913ec: shr rdx, cl
    rdx = t98;

    // 0x1805913ef: xor rdx, rdi
    rdx = t99;

    // 0x1805913f2: imul rdx, rsi
    rdx = t100;

    // 0x1805913f6: xor rdx, rax
    rdx = t101;

    // 0x180591403: mov rdi, r8
    rdi = v5200;

    // 0x180591406: mov r11, r8
    r11 = v5200;

    // 0x180591409: xor rdi, rsi
    rdi = t102;

    // 0x18059140c: imul rdi, rsi
    rdi = t103;

    // 0x180591410: mov rcx, rdi
    rcx = v5269;

    // 0x180591413: shr rcx, 0x3c
    rcx = t104;

    // 0x180591417: mov r8, rdi
    r8 = v5269;

    // 0x18059141a: shr r8, 0x20
    r8 = t105;

    // 0x18059141e: shr r8, cl
    r8 = t106;

    // 0x18059142b: xor rcx, rdx
    rcx = t107;

    // 0x18059142e: xor r8, rdi
    r8 = t108;

    // 0x180591431: imul r8, rsi
    r8 = t109;

    // 0x180591435: xor r8, rax
    r8 = t110;

    // 0x180591442: xor rdx, r8
    rdx = t111;

    // 0x180591448: mov rdi, qword ptr [rbp - 8]
    rdi = v3404;

    // 0x180591459: sub rbx, r9
    rbx = t112;

    // 0x180591464: imul rbx, rsi
    rbx = v5347;

    // 0x180591468: or rdx, rcx
    rdx = t113;

    // 0x18059146b: sete dl
    rdx = t114;

    // 0x18059146e: and dl, dil
    rdx = t115;

    // 0x18059147b: mov rdi, r11
    rdi = v5260;

    // 0x180591485: xor rdi, rsi
    rdi = t116;

    // 0x180591488: imul rdi, rsi
    rdi = t117;

    // 0x18059148c: mov rcx, rdi
    rcx = v5410;

    // 0x18059148f: shr rcx, 0x3c
    rcx = t118;

    // 0x180591493: mov r8, rdi
    r8 = v5410;

    // 0x180591496: shr r8, 0x20
    r8 = t119;

    // 0x18059149a: shr r8, cl
    r8 = t120;

    // 0x18059149d: xor r8, rdi
    r8 = t121;

    // 0x1805914a0: imul r8, rsi
    r8 = t122;

    // 0x1805914a4: xor r8, rax
    r8 = t123;

    // 0x1805914ba: sete r12b
    r12 = t124;

    // 0x1805914be: movzx ecx, dl
    rcx = t125;

    // 0x1805914c1: and r12d, ecx
    r12 = t126;

    // 0x1805914ce: mov rsi, r11
    rsi = v5260;

    // 0x1805914d1: xor rsi, rdx
    rsi = t127;

    // 0x1805914d4: imul rsi, rdx
    rsi = t128;

    // 0x1805914d8: mov rcx, rsi
    rcx = v5494;

    // 0x1805914db: shr rcx, 0x3c
    rcx = t129;

    // 0x1805914df: mov r8, rsi
    r8 = v5494;

    // 0x1805914e2: shr r8, 0x20
    r8 = t130;

    // 0x1805914e6: shr r8, cl
    r8 = t131;

    // 0x1805914e9: xor r8, rsi
    r8 = t132;

    // 0x1805914ec: imul r8, rdx
    r8 = t133;

    // 0x1805914f0: xor r8, rax
    r8 = t134;

    // 0x1805914f3: sub r8, r9
    r8 = t135;

    // 0x1805914f6: sub r8, rbx
    r8 = t136;

    // 0x180591503: add rdi, r8
    rdi = t137;

    // 0x180591510: mov r11, qword ptr [rbp - 0x70]
    r11 = v3495;

    // 0x180591514: mov rdx, r11
    rdx = v5569;

    // 0x180591517: xor rdx, rax
    rdx = t138;

    // 0x18059151a: imul rdx, rax
    rdx = t139;

    // 0x18059151e: mov rcx, rdx
    rcx = v5580;

    // 0x180591521: shr rcx, 0x3c
    rcx = t140;

    // 0x180591525: mov rsi, rdx
    rsi = v5580;

    // 0x180591528: shr rsi, 0x20
    rsi = t141;

    // 0x18059152c: shr rsi, cl
    rsi = t142;

    // 0x18059152f: xor rsi, rdx
    rsi = t143;

    // 0x18059153c: mov r14, r11
    r14 = v5569;

    // 0x18059153f: xor r14, r8
    r14 = t144;

    // 0x180591542: imul r14, r8
    r14 = t145;

    // 0x180591546: mov rcx, r14
    rcx = v5627;

    // 0x180591549: shr rcx, 0x3c
    rcx = t146;

    // 0x18059154d: mov rdx, r14
    rdx = v5627;

    // 0x180591550: shr rdx, 0x20
    rdx = t147;

    // 0x180591554: shr rdx, cl
    rdx = t148;

    // 0x180591557: imul rsi, rax
    rsi = t149;

    // 0x18059155b: xor rdx, r14
    rdx = t150;

    // 0x18059155e: imul rdx, r8
    rdx = t151;

    // 0x180591562: xor rdx, rsi
    rdx = t152;

    // 0x18059156f: mov r8, r11
    r8 = v5569;

    // 0x180591572: xor r8, rax
    r8 = t153;

    // 0x180591575: imul r8, rax
    r8 = t154;

    // 0x180591579: mov rcx, r8
    rcx = v5689;

    // 0x18059157c: shr rcx, 0x3c
    rcx = t155;

    // 0x180591580: mov r14, r8
    r14 = v5689;

    // 0x180591583: shr r14, 0x20
    r14 = t156;

    // 0x180591587: shr r14, cl
    r14 = t157;

    // 0x180591594: xor rcx, rdx
    rcx = t158;

    // 0x180591597: xor r14, r8
    r14 = t159;

    // 0x18059159a: imul r14, rax
    r14 = t160;

    // 0x18059159e: xor r14, rsi
    r14 = t161;

    // 0x1805915ab: xor r15, r14
    r15 = t162;

    // 0x1805915ae: or r15, rcx
    r15 = t163;

    // 0x1805915bb: mov rdx, r11
    rdx = v5569;

    // 0x1805915be: xor rdx, rax
    rdx = t164;

    // 0x1805915c1: imul rdx, rax
    rdx = t165;

    // 0x1805915c5: mov rcx, rdx
    rcx = v5772;

    // 0x1805915c8: shr rcx, 0x3c
    rcx = t166;

    // 0x1805915cc: mov r8, rdx
    r8 = v5772;

    // 0x1805915cf: shr r8, 0x20
    r8 = t167;

    // 0x1805915d3: shr r8, cl
    r8 = t168;

    // 0x1805915d6: xor r8, rdx
    r8 = t169;

    // 0x1805915d9: imul r8, rax
    r8 = t170;

    // 0x1805915dd: xor r8, rsi
    r8 = t171;

    // 0x1805915ea: xor rcx, r8
    rcx = t172;

    // 0x1805915ed: imul rdi, r12
    rdi = t173;

    // 0x1805915f1: mov r14, qword ptr [rbp - 0x48]
    r14 = v3949;

    // 0x1805915fb: lea rax, [rbx + rdi]
    rax = t174;

    // 0x1805915ff: add rax, r9
    rax = t175;

    // 0x18059160c: sub rdx, rax
    rdx = t176;

    // 0x180591617: imul rdx, r8
    rdx = v5855;

    // 0x18059161b: or rcx, r15
    rcx = t177;

    // 0x180591628: mov rcx, qword ptr [rcx + r10]
    rcx = v4979;

    // 0x180591635: sete cl
    rcx = t178;

    // 0x180591638: and ecx, r14d
    rcx = t179;

    // 0x18059163b: mov r8, rcx
    r8 = v5907;

    // 0x180591648: xor r11, r14
    r11 = t180;

    // 0x18059164b: imul r11, r14
    r11 = t181;

    // 0x18059164f: mov rcx, r11
    rcx = v5925;

    // 0x180591652: shr rcx, 0x3c
    rcx = t182;

    // 0x180591656: mov r10, r11
    r10 = v5925;

    // 0x180591659: shr r10, 0x20
    r10 = t183;

    // 0x18059165d: shr r10, cl
    r10 = t184;

    // 0x180591660: xor r10, r11
    r10 = t185;

    // 0x180591663: imul r10, r14
    r10 = t186;

    // 0x180591667: xor r10, rsi
    r10 = t187;

    // 0x180591671: mov rcx, r10
    rcx = v5965;

    // 0x180591674: sub rcx, r9
    rcx = t188;

    // 0x180591677: sub rcx, rbx
    rcx = t189;

    // 0x18059167a: sub rcx, rdi
    rcx = t190;

    // 0x18059167d: sub rcx, rdx
    rcx = t191;

    // 0x18059168a: add rsi, rcx
    rsi = t192;

    // 0x18059168d: add rax, qword ptr [rbp - 0x88]
    rax = t193;

    // 0x180591694: add rax, rdx
    rax = t194;

    // 0x1805916a1: add rcx, rax
    rcx = t195;

    // 0x1805916a4: mov r10, r8
    r10 = v5914;

    // 0x1805916ab: imul rsi, r8
    rsi = t196;

    // 0x1805916af: add rcx, rsi
    rcx = t197;

    // 0x1805916b2: mov rbx, rcx
    rbx = v6070;

    // 0x1805916b9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3441;

    // 0x1805916c0: mov rsi, r14
    rsi = v6091;

    // 0x1805916c3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4911;

    // 0x1805916c7: sub rsi, rcx
    rsi = t198;

    // 0x1805916ca: mov rax, qword ptr [rbp - 0x10]
    rax = v5050;

    // 0x1805916ce: or rax, qword ptr [rbp - 0x58]
    rax = t199;

    // 0x1805916d6: imul rsi, rax
    rsi = t200;

    // 0x1805916da: add rsi, rcx
    rsi = t201;

    // 0x1805916e7: imul rdi, r14
    rdi = t202;

    // 0x1805916eb: mov r8, r12
    r8 = v5476;

    // 0x1805916f5: mov rax, r12
    rax = v5476;

    // 0x1805916f8: or rax, qword ptr [rbp - 0x30]
    rax = t203;

    // 0x180591700: sub rdi, rsi
    rdi = t204;

    // 0x180591703: imul rdi, rax
    rdi = t205;

    // 0x180591707: mov rax, r13
    rax = v3939;

    // 0x180591712: mov r12, r14
    r12 = v6091;

    // 0x180591715: shr r12, cl
    r12 = t206;

    // 0x180591718: mov r9, r12
    r9 = v6209;

    // 0x18059171b: sub r9, rsi
    r9 = t207;

    // 0x18059171e: add rsi, rdi
    rsi = t208;

    // 0x180591721: sub r9, rdi
    r9 = t209;

    // 0x180591724: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2673;

    // 0x18059172b: mov rcx, r10
    rcx = v6053;

    // 0x18059172e: mov r10, qword ptr [rbp - 0x28]
    r10 = v5863;

    // 0x180591732: or rcx, r10
    rcx = t210;

    // 0x18059173c: imul r9, rcx
    r9 = t211;

    // 0x180591740: add r9, rsi
    r9 = t212;

    // 0x18059174b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3638;

    // 0x180591752: lea esi, [rcx + 0x18]
    rsi = t213;

    // 0x18059175a: and esi, ecx
    rsi = t214;

    // 0x180591761: setb dil
    rdi = t215;

    // 0x180591765: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3640;

    // 0x18059176c: add ecx, edi
    rcx = t216;

    // 0x18059176e: mov r9, rcx
    r9 = v6335;

    // 0x180591771: shl r9, 0x15
    r9 = t217;

    // 0x180591775: or rsi, r9
    rsi = t218;

    // 0x180591781: sete r9b
    r9 = t219;

    // 0x180591785: and r9d, edi
    r9 = t220;

    // 0x180591788: add r9d, dword ptr [rbp - 0xe8]
    r9 = t221;

    // 0x180591799: and rsi, r11
    rsi = t222;

    // 0x18059179c: or ecx, r9d
    rcx = t223;

    // 0x18059179f: shl r9, 0x2a
    r9 = t224;

    // 0x1805917a3: or rsi, r9
    rsi = t225;

    // 0x1805917ac: sete bl
    rbx = t226;

    // 0x1805917af: and dil, bl
    rdi = t227;

    // 0x1805917b2: xor dil, byte ptr [rbp - 0xc8]
    rdi = t228;

    // 0x1805917b9: movzx edi, dil
    rdi = t229;

    // 0x1805917bd: shl rdi, 0x3f
    rdi = t230;

    // 0x1805917c1: btr rsi, 0x3f
    rsi = t231;

    // 0x1805917c6: or rsi, rdi
    rsi = t232;

    // 0x1805917cb: mov r11, rax
    r11 = v6188;

    // 0x1805917d3: mov edi, r14d
    rdi = t233;

    // 0x1805917dc: mov r14, r8
    r14 = v6143;

    // 0x1805917df: or r14, rbx
    r14 = v6492;

    // 0x1805917e2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3454;

    // 0x1805917e9: sub rcx, rsi
    rcx = t234;

    // 0x1805917ec: imul rcx, r14
    rcx = t235;

    // 0x1805917f6: mov r15, rdi
    r15 = v6481;

    // 0x1805917f9: or r15, r9
    r15 = t236;

    // 0x1805917fc: add r9, rdi
    r9 = t237;

    // 0x1805917ff: neg r15
    r15 = t238;

    // 0x180591802: add r15, rdi
    r15 = t239;

    // 0x180591805: add r15, 0x1ff
    r15 = t240;

    // 0x180591811: seta al
    rax = t241;

    // 0x180591817: sbb eax, 0
    rax = t242;

    // 0x180591824: and rdi, r15
    rdi = t243;

    // 0x180591827: shl rax, 0x29
    rax = t244;

    // 0x18059182b: or rdi, rax
    rdi = t245;

    // 0x18059182e: sub rdi, rsi
    rdi = t246;

    // 0x180591831: sub rdi, rcx
    rdi = t247;

    // 0x180591834: mov r8, qword ptr [rbp - 0x90]
    r8 = v6248;

    // 0x18059183b: imul rdi, r8
    rdi = t248;

    // 0x18059183f: add rdi, rcx
    rdi = t249;

    // 0x180591842: add rdi, rsi
    rdi = t250;

    // 0x180591853: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3319;

    // 0x18059185a: add rdi, rsi
    rdi = t251;

    // 0x18059185d: mov r15, qword ptr [rbp - 0x68]
    r15 = v3480;

    // 0x180591861: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5889;

    // 0x180591865: sub r15, rdx
    r15 = t252;

    // 0x180591868: imul r15, r14
    r15 = t253;

    // 0x18059186c: imul r14, rdi
    r14 = t254;

    // 0x180591870: mov r9, qword ptr [rbp - 0x120]
    r9 = v3298;

    // 0x180591877: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3495;

    // 0x18059187b: add r9, rcx
    r9 = t255;

    // 0x18059187e: sub r9, r14
    r9 = t256;

    // 0x180591881: add r9, rsi
    r9 = t257;

    // 0x180591884: mov rax, qword ptr [rbp - 0x128]
    rax = v3278;

    // 0x18059188f: sub rdi, r14
    rdi = t258;

    // 0x180591892: add rax, r14
    rax = t259;

    // 0x180591895: imul r9, r10
    r9 = v6716;

    // 0x180591899: sub rdi, r9
    rdi = t260;

    // 0x18059189c: add rax, r9
    rax = t261;

    // 0x18059189f: mov rsi, rax
    rsi = v6762;

    // 0x1805918ac: add rax, rsi
    rax = t262;

    // 0x1805918af: imul rdi, qword ptr [rbp - 0x20]
    rdi = t263;

    // 0x1805918b4: add rax, rdi
    rax = t264;

    // 0x1805918cb: sub rax, r15
    rax = t265;

    // 0x1805918d8: add rsi, rax
    rsi = t266;

    // 0x1805918db: add r15, rdx
    r15 = t267;

    // 0x1805918de: imul rsi, r8
    rsi = t268;

    // 0x1805918e2: mov r10, r8
    r10 = v6631;

    // 0x1805918e5: add rsi, r15
    rsi = t269;

    // 0x1805918ef: mov rdx, r13
    rdx = v6242;

    // 0x1805918f2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4979;

    // 0x1805918f9: sub rcx, r8
    rcx = t270;

    // 0x1805918fc: mov rax, rcx
    rax = v6877;

    // 0x180591910: mov r9, qword ptr [rbp - 8]
    r9 = v6107;

    // 0x180591914: imul rcx, r9
    rcx = t271;

    // 0x180591926: add r13, rcx
    r13 = t272;

    // 0x180591929: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5355;

    // 0x18059192d: imul r13, rdi
    r13 = v6916;

    // 0x180591935: or rdi, qword ptr [rbp - 0x10]
    rdi = t273;

    // 0x180591939: mov r15, r10
    r15 = v6852;

    // 0x18059193c: or rdi, r10
    rdi = t274;

    // 0x18059193f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5476;

    // 0x180591946: or rdi, rsi
    rdi = t275;

    // 0x180591949: imul rax, rdi
    rax = t276;

    // 0x18059194d: add rax, r8
    rax = t277;

    // 0x180591957: mov rax, qword ptr [rbp - 0x138]
    rax = v3508;

    // 0x18059195e: sub r12, rax
    r12 = t278;

    // 0x180591961: imul r12, r10
    r12 = t279;

    // 0x180591965: add r12, rax
    r12 = t280;

    // 0x18059196f: mov r12, rdx
    r12 = v6873;

    // 0x18059197c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3521;

    // 0x180591983: imul rax, rdx
    rax = t281;

    // 0x180591987: mov r14, qword ptr [rbp - 0x130]
    r14 = v3842;

    // 0x18059198e: sub rdx, r14
    rdx = t282;

    // 0x180591991: imul r9, rdx
    r9 = t283;

    // 0x180591995: sub rax, r14
    rax = t284;

    // 0x180591998: add r14, r9
    r14 = t285;

    // 0x18059199b: sub rax, r9
    rax = t286;

    // 0x18059199e: sub rdx, r9
    rdx = t287;

    // 0x1805919a1: mov r11, qword ptr [rbp - 0x40]
    r11 = v6158;

    // 0x1805919a5: imul rax, r11
    rax = t288;

    // 0x1805919a9: add r14, rax
    r14 = t289;

    // 0x1805919ac: sub rdx, rax
    rdx = t290;

    // 0x1805919af: imul rdx, r10
    rdx = t291;

    // 0x1805919b3: add rdx, r14
    rdx = t292;

    // 0x1805919be: mov rax, qword ptr [rbp - 0x148]
    rax = v3534;

    // 0x1805919c5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4945;

    // 0x1805919cf: imul rax, rdi
    rax = t293;

    // 0x1805919d3: add rax, rcx
    rax = t294;

    // 0x1805919de: mov rax, qword ptr [rbp - 0x150]
    rax = v3547;

    // 0x1805919e5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4928;

    // 0x1805919ec: sub rax, rcx
    rax = t295;

    // 0x1805919ef: imul rax, rdi
    rax = t296;

    // 0x1805919f3: add rax, rcx
    rax = t297;

    // 0x1805919fe: mov rax, qword ptr [rbp - 0x158]
    rax = v3560;

    // 0x180591a05: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4962;

    // 0x180591a0c: sub rax, rcx
    rax = t298;

    // 0x180591a0f: imul rax, rdi
    rax = t299;

    // 0x180591a13: add rax, rcx
    rax = t300;

    // 0x180591a1e: mov rax, qword ptr [rbp - 0x160]
    rax = v3573;

    // 0x180591a28: or rbx, r10
    rbx = v6852;

    // 0x180591a2b: or rbx, rsi
    rbx = t301;

    // 0x180591a2e: mov r14, rsi
    r14 = v6953;

    // 0x180591a31: imul rbx, rax
    rbx = t302;

    // 0x180591a35: add rbx, r8
    rbx = t303;

    // 0x180591a4a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2792;

    // 0x180591a51: mov r10, qword ptr [rbp - 0x18]
    r10 = v5889;

    // 0x180591a65: mov r8, qword ptr [rbp - 8]
    r8 = v6107;

    // 0x180591a69: imul rdx, r8
    rdx = t304;

    // 0x180591a77: imul rax, r8
    rax = t305;

    // 0x180591a7b: mov r9, qword ptr [rbp - 0x80]
    r9 = v3586;

    // 0x180591a7f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4259;

    // 0x180591a86: sub r9, rdi
    r9 = t306;

    // 0x180591a89: imul r8, r9
    r8 = t307;

    // 0x180591a8d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5260;

    // 0x180591a94: sub rcx, rdi
    rcx = t308;

    // 0x180591a97: sub rcx, r8
    rcx = t309;

    // 0x180591a9a: imul rcx, r11
    rcx = t310;

    // 0x180591a9e: add rdi, r8
    rdi = t311;

    // 0x180591aa1: sub r9, r8
    r9 = t312;

    // 0x180591aa4: add rdi, rcx
    rdi = t313;

    // 0x180591aa7: sub r9, rcx
    r9 = t314;

    // 0x180591aaa: imul r9, r15
    r9 = t315;

    // 0x180591aae: add r9, rdi
    r9 = t316;

    // 0x180591ab9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3428;

    // 0x180591ac0: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5965;

    // 0x180591ac7: add rsi, rdi
    rsi = t317;

    // 0x180591aca: sub rsi, r10
    rsi = t318;

    // 0x180591acd: lea rcx, [rdx + r10]
    rcx = t319;

    // 0x180591ad1: sub rsi, rdx
    rsi = t320;

    // 0x180591ade: add rdx, rsi
    rdx = t321;

    // 0x180591ae1: mov r10, qword ptr [rbp - 0x20]
    r10 = v5914;

    // 0x180591ae5: imul rdx, r10
    rdx = t322;

    // 0x180591ae9: add rdx, rcx
    rdx = t323;

    // 0x180591b01: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3467;

    // 0x180591b28: imul r8, qword ptr [rbp - 0x58]
    r8 = v7513;

    // 0x180591b2d: add rdi, qword ptr [rbp - 0x50]
    rdi = t324;

    // 0x180591b31: sub rdi, r8
    rdi = t325;

    // 0x180591b3e: add r9, rdi
    r9 = t326;

    // 0x180591b41: imul r9, qword ptr [rbp - 0x10]
    r9 = t327;

    // 0x180591b56: add rcx, r9
    rcx = t328;

    // 0x180591b61: add rdx, qword ptr [rbp - 0x100]
    rdx = v7495;

    // 0x180591b70: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6899;

    // 0x180591b74: sub rdi, r13
    rdi = t329;

    // 0x180591b81: add rcx, rdi
    rcx = t330;

    // 0x180591b84: imul rcx, r14
    rcx = t331;

    // 0x180591b88: sub rdi, rcx
    rdi = t332;

    // 0x180591b95: add rdx, rdi
    rdx = t333;

    // 0x180591b98: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7645;

    // 0x180591b9d: sub rdi, rdx
    rdi = t334;

    // 0x180591ba0: mov r8, rdi
    r8 = v7657;

    // 0x180591bad: add rdi, r8
    rdi = t335;

    // 0x180591bb0: imul rdi, r10
    rdi = t336;

    // 0x180591bb4: add rax, rsi
    rax = t337;

    // 0x180591bb7: add rax, r13
    rax = t338;

    // 0x180591bba: add rax, rcx
    rax = t339;

    // 0x180591bbd: add rax, rdx
    rax = t340;

    // 0x180591bc0: add rax, rdi
    rax = t341;

    // 0x180591bcd: add rcx, rax
    rcx = t342;

    // 0x180591bd0: add rcx, qword ptr [rbp - 0x48]
    rcx = t343;

    // 0x180591bdb: pop rbp
    rbp = v2057;

    // 0x1803e13ca: mov rsp, r12
    rsp = v7018;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6270;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6645;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6786;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6854;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6966;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6999;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7100;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7135;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7170;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7205;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7254;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7390;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v7793;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7779;

    // 0x180185f57: mov r15, rcx
    r15 = v7779;

    // 0x180185f5a: imul r15, r14
    r15 = t344;

    // 0x180185f5e: mov r13, r15
    r13 = v7943;

    // 0x180185f61: shr r13, 0x20
    r13 = t345;

    // 0x180185f65: mov rbx, r15
    rbx = v7943;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t346;

    // 0x180185f6c: mov r12, r13
    r12 = v7949;

    // 0x180185f6f: mov ecx, ebx
    rcx = t347;

    // 0x180185f71: shr r12, cl
    r12 = t348;

    // 0x180185f74: xor r12, r15
    r12 = t349;

    // 0x180185f77: imul r12, r14
    r12 = t350;

    // 0x180185f7b: xor r12, rdi
    r12 = t351;

    // 0x180185f7e: shl rsi, 9
    rsi = t352;

    // 0x180185f82: or rsi, r8
    rsi = t353;

    // 0x180185f97: mov ecx, ebx
    rcx = t354;

    // 0x180185f99: shr r13, cl
    r13 = t355;

    // 0x180185f9c: xor r15, r13
    r15 = t356;

    // 0x180185f9f: imul r15, r14
    r15 = t357;

    // 0x180185fa3: xor r15, rdi
    r15 = t358;

    // 0x180185fb0: imul rax, r12
    rax = t359;

    // 0x180185fbb: neg rax
    rax = t360;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t361;

    // 0x180185fd7: neg rax
    rax = t362;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t363;

    // 0x180185ff3: neg rax
    rax = t364;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t365;

    // 0x18018600f: neg rax
    rax = t366;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t367;

    // 0x18018602e: xor r8, rdi
    r8 = t368;

    // 0x180186031: xor r8, rax
    r8 = t369;

    // 0x18018603e: imul rax, r12
    rax = t370;

    // 0x180186049: sub r9, rax
    r9 = t371;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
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
    *(uint8_t*)0x7fff001fee7f = t379;
    *(uint8_t*)0x7fff001fee7e = t380;
    *(uint8_t*)0x7fff001fee7d = t381;
    *(uint8_t*)0x7fff001fee7c = t382;
    *(uint8_t*)0x7fff001fee7b = t383;
    *(uint8_t*)0x7fff001fee7a = t384;
    *(uint8_t*)0x7fff001fee79 = t385;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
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
    *(uint8_t*)0x7fff001feebf = t393;
    *(uint8_t*)0x7fff001feebe = t394;
    *(uint8_t*)0x7fff001feebd = t395;
    *(uint8_t*)0x7fff001feebc = t396;
    *(uint8_t*)0x7fff001feebb = t397;
    *(uint8_t*)0x7fff001feeba = t398;
    *(uint8_t*)0x7fff001feeb9 = t399;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t400;
    *(uint8_t*)0x7fff001feec6 = t401;
    *(uint8_t*)0x7fff001feec5 = t402;
    *(uint8_t*)0x7fff001feec4 = t403;
    *(uint8_t*)0x7fff001feec3 = t404;
    *(uint8_t*)0x7fff001feec2 = t405;
    *(uint8_t*)0x7fff001feec1 = t406;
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
    *(uint8_t*)0x7fff001feee7 = t407;
    *(uint8_t*)0x7fff001feee6 = t408;
    *(uint8_t*)0x7fff001feee5 = t409;
    *(uint8_t*)0x7fff001feee4 = t410;
    *(uint8_t*)0x7fff001feee3 = t411;
    *(uint8_t*)0x7fff001feee2 = t412;
    *(uint8_t*)0x7fff001feee1 = t413;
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
    *(uint8_t*)0x7fff001feeff = t414;
    *(uint8_t*)0x7fff001feefe = t415;
    *(uint8_t*)0x7fff001feefd = t416;
    *(uint8_t*)0x7fff001feefc = t417;
    *(uint8_t*)0x7fff001feefb = t418;
    *(uint8_t*)0x7fff001feefa = t419;
    *(uint8_t*)0x7fff001feef9 = t420;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t421;
    *(uint8_t*)0x7fff001fef0e = t422;
    *(uint8_t*)0x7fff001fef0d = t423;
    *(uint8_t*)0x7fff001fef0c = t424;
    *(uint8_t*)0x7fff001fef0b = t425;
    *(uint8_t*)0x7fff001fef0a = t426;
    *(uint8_t*)0x7fff001fef09 = t427;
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
    *(uint8_t*)0x7fff001fef37 = t428;
    *(uint8_t*)0x7fff001fef36 = t429;
    *(uint8_t*)0x7fff001fef35 = t430;
    *(uint8_t*)0x7fff001fef34 = t431;
    *(uint8_t*)0x7fff001fef33 = t432;
    *(uint8_t*)0x7fff001fef32 = t433;
    *(uint8_t*)0x7fff001fef31 = t434;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t435;
    *(uint8_t*)0x7fff001fef66 = t436;
    *(uint8_t*)0x7fff001fef65 = t437;
    *(uint8_t*)0x7fff001fef64 = t438;
    *(uint8_t*)0x7fff001fef63 = t439;
    *(uint8_t*)0x7fff001fef62 = t440;
    *(uint8_t*)0x7fff001fef61 = t441;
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
    *(uint8_t*)0x7fff001fef7f = t442;
    *(uint8_t*)0x7fff001fef7e = t443;
    *(uint8_t*)0x7fff001fef7d = t444;
    *(uint8_t*)0x7fff001fef7c = t445;
    *(uint8_t*)0x7fff001fef7b = t446;
    *(uint8_t*)0x7fff001fef7a = t447;
    *(uint8_t*)0x7fff001fef79 = t448;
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
    *(uint8_t*)0x7fff001fefbf = t449;
    *(uint8_t*)0x7fff001fefbe = t450;
    *(uint8_t*)0x7fff001fefbd = t451;
    *(uint8_t*)0x7fff001fefbc = t452;
    *(uint8_t*)0x7fff001fefbb = t453;
    *(uint8_t*)0x7fff001fefba = t454;
    *(uint8_t*)0x7fff001fefb9 = t455;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fd16c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bf3916: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bf3927: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180590bb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180590be1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x74beb699b89ac712;

    // 0x180590c13: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2822;

    // 0x180590cb2: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3043;

    // 0x180590ce0: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3103;

    // 0x180590d0e: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3163;

    // 0x180590d36: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x180590d40: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3234;

    // 0x180590d57: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xfa;
    *(uint8_t*)0x7fff001fedd6 = 0x84;
    *(uint8_t*)0x7fff001fedd5 = 0x85;
    *(uint8_t*)0x7fff001fedd4 = 0x97;
    *(uint8_t*)0x7fff001fedd3 = 0x33;
    *(uint8_t*)0x7fff001fedd2 = 0x84;
    *(uint8_t*)0x7fff001fedd1 = 0x88;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180590d5e: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x64;
    *(uint8_t*)0x7fff001fed0e = 0xa0;
    *(uint8_t*)0x7fff001fed0d = 0x27;
    *(uint8_t*)0x7fff001fed0c = 0x50;
    *(uint8_t*)0x7fff001fed0b = 0x70;
    *(uint8_t*)0x7fff001fed0a = 0x60;
    *(uint8_t*)0x7fff001fed09 = 0x71;
    *(uint64_t*)0x7fff001fed08 = v3278;

    // 0x180590d6b: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x9b;
    *(uint8_t*)0x7fff001fed16 = 0x5f;
    *(uint8_t*)0x7fff001fed15 = 0x58;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0x8f;
    *(uint8_t*)0x7fff001fed12 = 0x7f;
    *(uint8_t*)0x7fff001fed11 = 0x9e;
    *(uint64_t*)0x7fff001fed10 = v3298;

    // 0x180590d7a: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t456;
    *(uint8_t*)0x7fff001fed26 = t457;
    *(uint8_t*)0x7fff001fed25 = t458;
    *(uint8_t*)0x7fff001fed24 = t459;
    *(uint8_t*)0x7fff001fed23 = t460;
    *(uint8_t*)0x7fff001fed22 = t461;
    *(uint8_t*)0x7fff001fed21 = t462;
    *(uint64_t*)0x7fff001fed20 = v3319;

    // 0x180590db2: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x3e7617928205444d;

    // 0x180590dc5: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x3e7617928205444e;

    // 0x180590dcb: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3404;

    // 0x180590dcf: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x180590dda: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x44;
    *(uint8_t*)0x7fff001fedae = 0xac;
    *(uint8_t*)0x7fff001fedad = 0xde;
    *(uint8_t*)0x7fff001fedac = 0x5e;
    *(uint8_t*)0x7fff001fedab = 0x41;
    *(uint8_t*)0x7fff001fedaa = 0xa7;
    *(uint8_t*)0x7fff001feda9 = 0x8e;
    *(uint64_t*)0x7fff001feda8 = v3428;

    // 0x180590de6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t463;
    *(uint8_t*)0x7fff001fed76 = t464;
    *(uint8_t*)0x7fff001fed75 = t465;
    *(uint8_t*)0x7fff001fed74 = t466;
    *(uint8_t*)0x7fff001fed73 = t467;
    *(uint8_t*)0x7fff001fed72 = t468;
    *(uint8_t*)0x7fff001fed71 = t469;
    *(uint64_t*)0x7fff001fed70 = v3441;

    // 0x180590df2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t470;
    *(uint8_t*)0x7fff001fed2e = t471;
    *(uint8_t*)0x7fff001fed2d = t472;
    *(uint8_t*)0x7fff001fed2c = t473;
    *(uint8_t*)0x7fff001fed2b = t474;
    *(uint8_t*)0x7fff001fed2a = t475;
    *(uint8_t*)0x7fff001fed29 = t476;
    *(uint64_t*)0x7fff001fed28 = v3454;

    // 0x180590dfe: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3467;

    // 0x180590e0d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t477;
    *(uint8_t*)0x7fff001fedce = t478;
    *(uint8_t*)0x7fff001fedcd = t479;
    *(uint8_t*)0x7fff001fedcc = t480;
    *(uint8_t*)0x7fff001fedcb = t481;
    *(uint8_t*)0x7fff001fedca = t482;
    *(uint8_t*)0x7fff001fedc9 = t483;
    *(uint64_t*)0x7fff001fedc8 = v3480;

    // 0x180590e21: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t484;
    *(uint8_t*)0x7fff001fedc6 = t485;
    *(uint8_t*)0x7fff001fedc5 = t486;
    *(uint8_t*)0x7fff001fedc4 = t487;
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint64_t*)0x7fff001fedc0 = v3495;

    // 0x180590e2d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t491;
    *(uint8_t*)0x7fff001fecfe = t492;
    *(uint8_t*)0x7fff001fecfd = t493;
    *(uint8_t*)0x7fff001fecfc = t494;
    *(uint8_t*)0x7fff001fecfb = t495;
    *(uint8_t*)0x7fff001fecfa = t496;
    *(uint8_t*)0x7fff001fecf9 = t497;
    *(uint64_t*)0x7fff001fecf8 = v3508;

    // 0x180590e3c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t498;
    *(uint8_t*)0x7fff001fecf6 = t499;
    *(uint8_t*)0x7fff001fecf5 = t500;
    *(uint8_t*)0x7fff001fecf4 = t501;
    *(uint8_t*)0x7fff001fecf3 = t502;
    *(uint8_t*)0x7fff001fecf2 = t503;
    *(uint8_t*)0x7fff001fecf1 = t504;
    *(uint64_t*)0x7fff001fecf0 = v3521;

    // 0x180590e4b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3534;

    // 0x180590e5a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t505;
    *(uint8_t*)0x7fff001fece6 = t506;
    *(uint8_t*)0x7fff001fece5 = t507;
    *(uint8_t*)0x7fff001fece4 = t508;
    *(uint8_t*)0x7fff001fece3 = t509;
    *(uint8_t*)0x7fff001fece2 = t510;
    *(uint8_t*)0x7fff001fece1 = t511;
    *(uint64_t*)0x7fff001fece0 = v3547;

    // 0x180590e69: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t512;
    *(uint8_t*)0x7fff001fecde = t513;
    *(uint8_t*)0x7fff001fecdd = t514;
    *(uint8_t*)0x7fff001fecdc = t515;
    *(uint8_t*)0x7fff001fecdb = t516;
    *(uint8_t*)0x7fff001fecda = t517;
    *(uint8_t*)0x7fff001fecd9 = t518;
    *(uint64_t*)0x7fff001fecd8 = v3560;

    // 0x180590e78: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3573;

    // 0x180590e87: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t519;
    *(uint8_t*)0x7fff001fedb6 = t520;
    *(uint8_t*)0x7fff001fedb5 = t521;
    *(uint8_t*)0x7fff001fedb4 = t522;
    *(uint8_t*)0x7fff001fedb3 = t523;
    *(uint8_t*)0x7fff001fedb2 = t524;
    *(uint8_t*)0x7fff001fedb1 = t525;
    *(uint64_t*)0x7fff001fedb0 = v3586;

    // 0x180590e95: mov qword ptr [r10 + rsi], r13
    *(uint64_t*)0x7fff001fecc0 = v2896;

    // 0x180590e9f: mov r10d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x180590ea2: and r10d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x180590ea5: lea esi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t528;

    // 0x180590ea8: and esi, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x180590eb5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t530;
    *(uint8_t*)0x7fff001fed46 = t531;
    *(uint8_t*)0x7fff001fed45 = t532;
    *(uint8_t*)0x7fff001fed44 = t533;
    *(uint8_t*)0x7fff001fed43 = t534;
    *(uint8_t*)0x7fff001fed42 = t535;
    *(uint8_t*)0x7fff001fed41 = t536;
    *(uint64_t*)0x7fff001fed40 = v3640;

    // 0x180590ebc: mov edx, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x180590ebe: and edx, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x180590ec1: cmp esi, r10d
    *(bytes<0>*)<sym> = t539;

    // 0x180590ec4: mov r10d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x180590ec7: adc r10d, 0
    *(bytes<0>*)<sym> = t540;

    // 0x180590ed5: and ecx, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x180590ee1: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t542;
    *(uint8_t*)0x7fff001fed7e = t543;
    *(uint8_t*)0x7fff001fed7d = t544;
    *(uint8_t*)0x7fff001fed7c = t545;
    *(uint8_t*)0x7fff001fed7b = t546;
    *(uint8_t*)0x7fff001fed7a = t547;
    *(uint8_t*)0x7fff001fed79 = t548;
    *(uint64_t*)0x7fff001fed78 = v3638;

    // 0x180590eec: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t549;
    *(uint8_t*)0x7fff001fed4e = t550;
    *(uint8_t*)0x7fff001fed4d = t551;
    *(uint8_t*)0x7fff001fed4c = t552;
    *(uint8_t*)0x7fff001fed4b = t553;
    *(uint8_t*)0x7fff001fed4a = t554;
    *(uint8_t*)0x7fff001fed49 = t555;
    *(uint64_t*)0x7fff001fed48 = v3728;

    // 0x180590ef3: mov r10d, r12d
    *(bytes<0>*)<sym> = t556;

    // 0x180590ef6: and r10d, r14d
    *(bytes<0>*)<sym> = t557;

    // 0x180590ef9: cmp ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x180590efb: mov ecx, r12d
    *(bytes<0>*)<sym> = t556;

    // 0x180590efe: adc ecx, 0
    *(bytes<0>*)<sym> = t559;

    // 0x180590f17: and edx, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x180590f24: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t561;
    *(uint8_t*)0x7fff001fed6e = t562;
    *(uint8_t*)0x7fff001fed6d = t563;
    *(uint8_t*)0x7fff001fed6c = t564;
    *(uint8_t*)0x7fff001fed6b = t565;
    *(uint8_t*)0x7fff001fed6a = t566;
    *(uint8_t*)0x7fff001fed69 = t567;
    *(uint64_t*)0x7fff001fed68 = v3812;

    // 0x180590f2b: cmp r10d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x180590f3c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb5;
    *(uint8_t*)0x7fff001fed06 = 0x84;
    *(uint8_t*)0x7fff001fed05 = 0xd5;
    *(uint8_t*)0x7fff001fed04 = 0x60;
    *(uint8_t*)0x7fff001fed03 = 0x3f;
    *(uint8_t*)0x7fff001fed02 = 0xac;
    *(uint8_t*)0x7fff001fed01 = 0xf8;
    *(uint64_t*)0x7fff001fed00 = v3842;

    // 0x180590f62: movzx ecx, cl
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x180590f95: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1a4692b78a811c1c;

    // 0x180590fb6: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t571;
    *(uint8_t*)0x7fff001fee1e = t572;
    *(uint8_t*)0x7fff001fee1d = t573;
    *(uint8_t*)0x7fff001fee1c = t574;
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint64_t*)0x7fff001fee18 = v3997;

    // 0x180590fe0: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3949;

    // 0x18059110a: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xb5;
    *(uint8_t*)0x7fff001fed1e = 0x84;
    *(uint8_t*)0x7fff001fed1d = 0xd5;
    *(uint8_t*)0x7fff001fed1c = 0x60;
    *(uint8_t*)0x7fff001fed1b = 0x3f;
    *(uint8_t*)0x7fff001fed1a = 0xac;
    *(uint8_t*)0x7fff001fed19 = 0xf8;
    *(uint64_t*)0x7fff001fed18 = v4259;

    // 0x180591185: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5c848ec73b98bd94;

    // 0x180591282: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4850;

    // 0x180591290: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4623;

    // 0x1805912b5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4911;

    // 0x1805912cb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xb5;
    *(uint8_t*)0x7fff001fed56 = 0x84;
    *(uint8_t*)0x7fff001fed55 = 0xd5;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0x3f;
    *(uint8_t*)0x7fff001fed52 = 0xac;
    *(uint8_t*)0x7fff001fed51 = 0xf8;
    *(uint64_t*)0x7fff001fed50 = v4928;

    // 0x1805912e4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xb5;
    *(uint8_t*)0x7fff001fed66 = 0x84;
    *(uint8_t*)0x7fff001fed65 = 0xd5;
    *(uint8_t*)0x7fff001fed64 = 0x60;
    *(uint8_t*)0x7fff001fed63 = 0x3f;
    *(uint8_t*)0x7fff001fed62 = 0xac;
    *(uint8_t*)0x7fff001fed61 = 0xf8;
    *(uint64_t*)0x7fff001fed60 = v4945;

    // 0x1805912fd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb5;
    *(uint8_t*)0x7fff001fed5e = 0x84;
    *(uint8_t*)0x7fff001fed5d = 0xd5;
    *(uint8_t*)0x7fff001fed5c = 0x60;
    *(uint8_t*)0x7fff001fed5b = 0x3f;
    *(uint8_t*)0x7fff001fed5a = 0xac;
    *(uint8_t*)0x7fff001fed59 = 0xf8;
    *(uint64_t*)0x7fff001fed58 = v4962;

    // 0x180591316: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xb5;
    *(uint8_t*)0x7fff001fed8e = 0x84;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0x60;
    *(uint8_t*)0x7fff001fed8b = 0x3f;
    *(uint8_t*)0x7fff001fed8a = 0xac;
    *(uint8_t*)0x7fff001fed89 = 0xf8;
    *(uint64_t*)0x7fff001fed88 = v4979;

    // 0x180591353: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fecc7 = 0xb5;
    *(uint8_t*)0x7fff001fecc6 = 0x84;
    *(uint8_t*)0x7fff001fecc5 = 0xd5;
    *(uint8_t*)0x7fff001fecc4 = 0x60;
    *(uint8_t*)0x7fff001fecc3 = 0x3f;
    *(uint8_t*)0x7fff001fecc2 = 0xac;
    *(uint8_t*)0x7fff001fecc1 = 0xf8;
    *(uint64_t*)0x7fff001fecc0 = v4979;

    // 0x180591357: and r9d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x18059135d: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t579;
    *(uint8_t*)0x7fff001fee26 = t580;
    *(uint8_t*)0x7fff001fee25 = t581;
    *(uint8_t*)0x7fff001fee24 = t582;
    *(uint8_t*)0x7fff001fee23 = t583;
    *(uint8_t*)0x7fff001fee22 = t584;
    *(uint8_t*)0x7fff001fee21 = t585;
    *(uint64_t*)0x7fff001fee20 = v5050;

    // 0x18059136b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v5081;

    // 0x180591460: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5355;

    // 0x18059147e: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t593;
    *(uint8_t*)0x7fff001fed86 = t594;
    *(uint8_t*)0x7fff001fed85 = t595;
    *(uint8_t*)0x7fff001fed84 = t596;
    *(uint8_t*)0x7fff001fed83 = t597;
    *(uint8_t*)0x7fff001fed82 = t598;
    *(uint8_t*)0x7fff001fed81 = t599;
    *(uint64_t*)0x7fff001fed80 = v5260;

    // 0x1805914b1: cmp r8, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x1805914be: movzx ecx, dl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x1805914c1: and r12d, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x180591613: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5863;

    // 0x18059162c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xb5;
    *(uint8_t*)0x7fff001fee1e = 0x84;
    *(uint8_t*)0x7fff001fee1d = 0xd5;
    *(uint8_t*)0x7fff001fee1c = 0x60;
    *(uint8_t*)0x7fff001fee1b = 0x3f;
    *(uint8_t*)0x7fff001fee1a = 0xac;
    *(uint8_t*)0x7fff001fee19 = 0xf8;
    *(uint64_t*)0x7fff001fee18 = v5889;

    // 0x180591638: and ecx, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x18059166a: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t605;
    *(uint8_t*)0x7fff001fed96 = t606;
    *(uint8_t*)0x7fff001fed95 = t607;
    *(uint8_t*)0x7fff001fed94 = t608;
    *(uint8_t*)0x7fff001fed93 = t609;
    *(uint8_t*)0x7fff001fed92 = t610;
    *(uint8_t*)0x7fff001fed91 = t611;
    *(uint64_t*)0x7fff001fed90 = v5965;

    // 0x1805916a7: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t612;
    *(uint8_t*)0x7fff001fee16 = t613;
    *(uint8_t*)0x7fff001fee15 = t614;
    *(uint8_t*)0x7fff001fee14 = t615;
    *(uint8_t*)0x7fff001fee13 = t616;
    *(uint8_t*)0x7fff001fee12 = t617;
    *(uint8_t*)0x7fff001fee11 = t618;
    *(uint64_t*)0x7fff001fee10 = v5914;

    // 0x1805916b5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t619;
    *(uint8_t*)0x7fff001fedee = t620;
    *(uint8_t*)0x7fff001feded = t621;
    *(uint8_t*)0x7fff001fedec = t622;
    *(uint8_t*)0x7fff001fedeb = t623;
    *(uint8_t*)0x7fff001fedea = t624;
    *(uint8_t*)0x7fff001fede9 = t625;
    *(uint64_t*)0x7fff001fede8 = v6070;

    // 0x1805916d2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t626;
    *(uint8_t*)0x7fff001fee2e = t627;
    *(uint8_t*)0x7fff001fee2d = t628;
    *(uint8_t*)0x7fff001fee2c = t629;
    *(uint8_t*)0x7fff001fee2b = t630;
    *(uint8_t*)0x7fff001fee2a = t631;
    *(uint8_t*)0x7fff001fee29 = t632;
    *(uint64_t*)0x7fff001fee28 = v6107;

    // 0x1805916ee: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t633;
    *(uint8_t*)0x7fff001fed9e = t634;
    *(uint8_t*)0x7fff001fed9d = t635;
    *(uint8_t*)0x7fff001fed9c = t636;
    *(uint8_t*)0x7fff001fed9b = t637;
    *(uint8_t*)0x7fff001fed9a = t638;
    *(uint8_t*)0x7fff001fed99 = t639;
    *(uint64_t*)0x7fff001fed98 = v5476;

    // 0x1805916fc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t640;
    *(uint8_t*)0x7fff001fedf6 = t641;
    *(uint8_t*)0x7fff001fedf5 = t642;
    *(uint8_t*)0x7fff001fedf4 = t643;
    *(uint8_t*)0x7fff001fedf3 = t644;
    *(uint8_t*)0x7fff001fedf2 = t645;
    *(uint8_t*)0x7fff001fedf1 = t646;
    *(uint64_t*)0x7fff001fedf0 = v6158;

    // 0x180591735: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t647;
    *(uint8_t*)0x7fff001feda6 = t648;
    *(uint8_t*)0x7fff001feda5 = t649;
    *(uint8_t*)0x7fff001feda4 = t650;
    *(uint8_t*)0x7fff001feda3 = t651;
    *(uint8_t*)0x7fff001feda2 = t652;
    *(uint8_t*)0x7fff001feda1 = t653;
    *(uint64_t*)0x7fff001feda0 = v6248;

    // 0x180591743: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v6078;

    // 0x180591747: mov qword ptr [r13 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v6270;

    // 0x180591752: lea esi, [rcx + 0x18]
    *(bytes<0>*)<sym> = t668;

    // 0x18059175a: and esi, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x18059175e: cmp esi, 0x18
    *(bytes<0>*)<sym> = t670;

    // 0x18059176c: add ecx, edi
    *(bytes<0>*)<sym> = t671;

    // 0x18059177b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t672;

    // 0x180591785: and r9d, edi
    *(bytes<0>*)<sym> = t673;

    // 0x180591788: add r9d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t674;

    // 0x18059179c: or ecx, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x1805917a6: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t676;

    // 0x1805917b9: movzx edi, dil
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x1805917d3: mov edi, r14d
    *(bytes<0>*)<sym> = t679;

    // 0x18059180e: cmp rdi, r9
    *(bytes<0>*)<sym> = t680;

    // 0x180591814: cmp r9, r15
    *(bytes<0>*)<sym> = t681;

    // 0x180591817: sbb eax, 0
    *(bytes<0>*)<sym> = t682;

    // 0x180591845: mov qword ptr [r13 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t683;
    *(uint8_t*)0x7fff001fee7e = t684;
    *(uint8_t*)0x7fff001fee7d = t685;
    *(uint8_t*)0x7fff001fee7c = t686;
    *(uint8_t*)0x7fff001fee7b = t687;
    *(uint8_t*)0x7fff001fee7a = t688;
    *(uint8_t*)0x7fff001fee79 = t689;
    *(uint64_t*)0x7fff001fee78 = v6645;

    // 0x1805918b7: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t690;
    *(uint8_t*)0x7fff001feebe = t691;
    *(uint8_t*)0x7fff001feebd = t692;
    *(uint8_t*)0x7fff001feebc = t693;
    *(uint8_t*)0x7fff001feebb = t694;
    *(uint8_t*)0x7fff001feeba = t695;
    *(uint8_t*)0x7fff001feeb9 = t696;
    *(uint64_t*)0x7fff001feeb8 = v6786;

    // 0x1805918e8: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t697;
    *(uint8_t*)0x7fff001feec6 = t698;
    *(uint8_t*)0x7fff001feec5 = t699;
    *(uint8_t*)0x7fff001feec4 = t700;
    *(uint8_t*)0x7fff001feec3 = t701;
    *(uint8_t*)0x7fff001feec2 = t702;
    *(uint8_t*)0x7fff001feec1 = t703;
    *(uint64_t*)0x7fff001feec0 = v6854;

    // 0x180591918: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t704;
    *(uint8_t*)0x7fff001fedfe = t705;
    *(uint8_t*)0x7fff001fedfd = t706;
    *(uint8_t*)0x7fff001fedfc = t707;
    *(uint8_t*)0x7fff001fedfb = t708;
    *(uint8_t*)0x7fff001fedfa = t709;
    *(uint8_t*)0x7fff001fedf9 = t710;
    *(uint64_t*)0x7fff001fedf8 = v6899;

    // 0x180591950: mov qword ptr [rdx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t711;
    *(uint8_t*)0x7fff001feefe = t712;
    *(uint8_t*)0x7fff001feefd = t713;
    *(uint8_t*)0x7fff001feefc = t714;
    *(uint8_t*)0x7fff001feefb = t715;
    *(uint8_t*)0x7fff001feefa = t716;
    *(uint8_t*)0x7fff001feef9 = t717;
    *(uint64_t*)0x7fff001feef8 = v6966;

    // 0x180591968: mov qword ptr [rdx + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t718;
    *(uint8_t*)0x7fff001fef0e = t719;
    *(uint8_t*)0x7fff001fef0d = t720;
    *(uint8_t*)0x7fff001fef0c = t721;
    *(uint8_t*)0x7fff001fef0b = t722;
    *(uint8_t*)0x7fff001fef0a = t723;
    *(uint8_t*)0x7fff001fef09 = t724;
    *(uint64_t*)0x7fff001fef08 = v6999;

    // 0x1805919b6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t725;
    *(uint8_t*)0x7fff001fef36 = t726;
    *(uint8_t*)0x7fff001fef35 = t727;
    *(uint8_t*)0x7fff001fef34 = t728;
    *(uint8_t*)0x7fff001fef33 = t729;
    *(uint8_t*)0x7fff001fef32 = t730;
    *(uint8_t*)0x7fff001fef31 = t731;
    *(uint64_t*)0x7fff001fef30 = v7100;

    // 0x1805919d6: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t732;
    *(uint8_t*)0x7fff001fef3e = t733;
    *(uint8_t*)0x7fff001fef3d = t734;
    *(uint8_t*)0x7fff001fef3c = t735;
    *(uint8_t*)0x7fff001fef3b = t736;
    *(uint8_t*)0x7fff001fef3a = t737;
    *(uint8_t*)0x7fff001fef39 = t738;
    *(uint64_t*)0x7fff001fef38 = v7135;

    // 0x1805919f6: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t739;
    *(uint8_t*)0x7fff001fef66 = t740;
    *(uint8_t*)0x7fff001fef65 = t741;
    *(uint8_t*)0x7fff001fef64 = t742;
    *(uint8_t*)0x7fff001fef63 = t743;
    *(uint8_t*)0x7fff001fef62 = t744;
    *(uint8_t*)0x7fff001fef61 = t745;
    *(uint64_t*)0x7fff001fef60 = v7170;

    // 0x180591a16: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t746;
    *(uint8_t*)0x7fff001fef7e = t747;
    *(uint8_t*)0x7fff001fef7d = t748;
    *(uint8_t*)0x7fff001fef7c = t749;
    *(uint8_t*)0x7fff001fef7b = t750;
    *(uint8_t*)0x7fff001fef7a = t751;
    *(uint8_t*)0x7fff001fef79 = t752;
    *(uint64_t*)0x7fff001fef78 = v7205;

    // 0x180591a38: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v7254;

    // 0x180591ab1: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t760;
    *(uint8_t*)0x7fff001fefbe = t761;
    *(uint8_t*)0x7fff001fefbd = t762;
    *(uint8_t*)0x7fff001fefbc = t763;
    *(uint8_t*)0x7fff001fefbb = t764;
    *(uint8_t*)0x7fff001fefba = t765;
    *(uint8_t*)0x7fff001fefb9 = t766;
    *(uint64_t*)0x7fff001fefb8 = v7390;

    // 0x180591aec: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t767;
    *(uint8_t*)0x7fff001fefde = t768;
    *(uint8_t*)0x7fff001fefdd = t769;
    *(uint8_t*)0x7fff001fefdc = t770;
    *(uint8_t*)0x7fff001fefdb = t771;
    *(uint8_t*)0x7fff001fefda = t772;
    *(uint8_t*)0x7fff001fefd9 = t773;
    *(uint64_t*)0x7fff001fefd8 = v7455;

    // 0x180591b59: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t774;
    *(uint8_t*)0x7fff001fefe6 = t775;
    *(uint8_t*)0x7fff001fefe5 = t776;
    *(uint8_t*)0x7fff001fefe4 = t777;
    *(uint8_t*)0x7fff001fefe3 = t778;
    *(uint8_t*)0x7fff001fefe2 = t779;
    *(uint8_t*)0x7fff001fefe1 = t780;
    *(uint64_t*)0x7fff001fefe0 = v7573;

    // 0x180591b68: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7592;

    // 0x1803e13cd: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1803e13d2;

    // 0x1803e13da: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1803e13df;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t781;
    *(uint8_t*)0x7fff001feff6 = t782;
    *(uint8_t*)0x7fff001feff5 = t783;
    *(uint8_t*)0x7fff001feff4 = t784;
    *(uint8_t*)0x7fff001feff3 = t785;
    *(uint8_t*)0x7fff001feff2 = t786;
    *(uint8_t*)0x7fff001feff1 = t787;
    *(uint64_t*)0x7fff001feff0 = v7787;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t788;
    *(uint8_t*)0x7fff001fefee = t789;
    *(uint8_t*)0x7fff001fefed = t790;
    *(uint8_t*)0x7fff001fefec = t791;
    *(uint8_t*)0x7fff001fefeb = t792;
    *(uint8_t*)0x7fff001fefea = t793;
    *(uint8_t*)0x7fff001fefe9 = t794;
    *(uint64_t*)0x7fff001fefe8 = v7791;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t795;
    *(uint8_t*)0x7fff001fefe6 = t796;
    *(uint8_t*)0x7fff001fefe5 = t797;
    *(uint8_t*)0x7fff001fefe4 = t798;
    *(uint8_t*)0x7fff001fefe3 = t799;
    *(uint8_t*)0x7fff001fefe2 = t800;
    *(uint8_t*)0x7fff001fefe1 = t801;
    *(uint64_t*)0x7fff001fefe0 = v7811;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t802;
    *(uint8_t*)0x7fff001fefde = t803;
    *(uint8_t*)0x7fff001fefdd = t804;
    *(uint8_t*)0x7fff001fefdc = t805;
    *(uint8_t*)0x7fff001fefdb = t806;
    *(uint8_t*)0x7fff001fefda = t807;
    *(uint8_t*)0x7fff001fefd9 = t808;
    *(uint64_t*)0x7fff001fefd8 = v7801;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t809;
    *(uint8_t*)0x7fff001fefd6 = t810;
    *(uint8_t*)0x7fff001fefd5 = t811;
    *(uint8_t*)0x7fff001fefd4 = t812;
    *(uint8_t*)0x7fff001fefd3 = t813;
    *(uint8_t*)0x7fff001fefd2 = t814;
    *(uint8_t*)0x7fff001fefd1 = t815;
    *(uint64_t*)0x7fff001fefd0 = v7807;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t816;
    *(uint8_t*)0x7fff001fefce = t817;
    *(uint8_t*)0x7fff001fefcd = t818;
    *(uint8_t*)0x7fff001fefcc = t819;
    *(uint8_t*)0x7fff001fefcb = t820;
    *(uint8_t*)0x7fff001fefca = t821;
    *(uint8_t*)0x7fff001fefc9 = t822;
    *(uint64_t*)0x7fff001fefc8 = v7765;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t823;
    *(uint8_t*)0x7fff001fefc6 = t824;
    *(uint8_t*)0x7fff001fefc5 = t825;
    *(uint8_t*)0x7fff001fefc4 = t826;
    *(uint8_t*)0x7fff001fefc3 = t827;
    *(uint8_t*)0x7fff001fefc2 = t828;
    *(uint8_t*)0x7fff001fefc1 = t829;
    *(uint64_t*)0x7fff001fefc0 = v7799;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;
```

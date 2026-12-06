# Devirtualized pseudocode — chain driver_1403d8ae9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d8ae9` |
| seed | `0x627524ae8f95089a` |
| insns_emulated | `3412` |
| expected_insns | `980` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590c854` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 931 |
| raw mem_writes | 5796 |
| stmts after lifting | 2071 |
| constant-only writes before fold | 1174 |
| constant-only writes after fold  | 1174 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 591 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590c856
```

## CSE common sub-expressions

```
    t1 = (v4893 ^ v4889)
    t2 = (v4895 * v4889)
    t3 = (v4906 >> 0x3c)
    t4 = (v4915 >> 0x20)
    t5 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
    t6 = (v4924 ^ v4902)
    t7 = (v4941 * v4889)
    t8 = (v4954 ^ v4952)
    t9 = (v4958 * v4952)
   t10 = (v4969 >> 0x3c)
   t11 = (v4978 >> 0x20)
   t12 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t13 = (v4987 ^ v4965)
   t14 = (v4994 * v4952)
   t15 = (v4948 ^ v5001)
   t16 = (v5014 ^ v5012)
   t17 = (v5016 * v5012)
   t18 = (v5027 >> 0x3c)
   t19 = (v5036 >> 0x20)
   t20 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t21 = (v5052 + v5005)
   t22 = (v5045 ^ v5023)
   t23 = (v5062 * v5012)
   t24 = (v5069 ^ v5001)
   t25 = (v5082 ^ v5080)
   t26 = (v5086 * v5080)
   t27 = (v5097 >> 0x3c)
   t28 = (v5106 >> 0x20)
   t29 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t30 = (v5122 ^ v5073)
   t31 = (v5115 ^ v5093)
   t32 = (v5131 * v5080)
   t33 = (v5138 ^ v5001)
   t34 = (v5149 ^ v5142)
   t35 = (v5151 | v5124)
   t36 = concat(0x0, ((v5184 == 1) ? 0x1 : 0x0))
   t37 = (v5190 ^ v5188)
   t38 = (v5192 * v5188)
   t39 = (v5203 >> 0x3c)
   t40 = (v5212 >> 0x20)
   t41 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t42 = (v5221 ^ v5199)
   t43 = (v5241 * v5188)
   t44 = (v5248 ^ v5001)
   t45 = concat(0x0, ((v5274 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5278)
   t47 = (v5279 * v5054)
   t48 = (v5294 ^ v5290)
   t49 = (v5296 * v5290)
   t50 = (v5307 >> 0x3c)
   t51 = (v5316 >> 0x20)
   t52 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t53 = (v5325 ^ v5303)
   t54 = (v5341 ^ v5339)
   t55 = (v5343 * v5339)
   t56 = (v5354 >> 0x3c)
   t57 = (v5363 >> 0x20)
   t58 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
   t59 = (v5332 * v5290)
   t60 = (v5372 ^ v5350)
   t61 = (v5383 * v5339)
   t62 = (v5379 ^ v5390)
   t63 = (v5403 ^ v5401)
   t64 = (v5405 * v5401)
   t65 = (v5416 >> 0x3c)
   t66 = (v5425 >> 0x20)
   t67 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
   t68 = (v5441 ^ v5394)
   t69 = (v5434 ^ v5412)
   t70 = (v5450 * v5401)
   t71 = (v5457 ^ v5390)
   t72 = (v5468 ^ v5461)
   t73 = (v5470 | v5443)
   t74 = (v5486 ^ v5484)
   t75 = (v5488 * v5484)
   t76 = (v5499 >> 0x3c)
   t77 = (v5508 >> 0x20)
   t78 = (v5510 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
   t79 = (v5517 ^ v5495)
   t80 = (v5524 * v5484)
   t81 = (v5531 ^ v5390)
   t82 = (v5542 ^ v5535)
   t83 = (v5573 - v5286)
   t84 = (v5544 | v5477)
   t85 = concat(0x0, ((v5592 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5598)
   t87 = (v5621 ^ v5619)
   t88 = (v5623 * v5619)
   t89 = (v5634 >> 0x3c)
   t90 = (v5643 >> 0x20)
   t91 = (v5645 >> (zext<64>(extract<7:0>(v5636)) & 0x3f))
   t92 = (v5652 ^ v5630)
   t93 = (v5659 * v5619)
   t94 = (v5666 ^ v5390)
   t95 = (v5583 + v5286)
   t96 = (v5670 - v5677)
   t97 = (v5697 ^ v5693)
   t98 = (v5699 * v5693)
   t99 = (v5710 >> 0x3c)
  t100 = (v5719 >> 0x20)
  t101 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
  t102 = (v5735 + v5685)
  t103 = (v5728 ^ v5706)
  t104 = (v5745 * v5693)
  t105 = (v5758 ^ v5756)
  t106 = (v5760 * v5756)
  t107 = (v5771 >> 0x3c)
  t108 = (v5780 >> 0x20)
  t109 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
  t110 = (v5789 ^ v5767)
  t111 = (v5796 * v5756)
  t112 = (v5737 * v5606)
  t113 = (v5752 ^ v5803)
  t114 = (v5818 ^ v5811)
  t115 = concat(0x0, ((v5832 == 1) ? 0x1 : 0x0))
  t116 = (v5849 ^ v5847)
  t117 = (v5851 * v5847)
  t118 = (v5862 >> 0x3c)
  t119 = (v5871 >> 0x20)
  t120 = (v5873 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
  t121 = (v5880 ^ v5858)
  t122 = (v5887 * v5847)
  t123 = (v5894 ^ v5803)
  t124 = (v5905 ^ v5898)
  t125 = (v5916 ^ v5914)
  t126 = (v5918 * v5914)
  t127 = (v5929 >> 0x3c)
  t128 = (v5925 >> 0x20)
  t129 = (v5940 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
  t130 = (v5947 ^ v5931)
  t131 = (v5954 * v5914)
  t132 = (v5961 ^ v5803)
  t133 = (v5972 ^ v5965)
  t134 = (v5974 | v5907)
  t135 = (v5827 | v5981)
  t136 = concat(0x0, ((v6011 == 0) ? 0x1 : 0x0))
  t137 = (v5807 + v5677)
  t138 = (v6123 - v6015)
  t139 = (v6116 - v6015)
  t140 = (v6157 ^ v6153)
  t141 = (v6159 * v6153)
  t142 = (v6170 >> 0x3c)
  t143 = (v6179 >> 0x20)
  t144 = (v6181 >> (zext<64>(extract<7:0>(v6172)) & 0x3f))
  t145 = (v6195 + v6145)
  t146 = (v6188 ^ v6166)
  t147 = (v6205 * v6153)
  t148 = (v6218 ^ v6216)
  t149 = (v6220 * v6216)
  t150 = (v6231 >> 0x3c)
  t151 = (v6240 >> 0x20)
  t152 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t153 = (v6249 ^ v6227)
  t154 = (v6256 * v6216)
  t155 = (v6263 ^ v6212)
  t156 = (v6274 ^ v6267)
  t157 = (v6285 ^ v6283)
  t158 = (v6287 * v6283)
  t159 = (v6298 >> 0x3c)
  t160 = (v6307 >> 0x20)
  t161 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
  t162 = (v6316 ^ v6294)
  t163 = (v6323 * v6283)
  t164 = (v6330 ^ v6212)
  t165 = (v6341 ^ v6334)
  t166 = (v6377 - v6369)
  t167 = (v6343 | v6276)
  t168 = concat(0x92bbb0abc2ae35, ((v6409 == 1) ? 0x1 : 0x0))
  t169 = (v6415 ^ v6413)
  t170 = (v6417 * v6413)
  t171 = (v6428 >> 0x3c)
  t172 = (v6437 >> 0x20)
  t173 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
  t174 = (v6446 ^ v6424)
  t175 = (v6460 * v6413)
  t176 = (v6467 ^ v6212)
  t177 = concat(0x0, ((v6493 == 1) ? 0x1 : 0x0))
  t178 = (v6499 ^ v6497)
  t179 = (v6501 * v6497)
  t180 = (v6512 >> 0x3c)
  t181 = (v6521 >> 0x20)
  t182 = (v6523 >> (zext<64>(extract<7:0>(v6514)) & 0x3f))
  t183 = (v6530 ^ v6508)
  t184 = (v6546 * v6497)
  t185 = (v6553 ^ v6212)
  t186 = (v6564 - v6015)
  t187 = (v6598 + v6590)
  t188 = (v6369 + v2805)
  t189 = (v6624 + v6616)
  t190 = (v6659 & v6661)
  t191 = (v6663 + v6663)
  t192 = (v6678 + v6661)
  t193 = (v6680 - v6670)
  t194 = (v6703 - v6705)
  t195 = (v6737 * v6707)
  t196 = (v6682 & v6748)
  t197 = (v6757 >> 0x26)
  t198 = (v6661 >> 0x25)
  t199 = zext<?>(v6773)
  t200 = zext<?>(v6789)
  t201 = (v6684 & v6748)
  t202 = zext<?>(v6813)
  t203 = zext<?>(v6822)
  t204 = (v6823 << 0x26)
  t205 = (v6798 - v6705)
  t206 = (v6838 + v6831)
  t207 = (v6846 - v6744)
  t208 = (v6707 - v6744)
  t209 = (v6744 + v6705)
  t210 = (v6960 | v5555)
  t211 = (v6980 - v6982)
  t212 = (v6992 * v6984)
  t213 = (v7014 - v6999)
  t214 = (v7032 + v7024)
  t215 = (v6999 + v7022)
  t216 = (v6984 - v6999)
  t217 = concat(0x0, ((v7143 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7149)
  t219 = (v7150 | v7157)
  t220 = (v7171 * v7107)
  t221 = (v7184 + v7178)
  t222 = (v6726 * v7215)
  t223 = (v7213 + v7223)
  t224 = (v7237 - v7227)
  t225 = (v7249 + v7241)
  t226 = (v7297 - v7227)
  t227 = (v7340 + v7333)
  t228 = (v7376 - v7368)
  t229 = (v7456 - v7458)
  t230 = (v7468 + v7458)
  t231 = (v7551 * v7553)
  t232 = (v7555 + v7537)
  t233 = (v7577 + v6557)
  t234 = (v7636 * v7553)
  t235 = (v7648 + v7644)
  t236 = (v7670 + v7662)
  t237 = (v7692 + v7684)
  t238 = (v7730 + v7722)
  t239 = (v7732 + v6640)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v2914)
  t325 = extract<55:48>(v2914)
  t326 = extract<47:40>(v2914)
  t327 = extract<39:32>(v2914)
  t328 = extract<31:24>(v2914)
  t329 = extract<23:16>(v2914)
  t330 = extract<15:8>(v2914)
  t331 = extract<63:56>(v2999)
  t332 = extract<55:48>(v2999)
  t333 = extract<47:40>(v2999)
  t334 = extract<39:32>(v2999)
  t335 = extract<31:24>(v2999)
  t336 = extract<23:16>(v2999)
  t337 = extract<15:8>(v2999)
  t338 = extract<63:56>(v3014)
  t339 = extract<55:48>(v3014)
  t340 = extract<47:40>(v3014)
  t341 = extract<39:32>(v3014)
  t342 = extract<31:24>(v3014)
  t343 = extract<23:16>(v3014)
  t344 = extract<15:8>(v3014)
  t345 = extract<63:56>(v3040)
  t346 = extract<55:48>(v3040)
  t347 = extract<47:40>(v3040)
  t348 = extract<39:32>(v3040)
  t349 = extract<31:24>(v3040)
  t350 = extract<23:16>(v3040)
  t351 = extract<15:8>(v3040)
  t352 = extract<63:56>(v3055)
  t353 = extract<55:48>(v3055)
  t354 = extract<47:40>(v3055)
  t355 = extract<39:32>(v3055)
  t356 = extract<31:24>(v3055)
  t357 = extract<23:16>(v3055)
  t358 = extract<15:8>(v3055)
  t359 = extract<63:56>(v3053)
  t360 = extract<55:48>(v3053)
  t361 = extract<47:40>(v3053)
  t362 = extract<39:32>(v3053)
  t363 = extract<31:24>(v3053)
  t364 = extract<23:16>(v3053)
  t365 = extract<15:8>(v3053)
  t366 = (v5252 - v5259)
  t367 = (extract<31:0>(v5276) & extract<31:0>(v5186))
  t368 = (extract<31:0>(v5596) & 0x1)
  t369 = extract<63:56>(v5599)
  t370 = extract<55:48>(v5599)
  t371 = extract<47:40>(v5599)
  t372 = extract<39:32>(v5599)
  t373 = extract<31:24>(v5598)
  t374 = extract<23:16>(v5598)
  t375 = extract<15:8>(v5598)
  t376 = extract<63:56>(v5981)
  t377 = extract<55:48>(v5981)
  t378 = extract<47:40>(v5981)
  t379 = extract<39:32>(v5981)
  t380 = extract<31:24>(v5981)
  t381 = extract<23:16>(v5981)
  t382 = extract<15:8>(v5981)
  t383 = (v6471 - v6478)
  t384 = extract<63:56>(v6640)
  t385 = extract<55:48>(v6640)
  t386 = extract<47:40>(v6640)
  t387 = extract<39:32>(v6640)
  t388 = extract<31:24>(v6640)
  t389 = extract<23:16>(v6640)
  t390 = extract<15:8>(v6640)
  t391 = (extract<31:0>(v6766) & 0xcfae59)
  t392 = (v6750 - v6678)
  t393 = (extract<31:0>(v6759) + zext<?>(v6783))
  t394 = (v6750 - v6798)
  t395 = (v6789 - (v6773 + zext<?>(v6807)))
  t396 = (v6813 + 0x67d72c)
  t397 = extract<63:56>(v6936)
  t398 = extract<55:48>(v6936)
  t399 = extract<47:40>(v6936)
  t400 = extract<39:32>(v6936)
  t401 = extract<31:24>(v6936)
  t402 = extract<23:16>(v6936)
  t403 = extract<15:8>(v6936)
  t404 = extract<63:56>(v6926)
  t405 = extract<55:48>(v6926)
  t406 = extract<47:40>(v6926)
  t407 = extract<39:32>(v6926)
  t408 = extract<31:24>(v6926)
  t409 = extract<23:16>(v6926)
  t410 = extract<15:8>(v6926)
  t411 = extract<63:56>(v6962)
  t412 = extract<55:48>(v6962)
  t413 = extract<47:40>(v6962)
  t414 = extract<39:32>(v6962)
  t415 = extract<31:24>(v6962)
  t416 = extract<23:16>(v6962)
  t417 = extract<15:8>(v6962)
  t418 = extract<63:56>(v7078)
  t419 = extract<55:48>(v7078)
  t420 = extract<47:40>(v7078)
  t421 = extract<39:32>(v7078)
  t422 = extract<31:24>(v7078)
  t423 = extract<23:16>(v7078)
  t424 = extract<15:8>(v7078)
  t425 = (extract<31:0>(v7147) & extract<31:0>(v7145))
  t426 = extract<63:56>(v7192)
  t427 = extract<55:48>(v7192)
  t428 = extract<47:40>(v7192)
  t429 = extract<39:32>(v7192)
  t430 = extract<31:24>(v7192)
  t431 = extract<23:16>(v7192)
  t432 = extract<15:8>(v7192)
  t433 = extract<63:56>(v7412)
  t434 = extract<55:48>(v7412)
  t435 = extract<47:40>(v7412)
  t436 = extract<39:32>(v7412)
  t437 = extract<31:24>(v7412)
  t438 = extract<23:16>(v7412)
  t439 = extract<15:8>(v7412)
  t440 = extract<63:56>(v7472)
  t441 = extract<55:48>(v7472)
  t442 = extract<47:40>(v7472)
  t443 = extract<39:32>(v7472)
  t444 = extract<31:24>(v7472)
  t445 = extract<23:16>(v7472)
  t446 = extract<15:8>(v7472)
  t447 = extract<7:0>(v7806)
  t448 = (0x2 * extract<7:0>(v7806))
  t449 = (0x3 * extract<7:0>(v7806))
  t450 = (0x4 * extract<7:0>(v7806))
  t451 = (0x5 * extract<7:0>(v7806))
  t452 = (0x6 * extract<7:0>(v7806))
  t453 = (0x7 * extract<7:0>(v7806))
  t454 = (0x8 * extract<7:0>(v7806))
  t455 = (0x9 * extract<7:0>(v7806))
  t456 = (0xa * extract<7:0>(v7806))
  t457 = (0xb * extract<7:0>(v7806))
  t458 = (0xc * extract<7:0>(v7806))
  t459 = (0xd * extract<7:0>(v7806))
  t460 = (0xe * extract<7:0>(v7806))
  t461 = (0xf * extract<7:0>(v7806))
  t462 = (0x10 * extract<7:0>(v7806))
  t463 = (0x11 * extract<7:0>(v7806))
  t464 = (0x12 * extract<7:0>(v7806))
  t465 = (0x13 * extract<7:0>(v7806))
  t466 = (0x14 * extract<7:0>(v7806))
  t467 = (0x15 * extract<7:0>(v7806))
  t468 = (0x16 * extract<7:0>(v7806))
  t469 = (0x17 * extract<7:0>(v7806))
  t470 = (0x18 * extract<7:0>(v7806))
  t471 = (0x19 * extract<7:0>(v7806))
  t472 = (0x1a * extract<7:0>(v7806))
  t473 = (0x1b * extract<7:0>(v7806))
  t474 = (0x1c * extract<7:0>(v7806))
  t475 = (0x1d * extract<7:0>(v7806))
  t476 = (0x1e * extract<7:0>(v7806))
  t477 = (0x1f * extract<7:0>(v7806))
  t478 = (0x20 * extract<7:0>(v7806))
  t479 = (0x21 * extract<7:0>(v7806))
  t480 = (0x22 * extract<7:0>(v7806))
  t481 = (0x23 * extract<7:0>(v7806))
  t482 = (0x24 * extract<7:0>(v7806))
  t483 = (0x25 * extract<7:0>(v7806))
  t484 = (0x26 * extract<7:0>(v7806))
  t485 = (0x27 * extract<7:0>(v7806))
  t486 = (0x28 * extract<7:0>(v7806))
  t487 = (0x29 * extract<7:0>(v7806))
  t488 = (0x2a * extract<7:0>(v7806))
  t489 = (0x2b * extract<7:0>(v7806))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400791d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411aac25: mov rbp, rsp
    rbp = v2783;

    // 0x1411aac2f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411aac3a: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1411aac42: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1411aac5e: mov rdx, rax
    rdx = v2831;

    // 0x1411aac64: mov rcx, rdx
    rcx = v2835;

    // 0x1411aac8b: mov r9, r8
    r9 = v2880;

    // 0x1411aaca9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1411aaccd: mov rcx, r8
    rcx = v2944;

    // 0x1411aacd0: or rcx, r9
    rcx = v2957;

    // 0x1411aacd3: mov r15, r9
    r15 = v2882;

    // 0x1411aacda: imul rdi, rcx
    rdi = v2855;

    // 0x1411aace4: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1411aacf0: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1411aacf8: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1411aad04: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1411aad10: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1411aad1c: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1411aad24: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1411aad30: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x1411aad5a: mov r8, rdx
    r8 = v2835;

    // 0x1411aad6d: imul r9, rcx
    r9 = v3115;

    // 0x1411aad92: mov rdi, rdx
    rdi = v2835;

    // 0x1411aada5: imul r8, rcx
    r8 = v3177;

    // 0x1411aae04: imul rdi, rcx
    rdi = v3237;

    // 0x1411aae19: mov rdi, rax
    rdi = v2831;

    // 0x1411aae1f: mov r8, rdi
    r8 = v3308;

    // 0x1411aae32: imul r9, rcx
    r9 = v3328;

    // 0x1411aae6b: imul rsi, rcx
    rsi = v3399;

    // 0x1411aaeab: mov rsi, rdx
    rsi = v3473;

    // 0x1411aaebf: mov rdx, rbx
    rdx = v2818;

    // 0x1411aaed2: mov r9, r10
    r9 = v3429;

    // 0x1411aaedc: mov rcx, r9
    rcx = v3526;

    // 0x1411aaee3: mov r13, r9
    r13 = v3526;

    // 0x1411aaf15: mov rdx, r10
    rdx = v3429;

    // 0x1411aaf1f: mov rcx, rdx
    rcx = v3597;

    // 0x1411aaf26: mov r8, rdx
    r8 = v3597;

    // 0x1411aaf37: imul r11, rsi
    r11 = v3557;

    // 0x1411aaf64: mov r8, r10
    r8 = v3429;

    // 0x1411aaf67: mov rsi, r10
    rsi = v3429;

    // 0x1411aaf71: mov rcx, r8
    rcx = v3698;

    // 0x1411aaf78: mov r9, r8
    r9 = v3698;

    // 0x1411aafbb: mov r8, r10
    r8 = v3429;

    // 0x1411aafc5: mov rcx, r8
    rcx = v3812;

    // 0x1411aafcc: mov r9, r8
    r9 = v3812;

    // 0x1411ab000: mov r10, rdx
    r10 = v3896;

    // 0x1411ab014: mov r9, rsi
    r9 = v3689;

    // 0x1411ab01e: mov rcx, r9
    rcx = v3922;

    // 0x1411ab025: mov rdx, r9
    rdx = v3922;

    // 0x1411ab04e: mov rcx, rsi
    rcx = v3989;

    // 0x1411ab055: mov r9, rsi
    r9 = v3989;

    // 0x1411ab09b: mov rax, rbx
    rax = v2818;

    // 0x1411ab0a8: mov r9, rbx
    r9 = v2818;

    // 0x1411ab0ee: add r8, rdi
    r8 = v3641;

    // 0x1411ab0f5: add r8, r11
    r8 = v3637;

    // 0x1411ab0fd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3027;

    // 0x1411ab101: mov r9, rdx
    r9 = v4233;

    // 0x1411ab131: mov r13, r12
    r13 = v4302;

    // 0x1411ab143: add r13, rax
    r13 = v4315;

    // 0x1411ab14d: mov rdi, rsi
    rdi = v4338;

    // 0x1411ab154: add rdi, r13
    rdi = v4330;

    // 0x1411ab196: mov r11, rdi
    r11 = v4351;

    // 0x1411ab1f2: mov rax, qword ptr [rbp - 0x60]
    rax = v3027;

    // 0x1411ab205: mov rax, rcx
    rax = v4368;

    // 0x1411ab27d: mov r14, qword ptr [rbp - 0x68]
    r14 = v2820;

    // 0x1411ab28b: mov rbx, rcx
    rbx = v4842;

    // 0x1411ab29c: mov r10, qword ptr [rbp - 0x50]
    r10 = v3040;

    // 0x1411ab2a0: mov r9, r10
    r9 = v4891;

    // 0x1411ab2a3: xor r9, rdi
    r9 = t1;

    // 0x1411ab2a6: imul r9, rdi
    r9 = t2;

    // 0x1411ab2aa: mov rcx, r9
    rcx = v4902;

    // 0x1411ab2ad: shr rcx, 0x3c
    rcx = t3;

    // 0x1411ab2b1: mov rax, r9
    rax = v4902;

    // 0x1411ab2b4: shr rax, 0x20
    rax = t4;

    // 0x1411ab2b8: shr rax, cl
    rax = t5;

    // 0x1411ab2c8: xor rax, r9
    rax = t6;

    // 0x1411ab2cb: imul rax, rdi
    rax = t7;

    // 0x1411ab2d9: mov r9, r10
    r9 = v4891;

    // 0x1411ab2dc: mov r15, r10
    r15 = v4891;

    // 0x1411ab2df: xor r9, rdx
    r9 = t8;

    // 0x1411ab2e2: imul r9, rdx
    r9 = t9;

    // 0x1411ab2e6: mov rcx, r9
    rcx = v4965;

    // 0x1411ab2e9: shr rcx, 0x3c
    rcx = t10;

    // 0x1411ab2ed: mov rdi, r9
    rdi = v4965;

    // 0x1411ab2f0: shr rdi, 0x20
    rdi = t11;

    // 0x1411ab2f4: shr rdi, cl
    rdi = t12;

    // 0x1411ab2f7: xor rdi, r9
    rdi = t13;

    // 0x1411ab2fa: imul rdi, rdx
    rdi = t14;

    // 0x1411ab2fe: xor rax, rdi
    rax = t15;

    // 0x1411ab30b: mov r11, r15
    r11 = v4956;

    // 0x1411ab30e: xor r11, r10
    r11 = t16;

    // 0x1411ab311: imul r11, r10
    r11 = t17;

    // 0x1411ab315: mov rcx, r11
    rcx = v5023;

    // 0x1411ab318: shr rcx, 0x3c
    rcx = t18;

    // 0x1411ab31c: mov r9, r11
    r9 = v5023;

    // 0x1411ab31f: shr r9, 0x20
    r9 = t19;

    // 0x1411ab323: shr r9, cl
    r9 = t20;

    // 0x1411ab330: add rdx, rax
    rdx = t21;

    // 0x1411ab333: xor r9, r11
    r9 = t22;

    // 0x1411ab336: imul r9, r10
    r9 = t23;

    // 0x1411ab33a: xor r9, rdi
    r9 = t24;

    // 0x1411ab347: mov r10, r15
    r10 = v4956;

    // 0x1411ab34a: mov r12, r15
    r12 = v4956;

    // 0x1411ab34d: xor r10, rax
    r10 = t25;

    // 0x1411ab350: imul r10, rax
    r10 = t26;

    // 0x1411ab354: mov rcx, r10
    rcx = v5093;

    // 0x1411ab357: shr rcx, 0x3c
    rcx = t27;

    // 0x1411ab35b: mov r11, r10
    r11 = v5093;

    // 0x1411ab35e: shr r11, 0x20
    r11 = t28;

    // 0x1411ab362: shr r11, cl
    r11 = t29;

    // 0x1411ab36f: xor rcx, r9
    rcx = t30;

    // 0x1411ab372: xor r11, r10
    r11 = t31;

    // 0x1411ab375: imul r11, rax
    r11 = t32;

    // 0x1411ab379: xor r11, rdi
    r11 = t33;

    // 0x1411ab386: xor rax, r11
    rax = t34;

    // 0x1411ab389: mov r15, qword ptr [rbp - 0x90]
    r15 = v2901;

    // 0x1411ab394: add rsi, rbx
    rsi = v4876;

    // 0x1411ab399: or rax, rcx
    rax = t35;

    // 0x1411ab39c: sete bl
    rbx = t36;

    // 0x1411ab3a9: mov r9, r12
    r9 = v5084;

    // 0x1411ab3ac: xor r9, rax
    r9 = t37;

    // 0x1411ab3af: imul r9, rax
    r9 = t38;

    // 0x1411ab3b3: mov rcx, r9
    rcx = v5199;

    // 0x1411ab3b6: shr rcx, 0x3c
    rcx = t39;

    // 0x1411ab3ba: mov r10, r9
    r10 = v5199;

    // 0x1411ab3bd: shr r10, 0x20
    r10 = t40;

    // 0x1411ab3c1: shr r10, cl
    r10 = t41;

    // 0x1411ab3c4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4260;

    // 0x1411ab3cc: xor r10, r9
    r10 = t42;

    // 0x1411ab3cf: imul r10, rax
    r10 = t43;

    // 0x1411ab3d3: xor r10, rdi
    r10 = t44;

    // 0x1411ab3e5: sete al
    rax = t45;

    // 0x1411ab3e8: and eax, ebx
    rax = t46;

    // 0x1411ab3ea: imul rax, rdx
    rax = t47;

    // 0x1411ab3f8: mov r10, qword ptr [rbp - 0x70]
    r10 = v2999;

    // 0x1411ab3fc: mov rdx, r10
    rdx = v5292;

    // 0x1411ab3ff: xor rdx, rdi
    rdx = t48;

    // 0x1411ab402: imul rdx, rdi
    rdx = t49;

    // 0x1411ab406: mov rcx, rdx
    rcx = v5303;

    // 0x1411ab409: shr rcx, 0x3c
    rcx = t50;

    // 0x1411ab40d: mov rsi, rdx
    rsi = v5303;

    // 0x1411ab410: shr rsi, 0x20
    rsi = t51;

    // 0x1411ab414: shr rsi, cl
    rsi = t52;

    // 0x1411ab417: xor rsi, rdx
    rsi = t53;

    // 0x1411ab424: mov r9, r10
    r9 = v5292;

    // 0x1411ab427: xor r9, r8
    r9 = t54;

    // 0x1411ab42a: imul r9, r8
    r9 = t55;

    // 0x1411ab42e: mov rcx, r9
    rcx = v5350;

    // 0x1411ab431: shr rcx, 0x3c
    rcx = t56;

    // 0x1411ab435: mov rdx, r9
    rdx = v5350;

    // 0x1411ab438: shr rdx, 0x20
    rdx = t57;

    // 0x1411ab43c: shr rdx, cl
    rdx = t58;

    // 0x1411ab43f: imul rsi, rdi
    rsi = t59;

    // 0x1411ab443: xor rdx, r9
    rdx = t60;

    // 0x1411ab446: imul rdx, r8
    rdx = t61;

    // 0x1411ab44a: xor rsi, rdx
    rsi = t62;

    // 0x1411ab457: mov r8, r10
    r8 = v5292;

    // 0x1411ab45a: xor r8, rdi
    r8 = t63;

    // 0x1411ab45d: imul r8, rdi
    r8 = t64;

    // 0x1411ab461: mov rcx, r8
    rcx = v5412;

    // 0x1411ab464: shr rcx, 0x3c
    rcx = t65;

    // 0x1411ab468: mov r9, r8
    r9 = v5412;

    // 0x1411ab46b: shr r9, 0x20
    r9 = t66;

    // 0x1411ab46f: shr r9, cl
    r9 = t67;

    // 0x1411ab47c: xor rcx, rsi
    rcx = t68;

    // 0x1411ab47f: xor r9, r8
    r9 = t69;

    // 0x1411ab482: imul r9, rdi
    r9 = t70;

    // 0x1411ab486: xor r9, rdx
    r9 = t71;

    // 0x1411ab493: xor rdi, r9
    rdi = t72;

    // 0x1411ab496: or rdi, rcx
    rdi = t73;

    // 0x1411ab4a3: mov r8, r10
    r8 = v5292;

    // 0x1411ab4a6: xor r8, rsi
    r8 = t74;

    // 0x1411ab4a9: imul r8, rsi
    r8 = t75;

    // 0x1411ab4ad: mov rcx, r8
    rcx = v5495;

    // 0x1411ab4b0: shr rcx, 0x3c
    rcx = t76;

    // 0x1411ab4b4: mov r9, r8
    r9 = v5495;

    // 0x1411ab4b7: shr r9, 0x20
    r9 = t77;

    // 0x1411ab4bb: shr r9, cl
    r9 = t78;

    // 0x1411ab4be: xor r9, r8
    r9 = t79;

    // 0x1411ab4c1: imul r9, rsi
    r9 = t80;

    // 0x1411ab4c5: xor r9, rdx
    r9 = t81;

    // 0x1411ab4d2: xor rcx, r9
    rcx = t82;

    // 0x1411ab4d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v3473;

    // 0x1411ab4ed: sub rsi, rax
    rsi = t83;

    // 0x1411ab4f0: imul rsi, r9
    rsi = v5575;

    // 0x1411ab4f4: or rcx, rdi
    rcx = t84;

    // 0x1411ab4fc: sete cl
    rcx = t85;

    // 0x1411ab4ff: and ecx, r8d
    rcx = t86;

    // 0x1411ab502: mov r11, rcx
    r11 = v5599;

    // 0x1411ab513: mov r9, r10
    r9 = v5292;

    // 0x1411ab516: xor r9, rdi
    r9 = t87;

    // 0x1411ab519: imul r9, rdi
    r9 = t88;

    // 0x1411ab51d: mov rcx, r9
    rcx = v5630;

    // 0x1411ab520: shr rcx, 0x3c
    rcx = t89;

    // 0x1411ab524: mov r8, r9
    r8 = v5630;

    // 0x1411ab527: shr r8, 0x20
    r8 = t90;

    // 0x1411ab52b: shr r8, cl
    r8 = t91;

    // 0x1411ab52e: xor r8, r9
    r8 = t92;

    // 0x1411ab531: imul r8, rdi
    r8 = t93;

    // 0x1411ab535: xor r8, rdx
    r8 = t94;

    // 0x1411ab538: add rsi, rax
    rsi = t95;

    // 0x1411ab53b: sub r8, rsi
    r8 = t96;

    // 0x1411ab548: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3014;

    // 0x1411ab54c: mov rdx, rbx
    rdx = v5695;

    // 0x1411ab54f: xor rdx, rax
    rdx = t97;

    // 0x1411ab552: imul rdx, rax
    rdx = t98;

    // 0x1411ab556: mov rcx, rdx
    rcx = v5706;

    // 0x1411ab559: shr rcx, 0x3c
    rcx = t99;

    // 0x1411ab55d: mov r10, rdx
    r10 = v5706;

    // 0x1411ab560: shr r10, 0x20
    r10 = t100;

    // 0x1411ab564: shr r10, cl
    r10 = t101;

    // 0x1411ab571: add rdi, r8
    rdi = t102;

    // 0x1411ab574: xor r10, rdx
    r10 = t103;

    // 0x1411ab577: imul r10, rax
    r10 = t104;

    // 0x1411ab585: mov r8, rbx
    r8 = v5695;

    // 0x1411ab588: xor r8, rdx
    r8 = t105;

    // 0x1411ab58b: imul r8, rdx
    r8 = t106;

    // 0x1411ab58f: mov rcx, r8
    rcx = v5767;

    // 0x1411ab592: shr rcx, 0x3c
    rcx = t107;

    // 0x1411ab596: mov rax, r8
    rax = v5767;

    // 0x1411ab599: shr rax, 0x20
    rax = t108;

    // 0x1411ab59d: shr rax, cl
    rax = t109;

    // 0x1411ab5a0: xor rax, r8
    rax = t110;

    // 0x1411ab5a3: imul rax, rdx
    rax = t111;

    // 0x1411ab5a7: imul rdi, r11
    rdi = t112;

    // 0x1411ab5ab: xor r10, rax
    r10 = t113;

    // 0x1411ab5ba: xor rdx, r10
    rdx = t114;

    // 0x1411ab5bd: sete cl
    rcx = t115;

    // 0x1411ab5ce: mov r10, rbx
    r10 = v5695;

    // 0x1411ab5d1: xor r10, r8
    r10 = t116;

    // 0x1411ab5d4: imul r10, r8
    r10 = t117;

    // 0x1411ab5d8: mov rcx, r10
    rcx = v5858;

    // 0x1411ab5db: shr rcx, 0x3c
    rcx = t118;

    // 0x1411ab5df: mov r11, r10
    r11 = v5858;

    // 0x1411ab5e2: shr r11, 0x20
    r11 = t119;

    // 0x1411ab5e6: shr r11, cl
    r11 = t120;

    // 0x1411ab5e9: xor r11, r10
    r11 = t121;

    // 0x1411ab5ec: imul r11, r8
    r11 = t122;

    // 0x1411ab5f0: xor r11, rax
    r11 = t123;

    // 0x1411ab5fd: xor r8, r11
    r8 = t124;

    // 0x1411ab60a: mov r11, rbx
    r11 = v5695;

    // 0x1411ab60d: xor r11, r10
    r11 = t125;

    // 0x1411ab610: imul r11, r10
    r11 = t126;

    // 0x1411ab614: mov rcx, r11
    rcx = v5925;

    // 0x1411ab617: mov rbx, r11
    rbx = v5925;

    // 0x1411ab61a: shr rcx, 0x3c
    rcx = t127;

    // 0x1411ab61e: shr r11, 0x20
    r11 = t128;

    // 0x1411ab622: shr r11, cl
    r11 = t129;

    // 0x1411ab625: xor r11, rbx
    r11 = t130;

    // 0x1411ab628: imul r11, r10
    r11 = t131;

    // 0x1411ab62c: xor r11, rax
    r11 = t132;

    // 0x1411ab639: xor rax, r11
    rax = t133;

    // 0x1411ab63c: or rax, r8
    rax = t134;

    // 0x1411ab648: or rdx, rax
    rdx = t135;

    // 0x1411ab64b: setne cl
    rcx = t136;

    // 0x1411ab64e: add rdi, rsi
    rdi = t137;

    // 0x1411ab651: mov rax, r15
    rax = v5158;

    // 0x1411ab656: mov r9, rcx
    r9 = v6025;

    // 0x1411ab65d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3951;

    // 0x1411ab671: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3689;

    // 0x1411ab67f: mov rcx, rsi
    rcx = v6076;

    // 0x1411ab686: mov rdx, rsi
    rdx = v6076;

    // 0x1411ab6a5: sub r8, rdi
    r8 = t138;

    // 0x1411ab6ac: sub rdx, rdi
    rdx = t139;

    // 0x1411ab6af: sub rdx, r8
    rdx = v6137;

    // 0x1411ab6bc: mov r12, qword ptr [rbp - 0x28]
    r12 = v3055;

    // 0x1411ab6c0: mov r10, r12
    r10 = v6155;

    // 0x1411ab6c3: xor r10, rsi
    r10 = t140;

    // 0x1411ab6c6: imul r10, rsi
    r10 = t141;

    // 0x1411ab6ca: mov rcx, r10
    rcx = v6166;

    // 0x1411ab6cd: shr rcx, 0x3c
    rcx = t142;

    // 0x1411ab6d1: mov rax, r10
    rax = v6166;

    // 0x1411ab6d4: shr rax, 0x20
    rax = t143;

    // 0x1411ab6d8: shr rax, cl
    rax = t144;

    // 0x1411ab6e5: add r13, rdx
    r13 = t145;

    // 0x1411ab6e8: xor rax, r10
    rax = t146;

    // 0x1411ab6eb: imul rax, rsi
    rax = t147;

    // 0x1411ab6f9: mov rsi, r12
    rsi = v6155;

    // 0x1411ab6fc: xor rsi, rdx
    rsi = t148;

    // 0x1411ab6ff: imul rsi, rdx
    rsi = t149;

    // 0x1411ab703: mov rcx, rsi
    rcx = v6227;

    // 0x1411ab706: shr rcx, 0x3c
    rcx = t150;

    // 0x1411ab70a: mov r11, rsi
    r11 = v6227;

    // 0x1411ab70d: shr r11, 0x20
    r11 = t151;

    // 0x1411ab711: shr r11, cl
    r11 = t152;

    // 0x1411ab714: xor r11, rsi
    r11 = t153;

    // 0x1411ab717: imul r11, rdx
    r11 = t154;

    // 0x1411ab71b: xor r11, rax
    r11 = t155;

    // 0x1411ab728: xor r10, r11
    r10 = t156;

    // 0x1411ab735: mov rsi, r12
    rsi = v6155;

    // 0x1411ab738: xor rsi, rdx
    rsi = t157;

    // 0x1411ab73b: imul rsi, rdx
    rsi = t158;

    // 0x1411ab73f: mov rcx, rsi
    rcx = v6294;

    // 0x1411ab742: shr rcx, 0x3c
    rcx = t159;

    // 0x1411ab746: mov r11, rsi
    r11 = v6294;

    // 0x1411ab749: shr r11, 0x20
    r11 = t160;

    // 0x1411ab74d: shr r11, cl
    r11 = t161;

    // 0x1411ab750: xor r11, rsi
    r11 = t162;

    // 0x1411ab753: imul r11, rdx
    r11 = t163;

    // 0x1411ab757: xor r11, rax
    r11 = t164;

    // 0x1411ab764: xor rcx, r11
    rcx = t165;

    // 0x1411ab76b: mov r15, qword ptr [rbp - 0x48]
    r15 = v2882;

    // 0x1411ab772: mov r9, r14
    r9 = v4851;

    // 0x1411ab77c: add rdx, rdi
    rdx = v6015;

    // 0x1411ab789: sub rsi, rdx
    rsi = t166;

    // 0x1411ab798: or rcx, r10
    rcx = t167;

    // 0x1411ab79b: sete r14b
    r14 = t168;

    // 0x1411ab7a9: mov rbx, r12
    rbx = v6155;

    // 0x1411ab7ac: xor rbx, r10
    rbx = t169;

    // 0x1411ab7af: imul rbx, r10
    rbx = t170;

    // 0x1411ab7b3: mov rcx, rbx
    rcx = v6424;

    // 0x1411ab7b6: shr rcx, 0x3c
    rcx = t171;

    // 0x1411ab7ba: mov r11, rbx
    r11 = v6424;

    // 0x1411ab7bd: shr r11, 0x20
    r11 = t172;

    // 0x1411ab7c1: shr r11, cl
    r11 = t173;

    // 0x1411ab7c7: xor r11, rbx
    r11 = t174;

    // 0x1411ab7ca: imul r11, r10
    r11 = t175;

    // 0x1411ab7ce: xor r11, rax
    r11 = t176;

    // 0x1411ab7e1: sete r10b
    r10 = t177;

    // 0x1411ab7ef: mov rbx, r12
    rbx = v6155;

    // 0x1411ab7f2: xor rbx, r11
    rbx = t178;

    // 0x1411ab7f5: imul rbx, r11
    rbx = t179;

    // 0x1411ab7f9: mov rcx, rbx
    rcx = v6508;

    // 0x1411ab7fc: shr rcx, 0x3c
    rcx = t180;

    // 0x1411ab800: mov r15, rbx
    r15 = v6508;

    // 0x1411ab803: shr r15, 0x20
    r15 = t181;

    // 0x1411ab807: shr r15, cl
    r15 = t182;

    // 0x1411ab811: xor r15, rbx
    r15 = t183;

    // 0x1411ab814: imul r15, r11
    r15 = t184;

    // 0x1411ab818: xor r15, rax
    r15 = t185;

    // 0x1411ab81b: mov rax, r15
    rax = v6557;

    // 0x1411ab81e: sub rax, rdi
    rax = t186;

    // 0x1411ab821: sub rax, r8
    rax = v6566;

    // 0x1411ab824: sub rax, r13
    rax = v6574;

    // 0x1411ab827: sub rax, rsi
    rax = v6582;

    // 0x1411ab834: add rdi, rax
    rdi = t187;

    // 0x1411ab837: add rdx, qword ptr [rbp - 0x88]
    rdx = t188;

    // 0x1411ab83e: add rdx, rsi
    rdx = v6608;

    // 0x1411ab84b: add rax, rdx
    rax = t189;

    // 0x1411ab852: mov rbx, r10
    rbx = v6539;

    // 0x1411ab855: add rax, rdi
    rax = v6626;

    // 0x1411ab866: mov r13, qword ptr [rbp - 0x78]
    r13 = v2914;

    // 0x1411ab86a: and rax, r13
    rax = t190;

    // 0x1411ab86d: add rax, rax
    rax = t191;

    // 0x1411ab87a: lea rdx, [r12 + r13]
    rdx = t192;

    // 0x1411ab87e: mov r8, rdx
    r8 = v6680;

    // 0x1411ab881: sub rdx, rax
    rdx = t193;

    // 0x1411ab88c: mov rsi, r13
    rsi = v6661;

    // 0x1411ab88f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3040;

    // 0x1411ab893: sub rsi, rcx
    rsi = t194;

    // 0x1411ab89e: mov r11, qword ptr [rbp - 0x10]
    r11 = v5599;

    // 0x1411ab8a2: or r10, r11
    r10 = v6724;

    // 0x1411ab8a5: mov r9, qword ptr [rbp - 0x20]
    r9 = v6025;

    // 0x1411ab8a9: mov rdi, r9
    rdi = v6733;

    // 0x1411ab8ac: or rdi, r10
    rdi = v6726;

    // 0x1411ab8af: imul rdi, rsi
    rdi = t195;

    // 0x1411ab8bd: and r8, rax
    r8 = t196;

    // 0x1411ab8c0: mov r14, r13
    r14 = v6661;

    // 0x1411ab8c3: shr r14, 0x26
    r14 = t197;

    // 0x1411ab8c7: shr r13, 0x25
    r13 = t198;

    // 0x1411ab8cb: and r13d, 0xcfae59
    r13 = t199;

    // 0x1411ab8d5: adc r14d, 0
    r14 = t200;

    // 0x1411ab8d9: and rdx, rax
    rdx = t201;

    // 0x1411ab8df: sbb r14d, r13d
    r14 = t202;

    // 0x1411ab8e2: add r14d, 0x67d72c
    r14 = t203;

    // 0x1411ab8e9: shl r14, 0x26
    r14 = t204;

    // 0x1411ab8ed: sub rdx, rcx
    rdx = t205;

    // 0x1411ab8f0: add rdx, r14
    rdx = t206;

    // 0x1411ab8f3: sub rdx, rdi
    rdx = t207;

    // 0x1411ab8f6: sub rsi, rdi
    rsi = t208;

    // 0x1411ab8f9: add rdi, rcx
    rdi = t209;

    // 0x1411ab8fc: mov r14, qword ptr [rbp - 0x58]
    r14 = v6047;

    // 0x1411ab904: add rdi, rdx
    rdi = v6870;

    // 0x1411ab907: sub rsi, rdx
    rsi = v6862;

    // 0x1411ab90a: mov r8, rbx
    r8 = v6638;

    // 0x1411ab911: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6387;

    // 0x1411ab915: or rbx, rcx
    rbx = v6913;

    // 0x1411ab91c: add rsi, rdi
    rsi = v6884;

    // 0x1411ab91f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1411ab926: mov rax, qword ptr [rbp - 0x28]
    rax = v6640;

    // 0x1411ab933: mov rax, r11
    rax = v6724;

    // 0x1411ab936: or rax, qword ptr [rbp - 0x38]
    rax = t210;

    // 0x1411ab93e: mov r11, qword ptr [rbp - 0x70]
    r11 = v2999;

    // 0x1411ab942: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3068;

    // 0x1411ab949: sub r11, rdi
    r11 = t211;

    // 0x1411ab94c: or r9, rax
    r9 = v6962;

    // 0x1411ab94f: imul r9, r11
    r9 = t212;

    // 0x1411ab95d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2820;

    // 0x1411ab967: mov rax, rdi
    rax = v6982;

    // 0x1411ab96a: sub rsi, r9
    rsi = t213;

    // 0x1411ab977: add rdi, rsi
    rdi = t214;

    // 0x1411ab97a: lea rsi, [r9 + rax]
    rsi = t215;

    // 0x1411ab97e: sub r11, r9
    r11 = t216;

    // 0x1411ab985: add rsi, rdi
    rsi = v7042;

    // 0x1411ab988: mov rdx, r11
    rdx = v7044;

    // 0x1411ab98b: sub rdx, rdi
    rdx = v7064;

    // 0x1411ab992: add rdx, rsi
    rdx = v7056;

    // 0x1411ab9a7: mov rax, qword ptr [rbp - 0xb0]
    rax = v2818;

    // 0x1411ab9cd: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2944;

    // 0x1411ab9d4: or r11, rcx
    r11 = v7121;

    // 0x1411ab9e1: sete dil
    rdi = t217;

    // 0x1411ab9e5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5834;

    // 0x1411ab9e9: and ecx, edi
    rcx = t218;

    // 0x1411ab9eb: or r11, r8
    r11 = v7123;

    // 0x1411ab9ee: or rcx, r11
    rcx = t219;

    // 0x1411ab9f1: or rcx, r14
    rcx = v7164;

    // 0x1411ab9f4: imul rcx, rsi
    rcx = t220;

    // 0x1411aba05: add rsi, rcx
    rsi = t221;

    // 0x1411aba10: mov r9, qword ptr [rbp - 0x60]
    r9 = v3027;

    // 0x1411aba14: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4842;

    // 0x1411aba1b: imul r10, r9
    r10 = t222;

    // 0x1411aba1f: add rcx, r10
    rcx = t223;

    // 0x1411aba30: sub rsi, rcx
    rsi = t224;

    // 0x1411aba3d: add rdx, rsi
    rdx = t225;

    // 0x1411aba5e: mov rsi, rdi
    rsi = v7270;

    // 0x1411aba74: mov r8, qword ptr [rbp - 0x20]
    r8 = v6025;

    // 0x1411aba8d: sub rax, rcx
    rax = t226;

    // 0x1411aba90: add rax, rdi
    rax = t227;

    // 0x1411aba93: lea rsi, [rcx + rdx]
    rsi = v7227;

    // 0x1411aba97: sub rax, rdx
    rax = v7348;

    // 0x1411aba9a: mov rdi, rax
    rdi = v7358;

    // 0x1411aba9d: add rdx, r10
    rdx = v7223;

    // 0x1411abaa0: mov rax, r9
    rax = v7215;

    // 0x1411abaa3: sub rax, rdx
    rax = t228;

    // 0x1411abaa6: mov rcx, rdi
    rcx = v7366;

    // 0x1411abaad: add rsi, rcx
    rsi = v7356;

    // 0x1411abab0: sub rax, rcx
    rax = v7378;

    // 0x1411abab7: add rax, rsi
    rax = v7392;

    // 0x1411abac2: mov rax, qword ptr [rbp - 0xc8]
    rax = v3883;

    // 0x1411abad0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3772;

    // 0x1411abada: or rcx, rax
    rcx = v7442;

    // 0x1411abadd: mov rax, qword ptr [rbp - 0x50]
    rax = v3040;

    // 0x1411abae1: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2914;

    // 0x1411abae5: sub rax, rdx
    rax = t229;

    // 0x1411abae8: imul rcx, rax
    rcx = v7460;

    // 0x1411abaec: add rcx, rdx
    rcx = t230;

    // 0x1411abb1f: add rax, rdx
    rax = v7514;

    // 0x1411abb34: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3012;

    // 0x1411abb4a: mov r9, qword ptr [rbp - 0x10]
    r9 = v6962;

    // 0x1411abb4e: imul rax, r9
    rax = t231;

    // 0x1411abb52: add rax, rsi
    rax = t232;

    // 0x1411abb55: sub rsi, rdx
    rsi = v7537;

    // 0x1411abb65: add rdi, r15
    rdi = t233;

    // 0x1411abb6d: add rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x1411abb81: add rsi, rdi
    rsi = v7607;

    // 0x1411abb9d: imul rcx, r9
    rcx = t234;

    // 0x1411abbab: add rdx, rcx
    rdx = t235;

    // 0x1411abbb2: sub rcx, rdx
    rcx = v7644;

    // 0x1411abbbf: add rsi, rcx
    rsi = t236;

    // 0x1411abbc6: sub rcx, rsi
    rcx = v7662;

    // 0x1411abbd3: add rdi, rcx
    rdi = t237;

    // 0x1411abbda: add rax, rdx
    rax = v7559;

    // 0x1411abbdd: add rax, rsi
    rax = v7706;

    // 0x1411abbe0: add rax, rdi
    rax = v7714;

    // 0x1411abbed: add rdx, rax
    rdx = t238;

    // 0x1411abbf0: add rdx, qword ptr [rbp - 0x28]
    rdx = t239;

    // 0x1411abbfb: pop rbp
    rbp = v2057;

    // 0x1403cc9fb: mov rsp, r12
    rsp = v6934;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6926;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7078;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7412;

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
    rbx = v7472;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cca0b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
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
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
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
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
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
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x1403d8b00: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400791e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400791f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14007920c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1411aac24: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411aac33: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb4;
    *(uint8_t*)0x7fff001fedae = 0x7c;
    *(uint8_t*)0x7fff001fedad = 0xef;
    *(uint8_t*)0x7fff001fedac = 0x51;
    *(uint8_t*)0x7fff001fedab = 0xca;
    *(uint8_t*)0x7fff001fedaa = 0x40;
    *(uint8_t*)0x7fff001feda9 = 0x36;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1411aac84: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc781bb69518dcf38;

    // 0x1411aac9b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe8589adc02717df6;

    // 0x1411aaca2: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2901;

    // 0x1411aacae: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t324;
    *(uint8_t*)0x7fff001fedbe = t325;
    *(uint8_t*)0x7fff001fedbd = t326;
    *(uint8_t*)0x7fff001fedbc = t327;
    *(uint8_t*)0x7fff001fedbb = t328;
    *(uint8_t*)0x7fff001fedba = t329;
    *(uint8_t*)0x7fff001fedb9 = t330;
    *(uint64_t*)0x7fff001fedb8 = v2914;

    // 0x1411aacbf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe8589adc02717df5;

    // 0x1411aacc6: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2944;

    // 0x1411aacd6: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2882;

    // 0x1411aacec: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v2999;

    // 0x1411aad00: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t338;
    *(uint8_t*)0x7fff001fee16 = t339;
    *(uint8_t*)0x7fff001fee15 = t340;
    *(uint8_t*)0x7fff001fee14 = t341;
    *(uint8_t*)0x7fff001fee13 = t342;
    *(uint8_t*)0x7fff001fee12 = t343;
    *(uint8_t*)0x7fff001fee11 = t344;
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x1411aad0c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3027;

    // 0x1411aad18: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v3040;

    // 0x1411aad2c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t352;
    *(uint8_t*)0x7fff001fee0e = t353;
    *(uint8_t*)0x7fff001fee0d = t354;
    *(uint8_t*)0x7fff001fee0c = t355;
    *(uint8_t*)0x7fff001fee0b = t356;
    *(uint8_t*)0x7fff001fee0a = t357;
    *(uint8_t*)0x7fff001fee09 = t358;
    *(uint64_t*)0x7fff001fee08 = v3055;

    // 0x1411aad38: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x52;
    *(uint8_t*)0x7fff001fed56 = 0xf9;
    *(uint8_t*)0x7fff001fed55 = 0xf5;
    *(uint8_t*)0x7fff001fed54 = 0xee;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0x9c;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v3068;

    // 0x1411aad49: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fed3f = t331;
    *(uint8_t*)0x7fff001fed3e = t332;
    *(uint8_t*)0x7fff001fed3d = t333;
    *(uint8_t*)0x7fff001fed3c = t334;
    *(uint8_t*)0x7fff001fed3b = t335;
    *(uint8_t*)0x7fff001fed3a = t336;
    *(uint8_t*)0x7fff001fed39 = t337;
    *(uint64_t*)0x7fff001fed38 = v2999;

    // 0x1411aad81: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fed3f = t359;
    *(uint8_t*)0x7fff001fed3e = t360;
    *(uint8_t*)0x7fff001fed3d = t361;
    *(uint8_t*)0x7fff001fed3c = t362;
    *(uint8_t*)0x7fff001fed3b = t363;
    *(uint8_t*)0x7fff001fed3a = t364;
    *(uint8_t*)0x7fff001fed39 = t365;
    *(uint64_t*)0x7fff001fed38 = v3053;

    // 0x1411aadb9: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fed3f = t345;
    *(uint8_t*)0x7fff001fed3e = t346;
    *(uint8_t*)0x7fff001fed3d = t347;
    *(uint8_t*)0x7fff001fed3c = t348;
    *(uint8_t*)0x7fff001fed3b = t349;
    *(uint8_t*)0x7fff001fed3a = t350;
    *(uint8_t*)0x7fff001fed39 = t351;
    *(uint64_t*)0x7fff001fed38 = v3040;

    // 0x1411aae08: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed38 = v3274;

    // 0x1411aae39: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3012;

    // 0x1411aae4a: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fed3f = 0xb3;
    *(uint8_t*)0x7fff001fed3e = 0xab;
    *(uint8_t*)0x7fff001fed3d = 0xa;
    *(uint8_t*)0x7fff001fed3c = 0xf0;
    *(uint8_t*)0x7fff001fed3b = 0x3a;
    *(uint8_t*)0x7fff001fed3a = 0x3f;
    *(uint8_t*)0x7fff001fed39 = 0x9b;
    *(uint64_t*)0x7fff001fed38 = v3255;

    // 0x1411aae8e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0xbb;
    *(uint8_t*)0x7fff001fedcd = 0xb0;
    *(uint8_t*)0x7fff001fedcc = 0xab;
    *(uint8_t*)0x7fff001fedcb = 0xc2;
    *(uint8_t*)0x7fff001fedca = 0xae;
    *(uint8_t*)0x7fff001fedc9 = 0x35;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x1411aae92: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4d4790ba9962bf3b;

    // 0x1411aae95: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1411aaea5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4d4790ba9962bf3c;

    // 0x1411aaeae: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3473;

    // 0x1411aaf53: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3672;

    // 0x1411aaf89: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3582;

    // 0x1411aafa2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3772;

    // 0x1411aafef: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6c9efb677695dd0f;

    // 0x1411aaff6: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3883;

    // 0x1411ab00d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3689;

    // 0x1411ab032: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3951;

    // 0x1411ab069: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x11;
    *(uint8_t*)0x7fff001fed76 = 0xc1;
    *(uint8_t*)0x7fff001fed75 = 0x22;
    *(uint8_t*)0x7fff001fed74 = 0x8e;
    *(uint8_t*)0x7fff001fed73 = 0x4e;
    *(uint8_t*)0x7fff001fed72 = 0x4e;
    *(uint8_t*)0x7fff001fed71 = 0xfe;
    *(uint64_t*)0x7fff001fed70 = v4029;

    // 0x1411ab094: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x1411ab0af: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x1;
    *(uint64_t*)0x7fff001fed78 = v4099;

    // 0x1411ab0c8: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3ce0543afb;

    // 0x1411ab0d2: cmp r8, 8
    *(bytes<0>*)<sym> = 0x21fcbb505;

    // 0x1411ab118: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4260;

    // 0x1411ab123: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1411ab13f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4315;

    // 0x1411ab1a3: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1411ab1b2: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ab1b8: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x190b5d0;

    // 0x1411ab20e: cmp qword ptr [rbp - 0x30], r13
    *(bytes<0>*)<sym> = v4315;

    // 0x1411ab216: cmp rcx, r13
    *(bytes<0>*)<sym> = v4368;

    // 0x1411ab235: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ab243: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ab250: cmp r11d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x3ef8c85;

    // 0x1411ab28e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xd7;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0xbe;
    *(uint8_t*)0x7fff001fedf4 = 0x32;
    *(uint8_t*)0x7fff001fedf3 = 0x15;
    *(uint8_t*)0x7fff001fedf2 = 0x90;
    *(uint8_t*)0x7fff001fedf1 = 0xb5;
    *(uint64_t*)0x7fff001fedf0 = v4842;

    // 0x1411ab3c8: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v5164;

    // 0x1411ab3e2: cmp r10, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x1411ab3e8: and eax, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x1411ab4df: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5555;

    // 0x1411ab4ff: and ecx, r8d
    *(bytes<0>*)<sym> = t368;

    // 0x1411ab505: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v5599;

    // 0x1411ab5c0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5834;

    // 0x1411ab63f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t376;
    *(uint8_t*)0x7fff001fed9e = t377;
    *(uint8_t*)0x7fff001fed9d = t378;
    *(uint8_t*)0x7fff001fed9c = t379;
    *(uint8_t*)0x7fff001fed9b = t380;
    *(uint8_t*)0x7fff001fed9a = t381;
    *(uint8_t*)0x7fff001fed99 = t382;
    *(uint64_t*)0x7fff001fed98 = v5981;

    // 0x1411ab659: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6025;

    // 0x1411ab663: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6047;

    // 0x1411ab790: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6387;

    // 0x1411ab7de: cmp r11, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x1411ab858: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v6640;

    // 0x1411ab8cb: and r13d, 0xcfae59
    *(bytes<0>*)<sym> = t391;

    // 0x1411ab8d2: cmp r8, r12
    *(bytes<0>*)<sym> = t392;

    // 0x1411ab8d5: adc r14d, 0
    *(bytes<0>*)<sym> = t393;

    // 0x1411ab8dc: cmp r8, rdx
    *(bytes<0>*)<sym> = t394;

    // 0x1411ab8df: sbb r14d, r13d
    *(bytes<0>*)<sym> = t395;

    // 0x1411ab8e2: add r14d, 0x67d72c
    *(bytes<0>*)<sym> = t396;

    // 0x1411ab90d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6638;

    // 0x1411ab92a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v6936;

    // 0x1411ab92e: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v6926;

    // 0x1411ab93a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v6962;

    // 0x1411ab995: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
    *(uint64_t*)0x7fff001feec8 = v7078;

    // 0x1411ab9d9: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v5981;

    // 0x1411ab9e9: and ecx, edi
    *(bytes<0>*)<sym> = t425;

    // 0x1411aba08: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t426;
    *(uint8_t*)0x7fff001feeee = t427;
    *(uint8_t*)0x7fff001feeed = t428;
    *(uint8_t*)0x7fff001feeec = t429;
    *(uint8_t*)0x7fff001feeeb = t430;
    *(uint8_t*)0x7fff001feeea = t431;
    *(uint8_t*)0x7fff001feee9 = t432;
    *(uint64_t*)0x7fff001feee8 = v7192;

    // 0x1411aba80: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1411ababa: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
    *(uint64_t*)0x7fff001fef30 = v7412;

    // 0x1411abaef: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t440;
    *(uint8_t*)0x7fff001fef96 = t441;
    *(uint8_t*)0x7fff001fef95 = t442;
    *(uint8_t*)0x7fff001fef94 = t443;
    *(uint8_t*)0x7fff001fef93 = t444;
    *(uint8_t*)0x7fff001fef92 = t445;
    *(uint8_t*)0x7fff001fef91 = t446;
    *(uint64_t*)0x7fff001fef90 = v7472;

    // 0x1411abb22: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9b;
    *(uint8_t*)0x7fff001fefde = 0xea;
    *(uint8_t*)0x7fff001fefdd = 0x4c;
    *(uint8_t*)0x7fff001fefdc = 0x93;
    *(uint8_t*)0x7fff001fefdb = 0x35;
    *(uint8_t*)0x7fff001fefda = 0x63;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v7516;

    // 0x1411abb84: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x99;
    *(uint8_t*)0x7fff001fefe5 = 0xde;
    *(uint8_t*)0x7fff001fefe4 = 0xbe;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x1e;
    *(uint8_t*)0x7fff001fefe1 = 0x31;
    *(uint64_t*)0x7fff001fefe0 = v7615;

    // 0x1403cc9fe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1403cca03;

    // 0x1403cca0b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1403cca0f;

    // 0xd7ffbe321590b5d0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t447;
    *(uint8_t*)0xd7ffbe321590b5d0 = t447;

    // 0xd7ffbe321590b5d2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t448;
    *(uint8_t*)0xd7ffbe321590b5d0 = t448;

    // 0xd7ffbe321590b5d4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t449;
    *(uint8_t*)0xd7ffbe321590b5d0 = t449;

    // 0xd7ffbe321590b5d6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t450;
    *(uint8_t*)0xd7ffbe321590b5d0 = t450;

    // 0xd7ffbe321590b5d8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t451;
    *(uint8_t*)0xd7ffbe321590b5d0 = t451;

    // 0xd7ffbe321590b5da: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t452;
    *(uint8_t*)0xd7ffbe321590b5d0 = t452;

    // 0xd7ffbe321590b5dc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t453;
    *(uint8_t*)0xd7ffbe321590b5d0 = t453;

    // 0xd7ffbe321590b5de: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t454;
    *(uint8_t*)0xd7ffbe321590b5d0 = t454;

    // 0xd7ffbe321590b5e0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t455;
    *(uint8_t*)0xd7ffbe321590b5d0 = t455;

    // 0xd7ffbe321590b5e2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t456;
    *(uint8_t*)0xd7ffbe321590b5d0 = t456;

    // 0xd7ffbe321590b5e4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t457;
    *(uint8_t*)0xd7ffbe321590b5d0 = t457;

    // 0xd7ffbe321590b5e6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t458;
    *(uint8_t*)0xd7ffbe321590b5d0 = t458;

    // 0xd7ffbe321590b5e8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t459;
    *(uint8_t*)0xd7ffbe321590b5d0 = t459;

    // 0xd7ffbe321590b5ea: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t460;
    *(uint8_t*)0xd7ffbe321590b5d0 = t460;

    // 0xd7ffbe321590b5ec: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t461;
    *(uint8_t*)0xd7ffbe321590b5d0 = t461;

    // 0xd7ffbe321590b5ee: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t462;
    *(uint8_t*)0xd7ffbe321590b5d0 = t462;

    // 0xd7ffbe321590b5f0: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t463;
    *(uint8_t*)0xd7ffbe321590b5d0 = t463;

    // 0xd7ffbe321590b5f2: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t464;
    *(uint8_t*)0xd7ffbe321590b5d0 = t464;

    // 0xd7ffbe321590b5f4: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t465;
    *(uint8_t*)0xd7ffbe321590b5d0 = t465;

    // 0xd7ffbe321590b5f6: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t466;
    *(uint8_t*)0xd7ffbe321590b5d0 = t466;

    // 0xd7ffbe321590b5f8: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t467;
    *(uint8_t*)0xd7ffbe321590b5d0 = t467;

    // 0xd7ffbe321590b5fa: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t468;
    *(uint8_t*)0xd7ffbe321590b5d0 = t468;

    // 0xd7ffbe321590b5fc: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t469;
    *(uint8_t*)0xd7ffbe321590b5d0 = t469;

    // 0xd7ffbe321590b5fe: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t470;
    *(uint8_t*)0xd7ffbe321590b5d0 = t470;

    // 0xd7ffbe321590b600: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t471;
    *(uint8_t*)0xd7ffbe321590b5d0 = t471;

    // 0xd7ffbe321590b602: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t472;
    *(uint8_t*)0xd7ffbe321590b5d0 = t472;

    // 0xd7ffbe321590b604: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t473;
    *(uint8_t*)0xd7ffbe321590b5d0 = t473;

    // 0xd7ffbe321590b606: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t474;
    *(uint8_t*)0xd7ffbe321590b5d0 = t474;

    // 0xd7ffbe321590b608: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t475;
    *(uint8_t*)0xd7ffbe321590b5d0 = t475;

    // 0xd7ffbe321590b60a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t476;
    *(uint8_t*)0xd7ffbe321590b5d0 = t476;

    // 0xd7ffbe321590b60c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t477;
    *(uint8_t*)0xd7ffbe321590b5d0 = t477;

    // 0xd7ffbe321590b60e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t478;
    *(uint8_t*)0xd7ffbe321590b5d0 = t478;

    // 0xd7ffbe321590b610: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t479;
    *(uint8_t*)0xd7ffbe321590b5d0 = t479;

    // 0xd7ffbe321590b612: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t480;
    *(uint8_t*)0xd7ffbe321590b5d0 = t480;

    // 0xd7ffbe321590b614: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t481;
    *(uint8_t*)0xd7ffbe321590b5d0 = t481;

    // 0xd7ffbe321590b616: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t482;
    *(uint8_t*)0xd7ffbe321590b5d0 = t482;

    // 0xd7ffbe321590b618: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t483;
    *(uint8_t*)0xd7ffbe321590b5d0 = t483;

    // 0xd7ffbe321590b61a: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t484;
    *(uint8_t*)0xd7ffbe321590b5d0 = t484;

    // 0xd7ffbe321590b61c: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t485;
    *(uint8_t*)0xd7ffbe321590b5d0 = t485;

    // 0xd7ffbe321590b61e: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t486;
    *(uint8_t*)0xd7ffbe321590b5d0 = t486;

    // 0xd7ffbe321590b620: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t487;
    *(uint8_t*)0xd7ffbe321590b5d0 = t487;

    // 0xd7ffbe321590b622: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t488;
    *(uint8_t*)0xd7ffbe321590b5d0 = t488;

    // 0xd7ffbe321590b624: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = t489;
    *(uint8_t*)0xd7ffbe321590b5d0 = t489;
```

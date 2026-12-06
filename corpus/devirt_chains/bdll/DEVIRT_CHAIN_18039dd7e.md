# Devirtualized pseudocode — chain bdll_18039dd7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039dd7e` |
| seed | `0x1ceb9bfb633add48` |
| insns_emulated | `3536` |
| expected_insns | `1135` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1246` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1063 |
| raw mem_writes | 5988 |
| stmts after lifting | 2481 |
| constant-only writes before fold | 1083 |
| constant-only writes after fold  | 1083 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1248
```

## CSE common sub-expressions

```
    t1 = (v3118 * v3116)
    t2 = (v3099 + v3120)
    t3 = (v3535 - v3527)
    t4 = (v3537 - v3545)
    t5 = (v3559 + v3551)
    t6 = (v3585 + v3593)
    t7 = (v3673 - v3667)
    t8 = (v3716 + v3735)
    t9 = (v3708 - v3735)
   t10 = (v3755 + v3739)
   t11 = (v4039 * v4037)
   t12 = (v4041 + 0x75)
   t13 = (v4552 ^ v4548)
   t14 = (v4554 * v4548)
   t15 = (v4565 >> 0x3c)
   t16 = (v4574 >> 0x20)
   t17 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
   t18 = (v4592 ^ v4590)
   t19 = (v4594 * v4590)
   t20 = (v4605 >> 0x3c)
   t21 = (v4614 >> 0x20)
   t22 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t23 = (v4583 ^ v4561)
   t24 = (v4630 * v4548)
   t25 = (v4623 ^ v4601)
   t26 = (v4641 * v4590)
   t27 = (v4654 ^ v4652)
   t28 = (v4656 * v4652)
   t29 = (v4667 >> 0x3c)
   t30 = (v4676 >> 0x20)
   t31 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
   t32 = (v4685 ^ v4663)
   t33 = (v4692 * v4652)
   t34 = (v4699 ^ v4637)
   t35 = (v4712 ^ v4710)
   t36 = (v4714 * v4710)
   t37 = (v4725 >> 0x3c)
   t38 = (v4734 >> 0x20)
   t39 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t40 = (v4750 ^ v4703)
   t41 = (v4743 ^ v4721)
   t42 = (v4759 * v4710)
   t43 = (v4766 ^ v4637)
   t44 = (v4777 ^ v4770)
   t45 = (v4230 + v3120)
   t46 = (v4648 ^ v4637)
   t47 = (v4823 + v4805)
   t48 = (v4779 | v4752)
   t49 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t50 = (v4851 ^ v4849)
   t51 = (v4853 * v4849)
   t52 = (v4864 >> 0x3c)
   t53 = (v4873 >> 0x20)
   t54 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t55 = (v4882 ^ v4860)
   t56 = (v4889 * v4849)
   t57 = (v4896 ^ v4637)
   t58 = concat(0x0, ((v4915 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4921)
   t60 = (v4946 ^ v4942)
   t61 = (v4948 * v4942)
   t62 = (v4959 >> 0x3c)
   t63 = (v4968 >> 0x20)
   t64 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
   t65 = (v4986 ^ v4984)
   t66 = (v4988 * v4984)
   t67 = (v4999 >> 0x3c)
   t68 = (v5008 >> 0x20)
   t69 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t70 = (v4977 ^ v4955)
   t71 = (v5024 * v4942)
   t72 = (v5017 ^ v4995)
   t73 = (v5035 * v4984)
   t74 = (v4825 * v4929)
   t75 = (v5087 - v5046)
   t76 = (v5042 ^ v5031)
   t77 = (v5108 ^ v5101)
   t78 = (v5123 ^ v5121)
   t79 = (v5125 * v5121)
   t80 = (v5136 >> 0x3c)
   t81 = (v5145 >> 0x20)
   t82 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t83 = (v5154 ^ v5132)
   t84 = (v5161 * v5121)
   t85 = (v5168 ^ v5031)
   t86 = (v5179 ^ v5172)
   t87 = (v5194 ^ v5192)
   t88 = (v5198 * v5192)
   t89 = (v5209 >> 0x3c)
   t90 = (v5218 >> 0x20)
   t91 = (v5220 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
   t92 = (v5227 ^ v5205)
   t93 = (v5234 * v5192)
   t94 = (v5241 ^ v5031)
   t95 = (v5252 ^ v5245)
   t96 = (v5181 | v5110)
   t97 = (v5265 | v5254)
   t98 = concat(0x0, ((v5277 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5283)
  t100 = (v5306 ^ v5304)
  t101 = (v5308 * v5304)
  t102 = (v5319 >> 0x3c)
  t103 = (v5328 >> 0x20)
  t104 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t105 = (v5337 ^ v5315)
  t106 = (v5344 * v5304)
  t107 = (v5351 ^ v5031)
  t108 = (v5097 + v5046)
  t109 = (v5381 - v5373)
  t110 = (v5391 + v5383)
  t111 = (v5393 * v5291)
  t112 = (v5443 + v5373)
  t113 = -(v5613)
  t114 = (v5623 - v5447)
  t115 = (v5840 - v5646)
  t116 = (v5852 + v5842)
  t117 = (v5615 - v5872)
  t118 = (v5890 ^ v5888)
  t119 = (v5892 * v5888)
  t120 = (v5903 >> 0x3c)
  t121 = (v5912 >> 0x20)
  t122 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
  t123 = (v5928 + v5880)
  t124 = (v5921 ^ v5899)
  t125 = (v5938 * v5888)
  t126 = (v5951 ^ v5949)
  t127 = (v5953 * v5949)
  t128 = (v5964 >> 0x3c)
  t129 = (v5973 >> 0x20)
  t130 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
  t131 = (v5982 ^ v5960)
  t132 = (v5989 * v5949)
  t133 = (v5945 ^ v5996)
  t134 = (v6009 ^ v6007)
  t135 = (v6011 * v6007)
  t136 = (v6022 >> 0x3c)
  t137 = (v6031 >> 0x20)
  t138 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
  t139 = (v6047 ^ v6000)
  t140 = (v6040 ^ v6018)
  t141 = (v6056 * v6007)
  t142 = (v6063 ^ v5996)
  t143 = (v6074 ^ v6067)
  t144 = (v6076 | v6049)
  t145 = concat(extract<63:8>(v6111), ((v6116 == 1) ? 0x1 : 0x0))
  t146 = (v6122 ^ v6120)
  t147 = (v6135 * v6120)
  t148 = (v6146 >> 0x3c)
  t149 = (v6155 >> 0x20)
  t150 = (v6157 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
  t151 = (v6164 ^ v6142)
  t152 = (v6171 * v6120)
  t153 = concat(extract<63:8>(v6111), (((v6116 == 1) ? 0x1 : 0x0) & 0x1))
  t154 = (v6178 ^ v5996)
  t155 = concat(0x0, ((v6204 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6211)
  t157 = zext<?>(v6214)
  t158 = (v5745 ^ v6224)
  t159 = (v6226 * v6224)
  t160 = (v6237 >> 0x3c)
  t161 = (v6246 >> 0x20)
  t162 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t163 = (v6255 ^ v6233)
  t164 = (v6262 * v6224)
  t165 = (v6269 ^ v5996)
  t166 = (v6291 - v6107)
  t167 = (v6307 + v6273)
  t168 = (v6309 + v6299)
  t169 = (v5447 + v2792)
  t170 = (v6325 + v5872)
  t171 = (v6333 + v6107)
  t172 = (v6317 * v6222)
  t173 = (v6341 + v6353)
  t174 = (v6355 + v6349)
  t175 = (v6397 & v6407)
  t176 = (v6432 >> 0x26)
  t177 = zext<?>(v6443)
  t178 = zext<?>(v6459)
  t179 = zext<?>(v6483)
  t180 = (v6484 << 0x26)
  t181 = (v6386 - v6499)
  t182 = (v6516 * v4922)
  t183 = (v6522 - v6499)
  t184 = (v6524 - v6518)
  t185 = (v6506 - v6518)
  t186 = (v6518 + v6499)
  t187 = (v6556 | v5284)
  t188 = (v6532 * v6558)
  t189 = (v6548 + v6565)
  t190 = (v6540 - v6565)
  t191 = (v6602 | v6222)
  t192 = (v6579 * v6620)
  t193 = (v6638 + v6571)
  t194 = (v6689 + v3120)
  t195 = (v6717 * v6719)
  t196 = (v6696 - v6721)
  t197 = (v6733 + v6725)
  t198 = (v6743 * v3021)
  t199 = (v6719 - v6721)
  t200 = (v6745 + v6721)
  t201 = (v6768 + v6778)
  t202 = (v6790 - v6778)
  t203 = (v6802 | v6222)
  t204 = (v6792 * v6811)
  t205 = (v6831 + v6782)
  t206 = (v6854 - v6514)
  t207 = (v6864 * v6704)
  t208 = (v6514 + v6866)
  t209 = (v6880 - v6870)
  t210 = (v6895 + v6887)
  t211 = (v6866 + v6905)
  t212 = (v6856 - v6909)
  t213 = concat(extract<63:8>(v6909), ((v5259 == 0) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v6909), (((v5259 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v6887), ((v5186 == 0) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v6811), 0x0)
  t217 = concat(extract<63:8>(v6887), (((v5186 == 0) ? 0x1 : 0x0) | (((v5259 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0))))
  t218 = concat(extract<63:8>(v6704), 0x12)
  t219 = concat(extract<63:8>(v6887), ((((v5186 == 0) ? 0x1 : 0x0) | (((v5259 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0))) & 0x12))
  t220 = zext<?>(v6985)
  t221 = (v6999 | v6986)
  t222 = (v6956 * v7001)
  t223 = -(v6870)
  t224 = (v6870 + v6905)
  t225 = (v7044 - v6905)
  t226 = (v7072 + v7096)
  t227 = (v7088 - v7096)
  t228 = (v7108 * v6829)
  t229 = (v7116 + v7100)
  t230 = (v7154 * v7156)
  t231 = (v7156 - v7147)
  t232 = (v7162 + v7170)
  t233 = (v7172 * v7174)
  t234 = (v7147 + v7176)
  t235 = (v7182 - v7189)
  t236 = (v7199 + v7191)
  t237 = (v7170 - v7211)
  t238 = (v7162 + v7215)
  t239 = (v7158 + v7215)
  t240 = (v7239 + v7215)
  t241 = (v7241 - v7147)
  t242 = (v7231 - v7147)
  t243 = (v7223 - v7176)
  t244 = (v7249 - v7176)
  t245 = (v7257 - v7176)
  t246 = (v7211 + v7189)
  t247 = (v7309 - v7325)
  t248 = (v7317 + v7325)
  t249 = (v7345 + v7337)
  t250 = (v7329 * v7120)
  t251 = (v7347 + v7355)
  t252 = (v7393 * v3075)
  t253 = zext<?>(v7410)
  t254 = (v7413 - v7411)
  t255 = (v7423 * v7415)
  t256 = (v7431 - v7411)
  t257 = (v7411 + v7425)
  t258 = (v7433 - v7425)
  t259 = (v7415 - v7425)
  t260 = (v7441 + v7465)
  t261 = (v7457 - v7465)
  t262 = (v7477 * v6811)
  t263 = (v7485 + v7469)
  t264 = (v7508 - v7510)
  t265 = (v7512 * v7001)
  t266 = (v7520 + v7510)
  t267 = (v7551 * v7174)
  t268 = (v7547 + v7553)
  t269 = (v7576 - v7565)
  t270 = (v7580 * v7588)
  t271 = (v7590 + v7557)
  t272 = (v7615 * v3021)
  t273 = (v7626 * v7174)
  t274 = (v7632 + v7628)
  t275 = (v7622 - v7628)
  t276 = (v7642 * v7588)
  t277 = (v7650 + v7634)
  t278 = (v7673 | v6986)
  t279 = (v7682 * v7429)
  t280 = (v7684 - v7690)
  t281 = (v7675 * v7692)
  t282 = (v7686 - v7690)
  t283 = (v7704 - v7700)
  t284 = (v7712 * v7120)
  t285 = (v7733 + v7700)
  t286 = (v7737 + v7690)
  t287 = concat(extract<63:8>(v7692), ((v5186 == 0) ? 0x1 : 0x0))
  t288 = concat(extract<63:8>(v7692), (((v5186 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0)))
  t289 = concat(extract<63:8>(v7120), ((v5259 == 0) ? 0x1 : 0x0))
  t290 = concat(extract<63:8>(v7120), (((v5259 == 0) ? 0x1 : 0x0) | (((v5186 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0))))
  t291 = concat(extract<63:8>(v7120), ((((v5259 == 0) ? 0x1 : 0x0) | (((v5186 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0))) & 0x12))
  t292 = zext<?>(v7841)
  t293 = (v7842 | v7833)
  t294 = (v7853 | v7720)
  t295 = (v7867 * v7770)
  t296 = extract<127:64>((zext<?>(v7867) * 0xffffffffffffff8b))
  t297 = (v7782 * v7860)
  t298 = (v7870 + v7874)
  t299 = (v7869 + v7766)
  t300 = (v7878 + zext<?>(v7888))
  t301 = (v7930 + v7928)
  t302 = (v7945 - v7932)
  t303 = (v7955 + v7947)
  t304 = (v7957 * v7174)
  t305 = (v7928 + v7965)
  t306 = (v7988 - v7969)
  t307 = (v7998 + v7990)
  t308 = (v8014 * v8016)
  t309 = (v8022 + v8018)
  t310 = (v8024 * v7174)
  t311 = (v8018 - v8032)
  t312 = (v8044 + v8036)
  t313 = (v8036 - v8056)
  t314 = (v8068 + v8060)
  t315 = (v8109 * v7174)
  t316 = -(v8129)
  t317 = (v8145 + v8121)
  t318 = (v7926 - v8149)
  t319 = -(v8149)
  t320 = (v8149 + v8173)
  t321 = (v8177 - v8173)
  t322 = (v8193 * v8201)
  t323 = (v8203 + v8185)
  t324 = (v8228 * v7174)
  t325 = (v8236 * v3075)
  t326 = (v8247 + v8230)
  t327 = (v8243 - v8230)
  t328 = (v8257 * v6620)
  t329 = (v8265 + v8249)
  t330 = (v8298 - v8290)
  t331 = (v8308 + v8300)
  t332 = (v7965 + v7932)
  t333 = (v8334 + v8326)
  t334 = (v8310 * v8201)
  t335 = (v8336 + v8344)
  t336 = (v8397 + v5355)
  t337 = (v8399 * v5284)
  t338 = (v8425 + v8407)
  t339 = (v8456 * v4922)
  t340 = (v8476 + v8468)
  t341 = (v8468 - v8486)
  t342 = (v8498 + v8490)
  t343 = (v8500 * v8201)
  t344 = (v8512 + v8411)
  t345 = (v8514 + v8032)
  t346 = (v8522 + v8056)
  t347 = (v8538 + v8486)
  t348 = (v8546 + v8508)
  t349 = (v8564 + v8562)
  t350 = (v8566 + v6363)
  t351 = zext<?>(v8658)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2247)
  t409 = extract<55:48>(v2247)
  t410 = extract<47:40>(v2247)
  t411 = extract<39:32>(v2247)
  t412 = extract<31:24>(v2247)
  t413 = extract<23:16>(v2247)
  t414 = extract<15:8>(v2247)
  t415 = extract<63:56>(v2058)
  t416 = extract<55:48>(v2058)
  t417 = extract<47:40>(v2058)
  t418 = extract<39:32>(v2058)
  t419 = extract<31:24>(v2058)
  t420 = extract<23:16>(v2058)
  t421 = extract<15:8>(v2058)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2805)
  t437 = extract<55:48>(v2805)
  t438 = extract<47:40>(v2805)
  t439 = extract<39:32>(v2805)
  t440 = extract<31:24>(v2805)
  t441 = extract<23:16>(v2805)
  t442 = extract<15:8>(v2805)
  t443 = extract<63:56>(v2831)
  t444 = extract<55:48>(v2831)
  t445 = extract<47:40>(v2831)
  t446 = extract<39:32>(v2831)
  t447 = extract<31:24>(v2831)
  t448 = extract<23:16>(v2831)
  t449 = extract<15:8>(v2831)
  t450 = extract<63:56>(v2899)
  t451 = extract<55:48>(v2899)
  t452 = extract<47:40>(v2899)
  t453 = extract<39:32>(v2899)
  t454 = extract<31:24>(v2899)
  t455 = extract<23:16>(v2899)
  t456 = extract<15:8>(v2899)
  t457 = extract<63:56>(v2942)
  t458 = extract<55:48>(v2942)
  t459 = extract<47:40>(v2942)
  t460 = extract<39:32>(v2942)
  t461 = extract<31:24>(v2942)
  t462 = extract<23:16>(v2942)
  t463 = extract<15:8>(v2942)
  t464 = extract<63:56>(v2967)
  t465 = extract<55:48>(v2967)
  t466 = extract<47:40>(v2967)
  t467 = extract<39:32>(v2967)
  t468 = extract<31:24>(v2967)
  t469 = extract<23:16>(v2967)
  t470 = extract<15:8>(v2967)
  t471 = extract<63:56>(v2982)
  t472 = extract<55:48>(v2982)
  t473 = extract<47:40>(v2982)
  t474 = extract<39:32>(v2982)
  t475 = extract<31:24>(v2982)
  t476 = extract<23:16>(v2982)
  t477 = extract<15:8>(v2982)
  t478 = extract<63:56>(v2995)
  t479 = extract<55:48>(v2995)
  t480 = extract<47:40>(v2995)
  t481 = extract<39:32>(v2995)
  t482 = extract<31:24>(v2995)
  t483 = extract<23:16>(v2995)
  t484 = extract<15:8>(v2995)
  t485 = extract<63:56>(v3021)
  t486 = extract<55:48>(v3021)
  t487 = extract<47:40>(v3021)
  t488 = extract<39:32>(v3021)
  t489 = extract<31:24>(v3021)
  t490 = extract<23:16>(v3021)
  t491 = extract<15:8>(v3021)
  t492 = extract<63:56>(v3034)
  t493 = extract<55:48>(v3034)
  t494 = extract<47:40>(v3034)
  t495 = extract<39:32>(v3034)
  t496 = extract<31:24>(v3034)
  t497 = extract<23:16>(v3034)
  t498 = extract<15:8>(v3034)
  t499 = extract<63:56>(v3075)
  t500 = extract<55:48>(v3075)
  t501 = extract<47:40>(v3075)
  t502 = extract<39:32>(v3075)
  t503 = extract<31:24>(v3075)
  t504 = extract<23:16>(v3075)
  t505 = extract<15:8>(v3075)
  t506 = extract<63:56>(v3120)
  t507 = extract<55:48>(v3120)
  t508 = extract<47:40>(v3120)
  t509 = extract<39:32>(v3120)
  t510 = extract<31:24>(v3120)
  t511 = extract<23:16>(v3120)
  t512 = extract<15:8>(v3120)
  t513 = extract<63:56>(v3135)
  t514 = extract<55:48>(v3135)
  t515 = extract<47:40>(v3135)
  t516 = extract<39:32>(v3135)
  t517 = extract<31:24>(v3135)
  t518 = extract<23:16>(v3135)
  t519 = extract<15:8>(v3135)
  t520 = extract<63:56>(v3759)
  t521 = extract<55:48>(v3759)
  t522 = extract<47:40>(v3759)
  t523 = extract<39:32>(v3759)
  t524 = extract<31:24>(v3759)
  t525 = extract<23:16>(v3759)
  t526 = extract<15:8>(v3759)
  t527 = extract<63:56>(v4047)
  t528 = extract<55:48>(v4047)
  t529 = extract<47:40>(v4047)
  t530 = extract<39:32>(v4047)
  t531 = extract<31:24>(v4047)
  t532 = extract<23:16>(v4047)
  t533 = extract<15:8>(v4047)
  t534 = extract<63:56>(v4786)
  t535 = extract<55:48>(v4786)
  t536 = extract<47:40>(v4786)
  t537 = extract<39:32>(v4786)
  t538 = extract<31:24>(v4786)
  t539 = extract<23:16>(v4786)
  t540 = extract<15:8>(v4786)
  t541 = extract<63:56>(v4805)
  t542 = extract<55:48>(v4805)
  t543 = extract<47:40>(v4805)
  t544 = extract<39:32>(v4805)
  t545 = extract<31:24>(v4805)
  t546 = extract<23:16>(v4805)
  t547 = extract<15:8>(v4805)
  t548 = (v4900 - v4907)
  t549 = (extract<31:0>(v4919) & extract<31:0>(v4847))
  t550 = extract<63:56>(v4922)
  t551 = extract<55:48>(v4922)
  t552 = extract<47:40>(v4922)
  t553 = extract<39:32>(v4922)
  t554 = extract<31:24>(v4921)
  t555 = extract<23:16>(v4921)
  t556 = extract<15:8>(v4921)
  t557 = ((v5115 == 0) ? 0x1 : 0x0)
  t558 = ((v5186 == 0) ? 0x1 : 0x0)
  t559 = ((v5259 == 0) ? 0x1 : 0x0)
  t560 = (extract<31:0>(v5281) & 0x1)
  t561 = extract<63:56>(v5284)
  t562 = extract<55:48>(v5284)
  t563 = extract<47:40>(v5284)
  t564 = extract<39:32>(v5284)
  t565 = extract<31:24>(v5283)
  t566 = extract<23:16>(v5283)
  t567 = extract<15:8>(v5283)
  t568 = extract<63:56>(v5355)
  t569 = extract<55:48>(v5355)
  t570 = extract<47:40>(v5355)
  t571 = extract<39:32>(v5355)
  t572 = extract<31:24>(v5355)
  t573 = extract<23:16>(v5355)
  t574 = extract<15:8>(v5355)
  t575 = extract<63:56>(v5745)
  t576 = extract<55:48>(v5745)
  t577 = extract<47:40>(v5745)
  t578 = extract<39:32>(v5745)
  t579 = extract<31:24>(v5745)
  t580 = extract<23:16>(v5745)
  t581 = extract<15:8>(v5745)
  t582 = (v6189 - v6196)
  t583 = (((v6116 == 1) ? 0x1 : 0x0) & 0x1)
  t584 = zext<?>(v6210)
  t585 = (extract<31:0>(v6208) & v6211)
  t586 = extract<63:56>(v6273)
  t587 = extract<55:48>(v6273)
  t588 = extract<47:40>(v6273)
  t589 = extract<39:32>(v6273)
  t590 = extract<31:24>(v6273)
  t591 = extract<23:16>(v6273)
  t592 = extract<15:8>(v6273)
  t593 = extract<63:56>(v6363)
  t594 = extract<55:48>(v6363)
  t595 = extract<47:40>(v6363)
  t596 = extract<39:32>(v6363)
  t597 = extract<31:24>(v6363)
  t598 = extract<23:16>(v6363)
  t599 = extract<15:8>(v6363)
  t600 = extract<31:0>(v6434)
  t601 = (extract<31:0>(v6434) + zext<?>(v6453))
  t602 = (v6459 - (v6443 + zext<?>(v6477)))
  t603 = extract<63:56>(v6620)
  t604 = extract<55:48>(v6620)
  t605 = extract<47:40>(v6620)
  t606 = extract<39:32>(v6620)
  t607 = extract<31:24>(v6620)
  t608 = extract<23:16>(v6620)
  t609 = extract<15:8>(v6620)
  t610 = extract<63:56>(v6642)
  t611 = extract<55:48>(v6642)
  t612 = extract<47:40>(v6642)
  t613 = extract<39:32>(v6642)
  t614 = extract<31:24>(v6642)
  t615 = extract<23:16>(v6642)
  t616 = extract<15:8>(v6642)
  t617 = extract<63:56>(v6569)
  t618 = extract<55:48>(v6569)
  t619 = extract<47:40>(v6569)
  t620 = extract<39:32>(v6569)
  t621 = extract<31:24>(v6569)
  t622 = extract<23:16>(v6569)
  t623 = extract<15:8>(v6569)
  t624 = extract<63:56>(v6745)
  t625 = extract<55:48>(v6745)
  t626 = extract<47:40>(v6745)
  t627 = extract<39:32>(v6745)
  t628 = extract<31:24>(v6745)
  t629 = extract<23:16>(v6745)
  t630 = extract<15:8>(v6745)
  t631 = extract<63:56>(v6811)
  t632 = extract<55:48>(v6811)
  t633 = extract<47:40>(v6811)
  t634 = extract<39:32>(v6811)
  t635 = extract<31:24>(v6811)
  t636 = extract<23:16>(v6811)
  t637 = extract<15:8>(v6811)
  t638 = extract<63:56>(v6835)
  t639 = extract<55:48>(v6835)
  t640 = extract<47:40>(v6835)
  t641 = extract<39:32>(v6835)
  t642 = extract<31:24>(v6835)
  t643 = extract<23:16>(v6835)
  t644 = extract<15:8>(v6835)
  t645 = ((((v5186 == 0) ? 0x1 : 0x0) | (((v5259 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0))) & 0x12)
  t646 = zext<?>(v6984)
  t647 = extract<63:56>(v6986)
  t648 = extract<55:48>(v6986)
  t649 = extract<47:40>(v6986)
  t650 = extract<39:32>(v6986)
  t651 = extract<31:24>(v6985)
  t652 = extract<23:16>(v6985)
  t653 = extract<15:8>(v6985)
  t654 = extract<63:56>(v7001)
  t655 = extract<55:48>(v7001)
  t656 = extract<47:40>(v7001)
  t657 = extract<39:32>(v7001)
  t658 = extract<31:24>(v7001)
  t659 = extract<23:16>(v7001)
  t660 = extract<15:8>(v7001)
  t661 = extract<63:56>(v7025)
  t662 = extract<55:48>(v7025)
  t663 = extract<47:40>(v7025)
  t664 = extract<39:32>(v7025)
  t665 = extract<31:24>(v7025)
  t666 = extract<23:16>(v7025)
  t667 = extract<15:8>(v7025)
  t668 = extract<63:56>(v7122)
  t669 = extract<55:48>(v7122)
  t670 = extract<47:40>(v7122)
  t671 = extract<39:32>(v7122)
  t672 = extract<31:24>(v7122)
  t673 = extract<23:16>(v7122)
  t674 = extract<15:8>(v7122)
  t675 = extract<63:56>(v7359)
  t676 = extract<55:48>(v7359)
  t677 = extract<47:40>(v7359)
  t678 = extract<39:32>(v7359)
  t679 = extract<31:24>(v7359)
  t680 = extract<23:16>(v7359)
  t681 = extract<15:8>(v7359)
  t682 = extract<63:56>(v7378)
  t683 = extract<55:48>(v7378)
  t684 = extract<47:40>(v7378)
  t685 = extract<39:32>(v7378)
  t686 = extract<31:24>(v7378)
  t687 = extract<23:16>(v7378)
  t688 = extract<15:8>(v7378)
  t689 = extract<63:56>(v7395)
  t690 = extract<55:48>(v7395)
  t691 = extract<47:40>(v7395)
  t692 = extract<39:32>(v7395)
  t693 = extract<31:24>(v7395)
  t694 = extract<23:16>(v7395)
  t695 = extract<15:8>(v7395)
  t696 = extract<31:0>(v7395)
  t697 = extract<63:56>(v7489)
  t698 = extract<55:48>(v7489)
  t699 = extract<47:40>(v7489)
  t700 = extract<39:32>(v7489)
  t701 = extract<31:24>(v7489)
  t702 = extract<23:16>(v7489)
  t703 = extract<15:8>(v7489)
  t704 = extract<63:56>(v7524)
  t705 = extract<55:48>(v7524)
  t706 = extract<47:40>(v7524)
  t707 = extract<39:32>(v7524)
  t708 = extract<31:24>(v7524)
  t709 = extract<23:16>(v7524)
  t710 = extract<15:8>(v7524)
  t711 = extract<63:56>(v7594)
  t712 = extract<55:48>(v7594)
  t713 = extract<47:40>(v7594)
  t714 = extract<39:32>(v7594)
  t715 = extract<31:24>(v7594)
  t716 = extract<23:16>(v7594)
  t717 = extract<15:8>(v7594)
  t718 = extract<63:56>(v7654)
  t719 = extract<55:48>(v7654)
  t720 = extract<47:40>(v7654)
  t721 = extract<39:32>(v7654)
  t722 = extract<31:24>(v7654)
  t723 = extract<23:16>(v7654)
  t724 = extract<15:8>(v7654)
  t725 = extract<63:56>(v7120)
  t726 = extract<55:48>(v7120)
  t727 = extract<47:40>(v7120)
  t728 = extract<39:32>(v7120)
  t729 = extract<31:24>(v6214)
  t730 = extract<23:16>(v6214)
  t731 = extract<15:8>(v6214)
  t732 = extract<63:56>(v7745)
  t733 = extract<55:48>(v7745)
  t734 = extract<47:40>(v7745)
  t735 = extract<39:32>(v7745)
  t736 = extract<31:24>(v7745)
  t737 = extract<23:16>(v7745)
  t738 = extract<15:8>(v7745)
  t739 = ((((v5259 == 0) ? 0x1 : 0x0) | (((v5186 == 0) ? 0x1 : 0x0) | ((v5115 == 0) ? 0x1 : 0x0))) & 0x12)
  t740 = zext<?>(v7840)
  t741 = extract<63:56>(v7886)
  t742 = extract<55:48>(v7886)
  t743 = extract<47:40>(v7886)
  t744 = extract<39:32>(v7886)
  t745 = extract<31:24>(v7886)
  t746 = extract<23:16>(v7886)
  t747 = extract<15:8>(v7886)
  t748 = extract<63:56>(v7894)
  t749 = extract<55:48>(v7894)
  t750 = extract<47:40>(v7894)
  t751 = extract<39:32>(v7894)
  t752 = extract<31:24>(v7894)
  t753 = extract<23:16>(v7894)
  t754 = extract<15:8>(v7894)
  t755 = extract<63:56>(v7932)
  t756 = extract<55:48>(v7932)
  t757 = extract<47:40>(v7932)
  t758 = extract<39:32>(v7932)
  t759 = extract<31:24>(v7932)
  t760 = extract<23:16>(v7932)
  t761 = extract<15:8>(v7932)
  t762 = extract<63:56>(v7969)
  t763 = extract<55:48>(v7969)
  t764 = extract<47:40>(v7969)
  t765 = extract<39:32>(v7969)
  t766 = extract<31:24>(v7969)
  t767 = extract<23:16>(v7969)
  t768 = extract<15:8>(v7969)
  t769 = extract<63:56>(v8207)
  t770 = extract<55:48>(v8207)
  t771 = extract<47:40>(v8207)
  t772 = extract<39:32>(v8207)
  t773 = extract<31:24>(v8207)
  t774 = extract<23:16>(v8207)
  t775 = extract<15:8>(v8207)
  t776 = extract<63:56>(v8269)
  t777 = extract<55:48>(v8269)
  t778 = extract<47:40>(v8269)
  t779 = extract<39:32>(v8269)
  t780 = extract<31:24>(v8269)
  t781 = extract<23:16>(v8269)
  t782 = extract<15:8>(v8269)
  t783 = extract<63:56>(v8348)
  t784 = extract<55:48>(v8348)
  t785 = extract<47:40>(v8348)
  t786 = extract<39:32>(v8348)
  t787 = extract<31:24>(v8348)
  t788 = extract<23:16>(v8348)
  t789 = extract<15:8>(v8348)
  t790 = extract<63:56>(v8433)
  t791 = extract<55:48>(v8433)
  t792 = extract<47:40>(v8433)
  t793 = extract<39:32>(v8433)
  t794 = extract<31:24>(v8433)
  t795 = extract<23:16>(v8433)
  t796 = extract<15:8>(v8433)
  t797 = concat(v7914, v7915, v7916, v7917, v7918, v7919, v7920, v7921, v7903, v7904, v7905, v7906, v7907, v7908, v7909, v7910)
  t798 = extract<31:24>((concat(v3774, v3775, v3776, v8798) + extract<31:0>(v8663)))
  t799 = extract<23:16>((concat(v3774, v3775, v3776, v8798) + extract<31:0>(v8663)))
  t800 = extract<15:8>((concat(v3774, v3775, v3776, v8798) + extract<31:0>(v8663)))
  t801 = (concat(v3774, v3775, v3776, v8798) + extract<31:0>(v8663))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181644fc6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fd5113: mov rbp, rsp
    rbp = v2770;

    // 0x180fd511d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180fd5125: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180fd512e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180fd513a: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180fd5143: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180fd5180: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180fd5199: mov rcx, r8
    rcx = v2920;

    // 0x180fd51ac: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180fd51b8: imul rdx, rsi
    rdx = v2934;

    // 0x180fd51bf: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180fd51cb: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180fd51d3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180fd51e2: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x180fd5200: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180fd520f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180fd523c: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180fd5244: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180fd5257: mov r10, qword ptr [r12 + 0x38]
    r10 = v2050;

    // 0x180fd5278: mov rdx, rsi
    rdx = v3021;

    // 0x180fd527b: imul rdx, rax
    rdx = t1;

    // 0x180fd5283: add r10, rdx
    r10 = t2;

    // 0x180fd528a: mov rax, r15
    rax = v3073;

    // 0x180fd52a4: imul rax, r10
    rax = v3156;

    // 0x180fd52a8: mov rdx, r10
    rdx = v3181;

    // 0x180fd52b9: mov r13, r15
    r13 = v3073;

    // 0x180fd52c6: mov rax, r15
    rax = v3073;

    // 0x180fd52de: add r10, r11
    r10 = v3254;

    // 0x180fd52e1: imul r10, rdx
    r10 = v3262;

    // 0x180fd5301: add r10, r11
    r10 = v3319;

    // 0x180fd530b: imul r10, rdx
    r10 = v3327;

    // 0x180fd5327: add r11, rax
    r11 = v3393;

    // 0x180fd532a: imul r11, rdx
    r11 = v3401;

    // 0x180fd532e: mov r13, rdx
    r13 = v3187;

    // 0x180fd536d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2886;

    // 0x180fd5371: imul rcx, rdi
    rcx = v3465;

    // 0x180fd53ac: mov rdx, rbx
    rdx = v2995;

    // 0x180fd53af: sub rdx, r10
    rdx = t3;

    // 0x180fd53b2: imul r11, rsi
    r11 = v3519;

    // 0x180fd53b6: mov rbx, rsi
    rbx = v3496;

    // 0x180fd53b9: sub rdx, r11
    rdx = t4;

    // 0x180fd53c6: add r10, rdx
    r10 = t5;

    // 0x180fd53d2: imul r10, r13
    r10 = v3561;

    // 0x180fd53d6: add rax, r10
    rax = t6;

    // 0x180fd53f9: sub rcx, r12
    rcx = v3642;

    // 0x180fd5409: imul rdx, rdi
    rdx = v3659;

    // 0x180fd540d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3021;

    // 0x180fd5414: sub rcx, r12
    rcx = v3671;

    // 0x180fd5417: sub rcx, rdx
    rcx = t7;

    // 0x180fd541a: sub r15, r12
    r15 = v3073;

    // 0x180fd5427: add rdx, r12
    rdx = v3667;

    // 0x180fd5431: imul rcx, rsi
    rcx = v3681;

    // 0x180fd5435: add rdx, rcx
    rdx = t8;

    // 0x180fd5438: sub r15, rcx
    r15 = t9;

    // 0x180fd543b: imul r15, r13
    r15 = v3747;

    // 0x180fd543f: add r15, rdx
    r15 = t10;

    // 0x180fd5460: mov rcx, r8
    rcx = v3789;

    // 0x180fd5473: imul rdx, rdi
    rdx = v3809;

    // 0x180fd54a0: mov rcx, r8
    rcx = v3789;

    // 0x180fd54bb: imul rdx, rcx
    rdx = v3881;

    // 0x180fd54e1: mov rdx, r8
    rdx = v3789;

    // 0x180fd54f4: imul r10, rcx
    r10 = v3945;

    // 0x180fd5520: mov rdx, r8
    rdx = v3789;

    // 0x180fd5533: imul r10, rcx
    r10 = v4009;

    // 0x180fd5547: mov r12, qword ptr [rbp - 0x90]
    r12 = v3075;

    // 0x180fd554e: imul r12, rdx
    r12 = t11;

    // 0x180fd555c: add r12, qword ptr [rdx + rax]
    r12 = t12;

    // 0x180fd5574: mov rdx, r8
    rdx = v3789;

    // 0x180fd5587: imul r10, rcx
    r10 = v4087;

    // 0x180fd55b0: mov rdx, r8
    rdx = v3789;

    // 0x180fd55c3: imul r10, rcx
    r10 = v4151;

    // 0x180fd55da: mov r10, r8
    r10 = v3789;

    // 0x180fd55ed: imul r11, rcx
    r11 = v4200;

    // 0x180fd560f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3008;

    // 0x180fd563c: mov rdx, r8
    rdx = v3789;

    // 0x180fd564f: imul r10, rcx
    r10 = v4282;

    // 0x180fd567b: mov rdx, r8
    rdx = v3789;

    // 0x180fd569b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2818;

    // 0x180fd56a8: imul r10, rcx
    r10 = v4346;

    // 0x180fd56cc: imul rdx, r13
    rdx = v4403;

    // 0x180fd5705: imul r8, rcx
    r8 = v4484;

    // 0x180fd5715: add rax, rdx
    rax = v4512;

    // 0x180fd5718: imul rax, r13
    rax = v4528;

    // 0x180fd5729: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2942;

    // 0x180fd572d: mov r8, rdi
    r8 = v4550;

    // 0x180fd5730: xor r8, rdx
    r8 = t13;

    // 0x180fd5733: imul r8, rdx
    r8 = t14;

    // 0x180fd5737: mov rcx, r8
    rcx = v4561;

    // 0x180fd573a: shr rcx, 0x3c
    rcx = t15;

    // 0x180fd573e: mov rax, r8
    rax = v4561;

    // 0x180fd5741: shr rax, 0x20
    rax = t16;

    // 0x180fd5745: shr rax, cl
    rax = t17;

    // 0x180fd5752: mov r11, rdi
    r11 = v4550;

    // 0x180fd5755: xor r11, r9
    r11 = t18;

    // 0x180fd5758: imul r11, r9
    r11 = t19;

    // 0x180fd575c: mov rcx, r11
    rcx = v4601;

    // 0x180fd575f: shr rcx, 0x3c
    rcx = t20;

    // 0x180fd5763: mov rsi, r11
    rsi = v4601;

    // 0x180fd5766: shr rsi, 0x20
    rsi = t21;

    // 0x180fd576a: shr rsi, cl
    rsi = t22;

    // 0x180fd576d: xor rax, r8
    rax = t23;

    // 0x180fd5770: imul rax, rdx
    rax = t24;

    // 0x180fd5774: xor rsi, r11
    rsi = t25;

    // 0x180fd5777: imul rsi, r9
    rsi = t26;

    // 0x180fd5785: mov r9, rdi
    r9 = v4550;

    // 0x180fd5788: xor r9, r8
    r9 = t27;

    // 0x180fd578b: imul r9, r8
    r9 = t28;

    // 0x180fd578f: mov rcx, r9
    rcx = v4663;

    // 0x180fd5792: shr rcx, 0x3c
    rcx = t29;

    // 0x180fd5796: mov rdx, r9
    rdx = v4663;

    // 0x180fd5799: shr rdx, 0x20
    rdx = t30;

    // 0x180fd579d: shr rdx, cl
    rdx = t31;

    // 0x180fd57a0: xor rdx, r9
    rdx = t32;

    // 0x180fd57a3: imul rdx, r8
    rdx = t33;

    // 0x180fd57a7: xor rdx, rax
    rdx = t34;

    // 0x180fd57b4: mov r9, rdi
    r9 = v4550;

    // 0x180fd57b7: xor r9, r8
    r9 = t35;

    // 0x180fd57ba: imul r9, r8
    r9 = t36;

    // 0x180fd57be: mov rcx, r9
    rcx = v4721;

    // 0x180fd57c1: shr rcx, 0x3c
    rcx = t37;

    // 0x180fd57c5: mov r11, r9
    r11 = v4721;

    // 0x180fd57c8: shr r11, 0x20
    r11 = t38;

    // 0x180fd57cc: shr r11, cl
    r11 = t39;

    // 0x180fd57d9: xor rcx, rdx
    rcx = t40;

    // 0x180fd57dc: xor r11, r9
    r11 = t41;

    // 0x180fd57df: imul r11, r8
    r11 = t42;

    // 0x180fd57e3: xor r11, rax
    r11 = t43;

    // 0x180fd57f0: xor r9, r11
    r9 = t44;

    // 0x180fd57f3: add rbx, qword ptr [rbp - 0x38]
    rbx = t45;

    // 0x180fd57fe: xor rsi, rax
    rsi = t46;

    // 0x180fd580f: add r8, rsi
    r8 = t47;

    // 0x180fd5814: or r9, rcx
    r9 = t48;

    // 0x180fd5817: sete dl
    rdx = t49;

    // 0x180fd5824: mov rsi, rdi
    rsi = v4550;

    // 0x180fd5827: xor rsi, r9
    rsi = t50;

    // 0x180fd582a: imul rsi, r9
    rsi = t51;

    // 0x180fd582e: mov rcx, rsi
    rcx = v4860;

    // 0x180fd5831: shr rcx, 0x3c
    rcx = t52;

    // 0x180fd5835: mov r11, rsi
    r11 = v4860;

    // 0x180fd5838: shr r11, 0x20
    r11 = t53;

    // 0x180fd583c: shr r11, cl
    r11 = t54;

    // 0x180fd583f: xor r11, rsi
    r11 = t55;

    // 0x180fd5842: imul r11, r9
    r11 = t56;

    // 0x180fd5846: xor r11, rax
    r11 = t57;

    // 0x180fd585b: sete al
    rax = t58;

    // 0x180fd585e: and eax, edx
    rax = t59;

    // 0x180fd5860: mov r15, rax
    r15 = v4922;

    // 0x180fd5871: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2967;

    // 0x180fd5875: mov rdi, rsi
    rdi = v4944;

    // 0x180fd5878: xor rdi, rax
    rdi = t60;

    // 0x180fd587b: imul rdi, rax
    rdi = t61;

    // 0x180fd587f: mov rcx, rdi
    rcx = v4955;

    // 0x180fd5882: shr rcx, 0x3c
    rcx = t62;

    // 0x180fd5886: mov rdx, rdi
    rdx = v4955;

    // 0x180fd5889: shr rdx, 0x20
    rdx = t63;

    // 0x180fd588d: shr rdx, cl
    rdx = t64;

    // 0x180fd589a: mov r11, rsi
    r11 = v4944;

    // 0x180fd589d: xor r11, r9
    r11 = t65;

    // 0x180fd58a0: imul r11, r9
    r11 = t66;

    // 0x180fd58a4: mov rcx, r11
    rcx = v4995;

    // 0x180fd58a7: shr rcx, 0x3c
    rcx = t67;

    // 0x180fd58ab: mov rbx, r11
    rbx = v4995;

    // 0x180fd58ae: shr rbx, 0x20
    rbx = t68;

    // 0x180fd58b2: shr rbx, cl
    rbx = t69;

    // 0x180fd58b5: xor rdx, rdi
    rdx = t70;

    // 0x180fd58b8: imul rdx, rax
    rdx = t71;

    // 0x180fd58bc: xor rbx, r11
    rbx = t72;

    // 0x180fd58bf: imul rbx, r9
    rbx = t73;

    // 0x180fd58c3: imul r8, r15
    r8 = t74;

    // 0x180fd58c7: mov r13, r14
    r13 = v2844;

    // 0x180fd58d5: mov r10, qword ptr [rbp - 0x10]
    r10 = v2886;

    // 0x180fd58ea: sub rax, r8
    rax = t75;

    // 0x180fd58ed: imul rax, rcx
    rax = v5089;

    // 0x180fd58f1: xor rbx, rdx
    rbx = t76;

    // 0x180fd58fe: xor rdi, rbx
    rdi = t77;

    // 0x180fd590f: mov r11, rsi
    r11 = v4944;

    // 0x180fd5912: xor r11, r9
    r11 = t78;

    // 0x180fd5915: imul r11, r9
    r11 = t79;

    // 0x180fd5919: mov rcx, r11
    rcx = v5132;

    // 0x180fd591c: shr rcx, 0x3c
    rcx = t80;

    // 0x180fd5920: mov rbx, r11
    rbx = v5132;

    // 0x180fd5923: shr rbx, 0x20
    rbx = t81;

    // 0x180fd5927: shr rbx, cl
    rbx = t82;

    // 0x180fd592a: xor rbx, r11
    rbx = t83;

    // 0x180fd592d: imul rbx, r9
    rbx = t84;

    // 0x180fd5931: xor rbx, rdx
    rbx = t85;

    // 0x180fd593e: xor r9, rbx
    r9 = t86;

    // 0x180fd594f: mov rbx, rsi
    rbx = v4944;

    // 0x180fd5952: mov r15, rsi
    r15 = v4944;

    // 0x180fd5955: xor rbx, r11
    rbx = t87;

    // 0x180fd5958: imul rbx, r11
    rbx = t88;

    // 0x180fd595c: mov rcx, rbx
    rcx = v5205;

    // 0x180fd595f: shr rcx, 0x3c
    rcx = t89;

    // 0x180fd5963: mov r14, rbx
    r14 = v5205;

    // 0x180fd5966: shr r14, 0x20
    r14 = t90;

    // 0x180fd596a: shr r14, cl
    r14 = t91;

    // 0x180fd596d: xor r14, rbx
    r14 = t92;

    // 0x180fd5970: imul r14, r11
    r14 = t93;

    // 0x180fd5974: xor r14, rdx
    r14 = t94;

    // 0x180fd5981: xor rcx, r14
    rcx = t95;

    // 0x180fd5988: or r9, rdi
    r9 = t96;

    // 0x180fd598b: or r9, rcx
    r9 = t97;

    // 0x180fd5993: sete cl
    rcx = t98;

    // 0x180fd5996: and ecx, r10d
    rcx = t99;

    // 0x180fd5999: mov r9, rcx
    r9 = v5284;

    // 0x180fd59ad: mov rdi, r15
    rdi = v5196;

    // 0x180fd59b0: xor rdi, rsi
    rdi = t100;

    // 0x180fd59b3: imul rdi, rsi
    rdi = t101;

    // 0x180fd59b7: mov rcx, rdi
    rcx = v5315;

    // 0x180fd59ba: shr rcx, 0x3c
    rcx = t102;

    // 0x180fd59be: mov r11, rdi
    r11 = v5315;

    // 0x180fd59c1: shr r11, 0x20
    r11 = t103;

    // 0x180fd59c5: shr r11, cl
    r11 = t104;

    // 0x180fd59c8: xor r11, rdi
    r11 = t105;

    // 0x180fd59cb: imul r11, rsi
    r11 = t106;

    // 0x180fd59cf: xor r11, rdx
    r11 = t107;

    // 0x180fd59d9: add rax, r8
    rax = t108;

    // 0x180fd59dc: mov rcx, r11
    rcx = v5355;

    // 0x180fd59df: sub rcx, rax
    rcx = t109;

    // 0x180fd59ec: add rbx, rcx
    rbx = t110;

    // 0x180fd59f9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3073;

    // 0x180fd5a00: mov rdi, r8
    rdi = v5403;

    // 0x180fd5a03: xor rdi, rsi
    rdi = v5401;

    // 0x180fd5a0a: mov rcx, rdi
    rcx = v5414;

    // 0x180fd5a11: mov rdx, rdi
    rdx = v5414;

    // 0x180fd5a1b: imul rbx, r9
    rbx = t111;

    // 0x180fd5a1f: add rbx, rax
    rbx = t112;

    // 0x180fd5a33: mov rdi, r8
    rdi = v5403;

    // 0x180fd5a36: xor rdi, rsi
    rdi = v5466;

    // 0x180fd5a3d: mov rcx, rdi
    rcx = v5477;

    // 0x180fd5a44: mov rax, rdi
    rax = v5477;

    // 0x180fd5a4b: shr rax, cl
    rax = v5492;

    // 0x180fd5a62: mov rdi, r8
    rdi = v5403;

    // 0x180fd5a65: mov r11, r8
    r11 = v5403;

    // 0x180fd5a68: xor rdi, rsi
    rdi = v5524;

    // 0x180fd5a6f: mov rcx, rdi
    rcx = v5537;

    // 0x180fd5a76: mov r8, rdi
    r8 = v5537;

    // 0x180fd5aa7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3496;

    // 0x180fd5ab1: mov rdi, rbx
    rdi = v5447;

    // 0x180fd5ab4: neg rdi
    rdi = t113;

    // 0x180fd5ac1: sub rsi, rbx
    rsi = t114;

    // 0x180fd5acc: imul rsi, r8
    rsi = v5625;

    // 0x180fd5ae0: mov r9, r11
    r9 = v5528;

    // 0x180fd5ae3: mov r14, r11
    r14 = v5528;

    // 0x180fd5ae6: xor r9, r8
    r9 = v5659;

    // 0x180fd5aed: mov rcx, r9
    rcx = v5672;

    // 0x180fd5af4: mov r11, r9
    r11 = v5672;

    // 0x180fd5b25: mov r10, qword ptr [rcx + r12]
    r10 = v3759;

    // 0x180fd5b37: mov r9, r14
    r9 = v5663;

    // 0x180fd5b3a: xor r9, r8
    r9 = v5749;

    // 0x180fd5b41: mov rcx, r9
    rcx = v5760;

    // 0x180fd5b48: mov r11, r9
    r11 = v5760;

    // 0x180fd5b5c: mov rcx, r11
    rcx = v5800;

    // 0x180fd5b73: mov r11, rdi
    r11 = v5615;

    // 0x180fd5b76: sub r11, rsi
    r11 = t115;

    // 0x180fd5b86: add rax, r11
    rax = t116;

    // 0x180fd5b8d: add rsi, rax
    rsi = v5646;

    // 0x180fd5b90: sub rdi, rsi
    rdi = t117;

    // 0x180fd5b9d: mov r14, r10
    r14 = v5745;

    // 0x180fd5ba0: xor r14, r9
    r14 = t118;

    // 0x180fd5ba3: imul r14, r9
    r14 = t119;

    // 0x180fd5ba7: mov rcx, r14
    rcx = v5899;

    // 0x180fd5baa: shr rcx, 0x3c
    rcx = t120;

    // 0x180fd5bae: mov r8, r14
    r8 = v5899;

    // 0x180fd5bb1: shr r8, 0x20
    r8 = t121;

    // 0x180fd5bb5: shr r8, cl
    r8 = t122;

    // 0x180fd5bc2: add rdx, rdi
    rdx = t123;

    // 0x180fd5bc5: xor r8, r14
    r8 = t124;

    // 0x180fd5bc8: imul r8, r9
    r8 = t125;

    // 0x180fd5bd6: mov r9, r10
    r9 = v5745;

    // 0x180fd5bd9: xor r9, rdi
    r9 = t126;

    // 0x180fd5bdc: imul r9, rdi
    r9 = t127;

    // 0x180fd5be0: mov rcx, r9
    rcx = v5960;

    // 0x180fd5be3: shr rcx, 0x3c
    rcx = t128;

    // 0x180fd5be7: mov r15, r9
    r15 = v5960;

    // 0x180fd5bea: shr r15, 0x20
    r15 = t129;

    // 0x180fd5bee: shr r15, cl
    r15 = t130;

    // 0x180fd5bf1: xor r15, r9
    r15 = t131;

    // 0x180fd5bf4: imul r15, rdi
    r15 = t132;

    // 0x180fd5bf8: xor r8, r15
    r8 = t133;

    // 0x180fd5c05: mov r9, r10
    r9 = v5745;

    // 0x180fd5c08: xor r9, rdi
    r9 = t134;

    // 0x180fd5c0b: imul r9, rdi
    r9 = t135;

    // 0x180fd5c0f: mov rcx, r9
    rcx = v6018;

    // 0x180fd5c12: shr rcx, 0x3c
    rcx = t136;

    // 0x180fd5c16: mov r14, r9
    r14 = v6018;

    // 0x180fd5c19: shr r14, 0x20
    r14 = t137;

    // 0x180fd5c1d: shr r14, cl
    r14 = t138;

    // 0x180fd5c2a: xor rcx, r8
    rcx = t139;

    // 0x180fd5c2d: xor r14, r9
    r14 = t140;

    // 0x180fd5c30: imul r14, rdi
    r14 = t141;

    // 0x180fd5c34: xor r14, r15
    r14 = t142;

    // 0x180fd5c41: xor rdi, r14
    rdi = t143;

    // 0x180fd5c47: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3413;

    // 0x180fd5c5c: imul rdx, r8
    rdx = v5930;

    // 0x180fd5c60: or rdi, rcx
    rdi = t144;

    // 0x180fd5c63: sete dil
    rdi = t145;

    // 0x180fd5c71: mov r9, r10
    r9 = v5745;

    // 0x180fd5c7b: xor r9, r8
    r9 = t146;

    // 0x180fd5c7e: imul r9, r8
    r9 = t147;

    // 0x180fd5c82: mov rcx, r9
    rcx = v6142;

    // 0x180fd5c85: shr rcx, 0x3c
    rcx = t148;

    // 0x180fd5c89: mov r14, r9
    r14 = v6142;

    // 0x180fd5c8c: shr r14, 0x20
    r14 = t149;

    // 0x180fd5c90: shr r14, cl
    r14 = t150;

    // 0x180fd5c93: xor r14, r9
    r14 = t151;

    // 0x180fd5c96: imul r14, r8
    r14 = t152;

    // 0x180fd5c9a: and dil, r12b
    rdi = t153;

    // 0x180fd5c9d: xor r14, r15
    r14 = t154;

    // 0x180fd5cb3: sete r8b
    r8 = t155;

    // 0x180fd5cb7: movzx ecx, dil
    rcx = t156;

    // 0x180fd5cbb: and r8d, ecx
    r8 = t157;

    // 0x180fd5cbe: mov r14, r8
    r14 = v6215;

    // 0x180fd5ccb: xor r10, rdi
    r10 = t158;

    // 0x180fd5cce: imul r10, rdi
    r10 = t159;

    // 0x180fd5cd2: mov rcx, r10
    rcx = v6233;

    // 0x180fd5cd5: shr rcx, 0x3c
    rcx = t160;

    // 0x180fd5cd9: mov r8, r10
    r8 = v6233;

    // 0x180fd5cdc: shr r8, 0x20
    r8 = t161;

    // 0x180fd5ce0: shr r8, cl
    r8 = t162;

    // 0x180fd5ce3: xor r8, r10
    r8 = t163;

    // 0x180fd5ce6: imul r8, rdi
    r8 = t164;

    // 0x180fd5cea: xor r8, r15
    r8 = t165;

    // 0x180fd5cf4: sub r11, rax
    r11 = v5842;

    // 0x180fd5cf7: sub r11, rdx
    r11 = t166;

    // 0x180fd5d04: add rax, r8
    rax = t167;

    // 0x180fd5d07: add rax, r11
    rax = t168;

    // 0x180fd5d0a: add rbx, qword ptr [rbp - 0x78]
    rbx = t169;

    // 0x180fd5d0e: add rbx, rsi
    rbx = t170;

    // 0x180fd5d11: add rbx, rdx
    rbx = t171;

    // 0x180fd5d14: imul rax, r14
    rax = t172;

    // 0x180fd5d22: add rbx, rcx
    rbx = t173;

    // 0x180fd5d25: add rbx, rax
    rbx = t174;

    // 0x180fd5d2f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3103;

    // 0x180fd5d33: mov rax, rsi
    rax = v6382;

    // 0x180fd5d36: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x180fd5d3a: or rax, r8
    rax = v6386;

    // 0x180fd5d3d: lea rcx, [rsi + r8]
    rcx = v6386;

    // 0x180fd5d41: mov rdx, rcx
    rdx = v6395;

    // 0x180fd5d51: mov rdi, rsi
    rdi = v6382;

    // 0x180fd5d57: and rdx, rax
    rdx = t175;

    // 0x180fd5d5e: mov r9, r8
    r9 = v6386;

    // 0x180fd5d61: shr r9, 0x26
    r9 = t176;

    // 0x180fd5d68: or r11d, r9d
    r11 = t177;

    // 0x180fd5d6e: adc esi, r9d
    rsi = t178;

    // 0x180fd5d77: sbb esi, r11d
    rsi = t179;

    // 0x180fd5d7a: shl rsi, 0x26
    rsi = t180;

    // 0x180fd5d7e: or rsi, rcx
    rsi = v6492;

    // 0x180fd5d81: sub r8, rsi
    r8 = t181;

    // 0x180fd5d84: mov rdi, rsi
    rdi = v6499;

    // 0x180fd5d87: mov rax, r8
    rax = v6506;

    // 0x180fd5d8a: imul rax, qword ptr [rbp - 0x28]
    rax = t182;

    // 0x180fd5d8f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4117;

    // 0x180fd5d93: sub rcx, rsi
    rcx = t183;

    // 0x180fd5d96: sub rcx, rax
    rcx = t184;

    // 0x180fd5d99: sub r8, rax
    r8 = t185;

    // 0x180fd5d9c: add rax, rsi
    rax = t186;

    // 0x180fd5d9f: mov r12, qword ptr [rbp - 0x68]
    r12 = v5069;

    // 0x180fd5da3: or r12, qword ptr [rbp - 0xb8]
    r12 = t187;

    // 0x180fd5daa: imul rcx, r12
    rcx = t188;

    // 0x180fd5dae: mov rdx, r12
    rdx = v6558;

    // 0x180fd5db1: add rax, rcx
    rax = t189;

    // 0x180fd5db4: sub r8, rcx
    r8 = t190;

    // 0x180fd5db7: mov r15, qword ptr [rbp - 0x10]
    r15 = v5633;

    // 0x180fd5dbb: mov rcx, r15
    rcx = v6587;

    // 0x180fd5dbe: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6094;

    // 0x180fd5dc8: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5822;

    // 0x180fd5dcf: or rcx, r10
    rcx = v6593;

    // 0x180fd5dd6: or rcx, r14
    rcx = t191;

    // 0x180fd5ddd: imul r8, rcx
    r8 = t192;

    // 0x180fd5de1: add r8, rax
    r8 = t193;

    // 0x180fd5de4: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x180fd5dfb: mov r11, r13
    r11 = v5050;

    // 0x180fd5e05: add rax, qword ptr [rbp - 0x38]
    rax = t194;

    // 0x180fd5e09: mov rbx, rdx
    rbx = v6569;

    // 0x180fd5e10: mov rcx, rdx
    rcx = v6569;

    // 0x180fd5e13: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3135;

    // 0x180fd5e17: imul rcx, rdx
    rcx = t195;

    // 0x180fd5e1b: sub rax, rcx
    rax = t196;

    // 0x180fd5e28: add r9, rax
    r9 = t197;

    // 0x180fd5e35: imul rax, qword ptr [rbp - 0x88]
    rax = t198;

    // 0x180fd5e41: sub rdx, rcx
    rdx = t199;

    // 0x180fd5e44: add rax, rcx
    rax = t200;

    // 0x180fd5e47: mov r8, r15
    r8 = v6587;

    // 0x180fd5e4a: imul r9, r15
    r9 = v6735;

    // 0x180fd5e4e: add rax, r9
    rax = t201;

    // 0x180fd5e51: mov rcx, rdx
    rcx = v6760;

    // 0x180fd5e54: sub rcx, r9
    rcx = t202;

    // 0x180fd5e57: mov rdx, r10
    rdx = v6600;

    // 0x180fd5e5a: or rdx, rsi
    rdx = v6591;

    // 0x180fd5e5d: mov r13, rsi
    r13 = v6591;

    // 0x180fd5e60: or rdx, r14
    rdx = t203;

    // 0x180fd5e67: mov r15, r14
    r15 = v6222;

    // 0x180fd5e6a: imul rcx, rdx
    rcx = t204;

    // 0x180fd5e6e: add rcx, rax
    rcx = t205;

    // 0x180fd5e76: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2831;

    // 0x180fd5e7a: sub rsi, rdi
    rsi = t206;

    // 0x180fd5e7d: mov rcx, rsi
    rcx = v6856;

    // 0x180fd5e80: imul rcx, rbx
    rcx = t207;

    // 0x180fd5e84: add rdi, rcx
    rdi = t208;

    // 0x180fd5e94: sub r9, rdi
    r9 = t209;

    // 0x180fd5ea1: add rax, r9
    rax = t210;

    // 0x180fd5ea4: imul rax, r8
    rax = v6897;

    // 0x180fd5ea8: add rcx, rax
    rcx = t211;

    // 0x180fd5eab: sub rsi, rcx
    rsi = t212;

    // 0x180fd5eae: mov cl, byte ptr [rbp - 2]
    rcx = t213;

    // 0x180fd5eb1: or cl, byte ptr [rbp - 4]
    rcx = t214;

    // 0x180fd5eb4: mov r9b, byte ptr [rbp - 3]
    r9 = t215;

    // 0x180fd5eb8: mov dl, byte ptr [rbp - 0x30]
    rdx = t216;

    // 0x180fd5ebb: or r9b, dl
    r9 = t215;

    // 0x180fd5ebe: or r9b, cl
    r9 = t217;

    // 0x180fd5ec1: mov r8, qword ptr [rbp - 0x108]
    r8 = v4452;

    // 0x180fd5ec8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2967;

    // 0x180fd5ecc: sub rcx, r8
    rcx = v6954;

    // 0x180fd5ecf: mov bl, byte ptr [rbp - 1]
    rbx = t218;

    // 0x180fd5ed2: or bl, dl
    rbx = t218;

    // 0x180fd5ed7: and r9b, bl
    r9 = t219;

    // 0x180fd5eda: movzx edx, r9b
    rdx = t220;

    // 0x180fd5ee2: mov r9, qword ptr [rbp - 0x20]
    r9 = v6620;

    // 0x180fd5ee6: or r9, rdx
    r9 = t221;

    // 0x180fd5eed: imul rcx, r9
    rcx = t222;

    // 0x180fd5ef1: mov r9, r8
    r9 = v6952;

    // 0x180fd5ef4: add rcx, r8
    rcx = v7019;

    // 0x180fd5efb: sub r9, rdi
    r9 = t223;

    // 0x180fd5efe: lea r14, [rdi + rax]
    r14 = t224;

    // 0x180fd5f02: sub r9, rax
    r9 = t225;

    // 0x180fd5f05: mov rcx, rsi
    rcx = v6917;

    // 0x180fd5f08: mov rax, rsi
    rax = v6917;

    // 0x180fd5f0b: mov r11, r10
    r11 = v6600;

    // 0x180fd5f12: add r14, rax
    r14 = v7052;

    // 0x180fd5f15: sub r9, rax
    r9 = v7054;

    // 0x180fd5f18: sub rcx, rax
    rcx = v7062;

    // 0x180fd5f1b: imul r9, r13
    r9 = v7080;

    // 0x180fd5f1f: add r14, r9
    r14 = t226;

    // 0x180fd5f22: sub rcx, r9
    rcx = t227;

    // 0x180fd5f25: imul rcx, r15
    rcx = t228;

    // 0x180fd5f29: mov r8, r15
    r8 = v6829;

    // 0x180fd5f2c: add rcx, r14
    rcx = t229;

    // 0x180fd5f2f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x180fd5f41: mov rax, qword ptr [rbp - 0x60]
    rax = v5050;

    // 0x180fd5f52: mov r14, qword ptr [rbp - 0x138]
    r14 = v2899;

    // 0x180fd5f59: imul rcx, r14
    rcx = t230;

    // 0x180fd5f5d: sub r14, r9
    r14 = t231;

    // 0x180fd5f6a: lea rdi, [r14 + rsi]
    rdi = t232;

    // 0x180fd5f6e: mov r12, qword ptr [rbp - 0x68]
    r12 = v6569;

    // 0x180fd5f72: imul rdi, r12
    rdi = t233;

    // 0x180fd5f83: lea r10, [r9 + rdi]
    r10 = t234;

    // 0x180fd5f87: sub rdx, r10
    rdx = t235;

    // 0x180fd5f94: add rax, rdx
    rax = t236;

    // 0x180fd5f97: mov r15, qword ptr [rbp - 0x10]
    r15 = v5633;

    // 0x180fd5f9b: imul rax, r15
    rax = v7201;

    // 0x180fd5f9f: sub rsi, rax
    rsi = t237;

    // 0x180fd5fa2: add r14, rsi
    r14 = t238;

    // 0x180fd5fa5: add rcx, rsi
    rcx = t239;

    // 0x180fd5fa8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2995;

    // 0x180fd5faf: add rdx, rsi
    rdx = t240;

    // 0x180fd5fb2: sub rdx, r9
    rdx = t241;

    // 0x180fd5fb5: sub rcx, r9
    rcx = t242;

    // 0x180fd5fb8: sub r14, rdi
    r14 = t243;

    // 0x180fd5fbb: sub rdx, rdi
    rdx = t244;

    // 0x180fd5fbe: sub rcx, rdi
    rcx = t245;

    // 0x180fd5fc1: add rax, r10
    rax = t246;

    // 0x180fd5fc8: sub rdx, r14
    rdx = v7273;

    // 0x180fd5fcb: sub rcx, r14
    rcx = v7281;

    // 0x180fd5fce: add rax, r14
    rax = v7289;

    // 0x180fd5fd1: imul rdx, r13
    rdx = v7301;

    // 0x180fd5fd5: sub rcx, rdx
    rcx = t247;

    // 0x180fd5fd8: add rax, rdx
    rax = t248;

    // 0x180fd5fe5: add rdx, rax
    rdx = t249;

    // 0x180fd5fe8: imul rcx, r8
    rcx = t250;

    // 0x180fd5fec: add rdx, rcx
    rdx = t251;

    // 0x180fd5ff6: mov rax, qword ptr [rbp - 0x18]
    rax = v7025;

    // 0x180fd6001: mov r13, rbx
    r13 = v7130;

    // 0x180fd600e: imul rax, qword ptr [rbp - 0x90]
    rax = t252;

    // 0x180fd601a: mov eax, eax
    rax = t253;

    // 0x180fd601c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2982;

    // 0x180fd6023: sub rdi, rax
    rdi = t254;

    // 0x180fd6026: mov rcx, r12
    rcx = v7174;

    // 0x180fd6029: imul rcx, rdi
    rcx = t255;

    // 0x180fd602d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3034;

    // 0x180fd6034: mov rdx, rsi
    rdx = v7429;

    // 0x180fd6037: sub rdx, rax
    rdx = t256;

    // 0x180fd603a: add rax, rcx
    rax = t257;

    // 0x180fd603d: sub rdx, rcx
    rdx = t258;

    // 0x180fd6040: sub rdi, rcx
    rdi = t259;

    // 0x180fd6043: imul rdx, r15
    rdx = v7449;

    // 0x180fd6047: add rax, rdx
    rax = t260;

    // 0x180fd604a: sub rdi, rdx
    rdi = t261;

    // 0x180fd604d: imul rdi, qword ptr [rbp - 0x50]
    rdi = t262;

    // 0x180fd6052: add rdi, rax
    rdi = t263;

    // 0x180fd605c: mov rax, qword ptr [rbp - 0xc0]
    rax = v2995;

    // 0x180fd6063: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3975;

    // 0x180fd606a: sub rax, rcx
    rax = t264;

    // 0x180fd606d: imul rax, qword ptr [rbp - 0x40]
    rax = t265;

    // 0x180fd6072: add rax, rcx
    rax = t266;

    // 0x180fd6086: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3008;

    // 0x180fd6091: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4242;

    // 0x180fd6098: imul rcx, r12
    rcx = t267;

    // 0x180fd609c: add rax, rcx
    rax = t268;

    // 0x180fd609f: mov rdx, rcx
    rdx = v7553;

    // 0x180fd60b3: sub rcx, rdx
    rcx = t269;

    // 0x180fd60b6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6620;

    // 0x180fd60ba: imul rcx, rdx
    rcx = t270;

    // 0x180fd60be: add rcx, rax
    rcx = t271;

    // 0x180fd60d5: imul rax, qword ptr [rbp - 0x88]
    rax = t272;

    // 0x180fd60dd: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4786;

    // 0x180fd60e4: imul rcx, r12
    rcx = t273;

    // 0x180fd60e8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6745;

    // 0x180fd60ec: add rdi, rcx
    rdi = t274;

    // 0x180fd60ef: sub rax, rcx
    rax = t275;

    // 0x180fd60f2: imul rax, rdx
    rax = t276;

    // 0x180fd60f6: add rax, rdi
    rax = t277;

    // 0x180fd6100: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6602;

    // 0x180fd6104: or rdi, qword ptr [rbp - 0x58]
    rdi = t278;

    // 0x180fd6112: mov rcx, rsi
    rcx = v7429;

    // 0x180fd6115: imul rax, rsi
    rax = t279;

    // 0x180fd6119: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4312;

    // 0x180fd6120: sub rcx, rdx
    rcx = t280;

    // 0x180fd6123: imul rdi, rcx
    rdi = t281;

    // 0x180fd6127: sub rax, rdx
    rax = t282;

    // 0x180fd612a: sub rax, rdi
    rax = t283;

    // 0x180fd612d: mov r10, r8
    r10 = v7120;

    // 0x180fd6137: imul rax, r8
    rax = t284;

    // 0x180fd613b: add rax, rdi
    rax = t285;

    // 0x180fd613e: add rax, rdx
    rax = t286;

    // 0x180fd6152: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3060;

    // 0x180fd6161: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3047;

    // 0x180fd616b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3496;

    // 0x180fd6178: mov cl, byte ptr [rbp - 3]
    rcx = t287;

    // 0x180fd617b: or cl, byte ptr [rbp - 4]
    rcx = t288;

    // 0x180fd617e: mov r8b, byte ptr [rbp - 2]
    r8 = t289;

    // 0x180fd6182: or r8b, byte ptr [rbp - 0x30]
    r8 = t289;

    // 0x180fd6186: or r8b, cl
    r8 = t290;

    // 0x180fd6189: and r8b, byte ptr [rbp - 1]
    r8 = t291;

    // 0x180fd6193: movzx ecx, r8b
    rcx = t292;

    // 0x180fd6197: or rcx, rax
    rcx = t293;

    // 0x180fd619a: mov r8, r11
    r8 = v7066;

    // 0x180fd619d: or rcx, r11
    rcx = v7844;

    // 0x180fd61a0: or rcx, r10
    rcx = t294;

    // 0x180fd61a3: mov rax, rcx
    rax = v7860;

    // 0x180fd61a6: mul rdx
    rax = t295;
    rdx = t296;

    // 0x180fd61a9: imul rsi, rcx
    rsi = t297;

    // 0x180fd61ad: add rdx, rsi
    rdx = t298;

    // 0x180fd61b0: add rax, rdi
    rax = t299;

    // 0x180fd61b3: adc rdx, r9
    rdx = t300;

    // 0x180fd61c4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5745;

    // 0x180fd61cb: mov r14, rcx
    r14 = v7924;

    // 0x180fd61ce: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4805;

    // 0x180fd61d2: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x180fd61d6: lea rdx, [rax + rsi]
    rdx = t301;

    // 0x180fd61de: mov rax, rcx
    rax = v7924;

    // 0x180fd61e1: sub rax, rdx
    rax = t302;

    // 0x180fd61ee: add rdx, rax
    rdx = t303;

    // 0x180fd61f1: imul rdx, r12
    rdx = t304;

    // 0x180fd61f5: add rsi, rdx
    rsi = t305;

    // 0x180fd61fc: mov rax, qword ptr [rbp - 0x100]
    rax = v5800;

    // 0x180fd6203: sub rax, rsi
    rax = t306;

    // 0x180fd6210: add r11, rax
    r11 = t307;

    // 0x180fd6213: mov rsi, r8
    rsi = v7851;

    // 0x180fd6224: mov rax, qword ptr [rbp - 0x28]
    rax = v4922;

    // 0x180fd6228: imul r10, rax
    r10 = t308;

    // 0x180fd6236: add r9, r10
    r9 = t309;

    // 0x180fd6239: imul r9, r12
    r9 = t310;

    // 0x180fd623d: sub r10, r9
    r10 = t311;

    // 0x180fd624a: add r15, r10
    r15 = t312;

    // 0x180fd624d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5633;

    // 0x180fd6251: imul r15, rcx
    r15 = v8046;

    // 0x180fd6255: sub r10, r15
    r10 = t313;

    // 0x180fd6262: add rdi, r10
    rdi = t314;

    // 0x180fd6269: or rsi, rcx
    rsi = v8054;

    // 0x180fd626c: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3689;

    // 0x180fd6273: mov r8, rcx
    r8 = v8089;

    // 0x180fd627a: mov rax, qword ptr [rbp - 0x170]
    rax = v3622;

    // 0x180fd6281: add rax, r8
    rax = v8093;

    // 0x180fd6286: sub rbx, rax
    rbx = v8107;

    // 0x180fd6289: imul rbx, r12
    rbx = t315;

    // 0x180fd628d: add rax, rbx
    rax = v8117;

    // 0x180fd6290: add rbx, r8
    rbx = v8117;

    // 0x180fd6293: sub rcx, rbx
    rcx = t316;

    // 0x180fd6296: imul rcx, rsi
    rcx = v8137;

    // 0x180fd629a: add rcx, rax
    rcx = t317;

    // 0x180fd62af: sub r14, rcx
    r14 = t318;

    // 0x180fd62b2: mov r13, qword ptr [rbp - 0x98]
    r13 = v6094;

    // 0x180fd62b9: imul r14, r13
    r14 = v8163;

    // 0x180fd62bd: sub rsi, rcx
    rsi = t319;

    // 0x180fd62c0: add rcx, r14
    rcx = t320;

    // 0x180fd62c3: sub rsi, r14
    rsi = t321;

    // 0x180fd62c6: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7120;

    // 0x180fd62cd: imul rsi, rbx
    rsi = t322;

    // 0x180fd62d1: add rsi, rcx
    rsi = t323;

    // 0x180fd62d4: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x180fd62df: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4047;

    // 0x180fd62e6: imul rcx, r12
    rcx = t324;

    // 0x180fd62f7: imul rax, qword ptr [rbp - 0x90]
    rax = t325;

    // 0x180fd62ff: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7395;

    // 0x180fd6303: add rsi, rcx
    rsi = t326;

    // 0x180fd6306: sub rax, rcx
    rax = t327;

    // 0x180fd6309: imul rax, qword ptr [rbp - 0x20]
    rax = t328;

    // 0x180fd630e: add rax, rsi
    rax = t329;

    // 0x180fd6318: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7969;

    // 0x180fd631c: add rcx, r11
    rcx = v8288;

    // 0x180fd631f: mov rax, qword ptr [rbp - 0xf8]
    rax = v6273;

    // 0x180fd6326: sub rax, rcx
    rax = t330;

    // 0x180fd6333: add rcx, rax
    rcx = t331;

    // 0x180fd6336: add rdx, qword ptr [rbp - 0x30]
    rdx = t332;

    // 0x180fd633a: add rdx, r11
    rdx = v8318;

    // 0x180fd6347: add rsi, rdx
    rsi = t333;

    // 0x180fd634a: imul rcx, rbx
    rcx = t334;

    // 0x180fd634e: add rsi, rcx
    rsi = t335;

    // 0x180fd6384: add rcx, qword ptr [rbp - 0x118]
    rcx = t336;

    // 0x180fd638b: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t337;

    // 0x180fd6393: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2818;

    // 0x180fd639a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x180fd63ae: add rdx, rcx
    rdx = t338;

    // 0x180fd63b8: mov r12, r14
    r12 = v8215;

    // 0x180fd63cc: imul r8, qword ptr [rbp - 0x28]
    r8 = t339;

    // 0x180fd63d1: sub r10, rdi
    r10 = v8060;

    // 0x180fd63de: add rcx, r10
    rcx = t340;

    // 0x180fd63e1: imul rcx, r13
    rcx = v8478;

    // 0x180fd63e5: sub r10, rcx
    r10 = t341;

    // 0x180fd63f2: add rdx, r10
    rdx = t342;

    // 0x180fd63f5: imul rdx, rbx
    rdx = t343;

    // 0x180fd63f9: mov rax, r8
    rax = v8464;

    // 0x180fd63fc: add rax, rsi
    rax = t344;

    // 0x180fd63ff: add rax, r9
    rax = t345;

    // 0x180fd6402: add rax, r15
    rax = t346;

    // 0x180fd6405: add rax, rdi
    rax = v8530;

    // 0x180fd6408: add rax, rcx
    rax = t347;

    // 0x180fd640b: add rax, rdx
    rax = t348;

    // 0x180fd640e: mov rcx, rax
    rcx = v8554;

    // 0x180fd641b: add rax, rcx
    rax = t349;

    // 0x180fd641e: add rax, qword ptr [rbp - 0xf0]
    rax = t350;

    // 0x180fd642c: pop rbp
    rbp = v2057;

    // 0x1803a3f12: mov rsp, r12
    rsp = v8452;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6642;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6835;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7122;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7359;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7378;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7489;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7524;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7594;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7654;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7745;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t351;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8207;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8269;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a3f22: call qword ptr [rax + 0x118]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001feebf = t373;
    *(uint8_t*)0x7fff001feebe = t374;
    *(uint8_t*)0x7fff001feebd = t375;
    *(uint8_t*)0x7fff001feebc = t376;
    *(uint8_t*)0x7fff001feebb = t377;
    *(uint8_t*)0x7fff001feeba = t378;
    *(uint8_t*)0x7fff001feeb9 = t379;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t380;
    *(uint8_t*)0x7fff001feec6 = t381;
    *(uint8_t*)0x7fff001feec5 = t382;
    *(uint8_t*)0x7fff001feec4 = t383;
    *(uint8_t*)0x7fff001feec3 = t384;
    *(uint8_t*)0x7fff001feec2 = t385;
    *(uint8_t*)0x7fff001feec1 = t386;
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
    *(uint8_t*)0x7fff001feee7 = t387;
    *(uint8_t*)0x7fff001feee6 = t388;
    *(uint8_t*)0x7fff001feee5 = t389;
    *(uint8_t*)0x7fff001feee4 = t390;
    *(uint8_t*)0x7fff001feee3 = t391;
    *(uint8_t*)0x7fff001feee2 = t392;
    *(uint8_t*)0x7fff001feee1 = t393;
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
    *(uint8_t*)0x7fff001feeff = t394;
    *(uint8_t*)0x7fff001feefe = t395;
    *(uint8_t*)0x7fff001feefd = t396;
    *(uint8_t*)0x7fff001feefc = t397;
    *(uint8_t*)0x7fff001feefb = t398;
    *(uint8_t*)0x7fff001feefa = t399;
    *(uint8_t*)0x7fff001feef9 = t400;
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
    *(uint8_t*)0x7fff001fef0f = t401;
    *(uint8_t*)0x7fff001fef0e = t402;
    *(uint8_t*)0x7fff001fef0d = t403;
    *(uint8_t*)0x7fff001fef0c = t404;
    *(uint8_t*)0x7fff001fef0b = t405;
    *(uint8_t*)0x7fff001fef0a = t406;
    *(uint8_t*)0x7fff001fef09 = t407;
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
    *(uint8_t*)0x7fff001fef37 = t408;
    *(uint8_t*)0x7fff001fef36 = t409;
    *(uint8_t*)0x7fff001fef35 = t410;
    *(uint8_t*)0x7fff001fef34 = t411;
    *(uint8_t*)0x7fff001fef33 = t412;
    *(uint8_t*)0x7fff001fef32 = t413;
    *(uint8_t*)0x7fff001fef31 = t414;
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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef7f = t422;
    *(uint8_t*)0x7fff001fef7e = t423;
    *(uint8_t*)0x7fff001fef7d = t424;
    *(uint8_t*)0x7fff001fef7c = t425;
    *(uint8_t*)0x7fff001fef7b = t426;
    *(uint8_t*)0x7fff001fef7a = t427;
    *(uint8_t*)0x7fff001fef79 = t428;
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
    *(uint8_t*)0x7fff001fefbf = t429;
    *(uint8_t*)0x7fff001fefbe = t430;
    *(uint8_t*)0x7fff001fefbd = t431;
    *(uint8_t*)0x7fff001fefbc = t432;
    *(uint8_t*)0x7fff001fefbb = t433;
    *(uint8_t*)0x7fff001fefba = t434;
    *(uint8_t*)0x7fff001fefb9 = t435;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18039dd95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181644fd7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181644fe8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fd5112: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fd5121: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xbd;
    *(uint8_t*)0x7fff001fedbe = 0x2f;
    *(uint8_t*)0x7fff001fedbd = 0x52;
    *(uint8_t*)0x7fff001fedbc = 0x97;
    *(uint8_t*)0x7fff001fedbb = 0x37;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0xa4;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x180fd512a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180fd5133: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x180fd513f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t443;
    *(uint8_t*)0x7fff001fedde = t444;
    *(uint8_t*)0x7fff001feddd = t445;
    *(uint8_t*)0x7fff001feddc = t446;
    *(uint8_t*)0x7fff001feddb = t447;
    *(uint8_t*)0x7fff001fedda = t448;
    *(uint8_t*)0x7fff001fedd9 = t449;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x180fd5162: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa5cb0627088d1c2d;

    // 0x180fd5175: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa5cb0627088d1c2e;

    // 0x180fd517c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x180fd5188: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t450;
    *(uint8_t*)0x7fff001fecfe = t451;
    *(uint8_t*)0x7fff001fecfd = t452;
    *(uint8_t*)0x7fff001fecfc = t453;
    *(uint8_t*)0x7fff001fecfb = t454;
    *(uint8_t*)0x7fff001fecfa = t455;
    *(uint8_t*)0x7fff001fecf9 = t456;
    *(uint64_t*)0x7fff001fecf8 = v2899;

    // 0x180fd51b4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t457;
    *(uint8_t*)0x7fff001fee0e = t458;
    *(uint8_t*)0x7fff001fee0d = t459;
    *(uint8_t*)0x7fff001fee0c = t460;
    *(uint8_t*)0x7fff001fee0b = t461;
    *(uint8_t*)0x7fff001fee0a = t462;
    *(uint8_t*)0x7fff001fee09 = t463;
    *(uint64_t*)0x7fff001fee08 = v2942;

    // 0x180fd51c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t464;
    *(uint8_t*)0x7fff001fee1e = t465;
    *(uint8_t*)0x7fff001fee1d = t466;
    *(uint8_t*)0x7fff001fee1c = t467;
    *(uint8_t*)0x7fff001fee1b = t468;
    *(uint8_t*)0x7fff001fee1a = t469;
    *(uint8_t*)0x7fff001fee19 = t470;
    *(uint64_t*)0x7fff001fee18 = v2967;

    // 0x180fd51db: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t471;
    *(uint8_t*)0x7fff001fecf6 = t472;
    *(uint8_t*)0x7fff001fecf5 = t473;
    *(uint8_t*)0x7fff001fecf4 = t474;
    *(uint8_t*)0x7fff001fecf3 = t475;
    *(uint8_t*)0x7fff001fecf2 = t476;
    *(uint8_t*)0x7fff001fecf1 = t477;
    *(uint64_t*)0x7fff001fecf0 = v2982;

    // 0x180fd51ea: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t478;
    *(uint8_t*)0x7fff001fed76 = t479;
    *(uint8_t*)0x7fff001fed75 = t480;
    *(uint8_t*)0x7fff001fed74 = t481;
    *(uint8_t*)0x7fff001fed73 = t482;
    *(uint8_t*)0x7fff001fed72 = t483;
    *(uint8_t*)0x7fff001fed71 = t484;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x180fd51f9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3008;

    // 0x180fd5208: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
    *(uint64_t*)0x7fff001feda8 = v3021;

    // 0x180fd5217: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t492;
    *(uint8_t*)0x7fff001fecee = t493;
    *(uint8_t*)0x7fff001feced = t494;
    *(uint8_t*)0x7fff001fecec = t495;
    *(uint8_t*)0x7fff001feceb = t496;
    *(uint8_t*)0x7fff001fecea = t497;
    *(uint8_t*)0x7fff001fece9 = t498;
    *(uint64_t*)0x7fff001fece8 = v3034;

    // 0x180fd5226: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3047;

    // 0x180fd5235: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3060;

    // 0x180fd524c: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t499;
    *(uint8_t*)0x7fff001feda6 = t500;
    *(uint8_t*)0x7fff001feda5 = t501;
    *(uint8_t*)0x7fff001feda4 = t502;
    *(uint8_t*)0x7fff001feda3 = t503;
    *(uint8_t*)0x7fff001feda2 = t504;
    *(uint8_t*)0x7fff001feda1 = t505;
    *(uint64_t*)0x7fff001feda0 = v3075;

    // 0x180fd5253: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x180fd526a: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3103;

    // 0x180fd527f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v3120;

    // 0x180fd5286: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t513;
    *(uint8_t*)0x7fff001fede6 = t514;
    *(uint8_t*)0x7fff001fede5 = t515;
    *(uint8_t*)0x7fff001fede4 = t516;
    *(uint8_t*)0x7fff001fede3 = t517;
    *(uint8_t*)0x7fff001fede2 = t518;
    *(uint8_t*)0x7fff001fede1 = t519;
    *(uint64_t*)0x7fff001fede0 = v3135;

    // 0x180fd529d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x181d7a68ae4bff8c;

    // 0x180fd52ab: mov qword ptr [rax + r8], r15
    *(uint64_t*)0x0 = v3073;

    // 0x180fd52cd: cmp r10, r13
    *(bytes<0>*)<sym> = v3213;

    // 0x180fd52e5: mov qword ptr [r10 + r8], r15
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3073;

    // 0x180fd52f0: cmp r10, r13
    *(bytes<0>*)<sym> = v3287;

    // 0x180fd530f: cmp r11, r13
    *(bytes<0>*)<sym> = v3337;

    // 0x180fd5315: mov qword ptr [r10 + r8], r15
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v3073;

    // 0x180fd5319: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3073;

    // 0x180fd533e: mov word ptr [r11 + r8], ax
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x180fd5381: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x8606ac2023e262c8;

    // 0x180fd53e5: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3622;

    // 0x180fd541d: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3689;

    // 0x180fd542a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3496;

    // 0x180fd544c: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7 = t520;
    *(uint8_t*)0x6 = t521;
    *(uint8_t*)0x5 = t522;
    *(uint8_t*)0x4 = t523;
    *(uint8_t*)0x3 = t524;
    *(uint8_t*)0x2 = t525;
    *(uint8_t*)0x1 = t526;
    *(uint64_t*)0x0 = v3759;

    // 0x180fd5490: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x7fff001fecb0 = 0x75;

    // 0x180fd550c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3975;

    // 0x180fd5560: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t527;
    *(uint8_t*)0x7fff001fece6 = t528;
    *(uint8_t*)0x7fff001fece5 = t529;
    *(uint8_t*)0x7fff001fece4 = t530;
    *(uint8_t*)0x7fff001fece3 = t531;
    *(uint8_t*)0x7fff001fece2 = t532;
    *(uint8_t*)0x7fff001fece1 = t533;
    *(uint64_t*)0x7fff001fece0 = v4047;

    // 0x180fd559f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4117;

    // 0x180fd5628: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xab;
    *(uint8_t*)0x7fff001fed16 = 0x38;
    *(uint8_t*)0x7fff001fed15 = 0x2f;
    *(uint8_t*)0x7fff001fed14 = 0xa3;
    *(uint8_t*)0x7fff001fed13 = 0x8b;
    *(uint8_t*)0x7fff001fed12 = 0x37;
    *(uint8_t*)0x7fff001fed11 = 0xfc;
    *(uint64_t*)0x7fff001fed10 = v4242;

    // 0x180fd5667: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4312;

    // 0x180fd56c5: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3413;

    // 0x180fd56e1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4452;

    // 0x180fd57f7: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t534;
    *(uint8_t*)0x7fff001fed26 = t535;
    *(uint8_t*)0x7fff001fed25 = t536;
    *(uint8_t*)0x7fff001fed24 = t537;
    *(uint8_t*)0x7fff001fed23 = t538;
    *(uint8_t*)0x7fff001fed22 = t539;
    *(uint8_t*)0x7fff001fed21 = t540;
    *(uint64_t*)0x7fff001fed20 = v4786;

    // 0x180fd5801: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t541;
    *(uint8_t*)0x7fff001fedc6 = t542;
    *(uint8_t*)0x7fff001fedc5 = t543;
    *(uint8_t*)0x7fff001fedc4 = t544;
    *(uint8_t*)0x7fff001fedc3 = t545;
    *(uint8_t*)0x7fff001fedc2 = t546;
    *(uint8_t*)0x7fff001fedc1 = t547;
    *(uint64_t*)0x7fff001fedc0 = v4805;

    // 0x180fd5853: cmp r11, rax
    *(bytes<0>*)<sym> = t548;

    // 0x180fd585e: and eax, edx
    *(bytes<0>*)<sym> = t549;

    // 0x180fd5863: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t550;
    *(uint8_t*)0x7fff001fee0e = t551;
    *(uint8_t*)0x7fff001fee0d = t552;
    *(uint8_t*)0x7fff001fee0c = t553;
    *(uint8_t*)0x7fff001fee0b = t554;
    *(uint8_t*)0x7fff001fee0a = t555;
    *(uint8_t*)0x7fff001fee09 = t556;
    *(uint64_t*)0x7fff001fee08 = v4922;

    // 0x180fd58dc: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5069;

    // 0x180fd5901: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t557;
    *(uint8_t*)0x7fff001fee2c = t557;

    // 0x180fd5941: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t558;
    *(uint8_t*)0x7fff001fee2d = t558;

    // 0x180fd5984: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t559;
    *(uint8_t*)0x7fff001fee2e = t559;

    // 0x180fd5996: and ecx, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x180fd599c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t561;
    *(uint8_t*)0x7fff001fed7e = t562;
    *(uint8_t*)0x7fff001fed7d = t563;
    *(uint8_t*)0x7fff001fed7c = t564;
    *(uint8_t*)0x7fff001fed7b = t565;
    *(uint8_t*)0x7fff001fed7a = t566;
    *(uint8_t*)0x7fff001fed79 = t567;
    *(uint64_t*)0x7fff001fed78 = v5284;

    // 0x180fd59d2: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t568;
    *(uint8_t*)0x7fff001fed1e = t569;
    *(uint8_t*)0x7fff001fed1d = t570;
    *(uint8_t*)0x7fff001fed1c = t571;
    *(uint8_t*)0x7fff001fed1b = t572;
    *(uint8_t*)0x7fff001fed1a = t573;
    *(uint8_t*)0x7fff001fed19 = t574;
    *(uint64_t*)0x7fff001fed18 = v5355;

    // 0x180fd5ac8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5633;

    // 0x180fd5b18: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1cae5372bf2d4584;

    // 0x180fd5b5f: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x7d;
    *(uint8_t*)0x7fff001fed36 = 0xe;
    *(uint8_t*)0x7fff001fed35 = 0xf6;
    *(uint8_t*)0x7fff001fed34 = 0x9e;
    *(uint8_t*)0x7fff001fed33 = 0xe4;
    *(uint8_t*)0x7fff001fed32 = 0x97;
    *(uint8_t*)0x7fff001fed31 = 0xef;
    *(uint64_t*)0x7fff001fed30 = v5800;

    // 0x180fd5b6c: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5822;

    // 0x180fd5c55: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6094;

    // 0x180fd5c74: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t575;
    *(uint8_t*)0x7fff001fed4e = t576;
    *(uint8_t*)0x7fff001fed4d = t577;
    *(uint8_t*)0x7fff001fed4c = t578;
    *(uint8_t*)0x7fff001fed4b = t579;
    *(uint8_t*)0x7fff001fed4a = t580;
    *(uint8_t*)0x7fff001fed49 = t581;
    *(uint64_t*)0x7fff001fed48 = v5745;

    // 0x180fd5caa: cmp r14, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x180fd5cb7: movzx ecx, dil
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x180fd5cbb: and r8d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x180fd5ced: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t586;
    *(uint8_t*)0x7fff001fed3e = t587;
    *(uint8_t*)0x7fff001fed3d = t588;
    *(uint8_t*)0x7fff001fed3c = t589;
    *(uint8_t*)0x7fff001fed3b = t590;
    *(uint8_t*)0x7fff001fed3a = t591;
    *(uint8_t*)0x7fff001fed39 = t592;
    *(uint64_t*)0x7fff001fed38 = v6273;

    // 0x180fd5d28: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t593;
    *(uint8_t*)0x7fff001fed46 = t594;
    *(uint8_t*)0x7fff001fed45 = t595;
    *(uint8_t*)0x7fff001fed44 = t596;
    *(uint8_t*)0x7fff001fed43 = t597;
    *(uint8_t*)0x7fff001fed42 = t598;
    *(uint8_t*)0x7fff001fed41 = t599;
    *(uint64_t*)0x7fff001fed40 = v6363;

    // 0x180fd5d68: or r11d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x180fd5d6b: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6418;

    // 0x180fd5d6e: adc esi, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x180fd5d74: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6418;

    // 0x180fd5d77: sbb esi, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x180fd5dd2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6602;

    // 0x180fd5dd9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t603;
    *(uint8_t*)0x7fff001fee16 = t604;
    *(uint8_t*)0x7fff001fee15 = t605;
    *(uint8_t*)0x7fff001fee14 = t606;
    *(uint8_t*)0x7fff001fee13 = t607;
    *(uint8_t*)0x7fff001fee12 = t608;
    *(uint8_t*)0x7fff001fee11 = t609;
    *(uint64_t*)0x7fff001fee10 = v6620;

    // 0x180fd5de8: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v6363;

    // 0x180fd5dec: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t610;
    *(uint8_t*)0x7fff001fee4e = t611;
    *(uint8_t*)0x7fff001fee4d = t612;
    *(uint8_t*)0x7fff001fee4c = t613;
    *(uint8_t*)0x7fff001fee4b = t614;
    *(uint8_t*)0x7fff001fee4a = t615;
    *(uint8_t*)0x7fff001fee49 = t616;
    *(uint64_t*)0x7fff001fee48 = v6642;

    // 0x180fd5dfe: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xef;
    *(uint8_t*)0x7fff001fedd6 = 0x4;
    *(uint8_t*)0x7fff001fedd5 = 0x3e;
    *(uint8_t*)0x7fff001fedd4 = 0x83;
    *(uint8_t*)0x7fff001fedd3 = 0xc5;
    *(uint8_t*)0x7fff001fedd2 = 0x13;
    *(uint8_t*)0x7fff001fedd1 = 0xe2;
    *(uint64_t*)0x7fff001fedd0 = v5050;

    // 0x180fd5e0c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t617;
    *(uint8_t*)0x7fff001fedce = t618;
    *(uint8_t*)0x7fff001fedcd = t619;
    *(uint8_t*)0x7fff001fedcc = t620;
    *(uint8_t*)0x7fff001fedcb = t621;
    *(uint8_t*)0x7fff001fedca = t622;
    *(uint8_t*)0x7fff001fedc9 = t623;
    *(uint64_t*)0x7fff001fedc8 = v6569;

    // 0x180fd5e3d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t624;
    *(uint8_t*)0x7fff001fedfe = t625;
    *(uint8_t*)0x7fff001fedfd = t626;
    *(uint8_t*)0x7fff001fedfc = t627;
    *(uint8_t*)0x7fff001fedfb = t628;
    *(uint8_t*)0x7fff001fedfa = t629;
    *(uint8_t*)0x7fff001fedf9 = t630;
    *(uint64_t*)0x7fff001fedf8 = v6745;

    // 0x180fd5e63: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t631;
    *(uint8_t*)0x7fff001fede6 = t632;
    *(uint8_t*)0x7fff001fede5 = t633;
    *(uint8_t*)0x7fff001fede4 = t634;
    *(uint8_t*)0x7fff001fede3 = t635;
    *(uint8_t*)0x7fff001fede2 = t636;
    *(uint8_t*)0x7fff001fede1 = t637;
    *(uint64_t*)0x7fff001fede0 = v6811;

    // 0x180fd5e71: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t638;
    *(uint8_t*)0x7fff001fee7e = t639;
    *(uint8_t*)0x7fff001fee7d = t640;
    *(uint8_t*)0x7fff001fee7c = t641;
    *(uint8_t*)0x7fff001fee7b = t642;
    *(uint8_t*)0x7fff001fee7a = t643;
    *(uint8_t*)0x7fff001fee79 = t644;
    *(uint64_t*)0x7fff001fee78 = v6835;

    // 0x180fd5ed4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x180fd5eda: movzx edx, r9b
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x180fd5ede: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t647;
    *(uint8_t*)0x7fff001fedde = t648;
    *(uint8_t*)0x7fff001feddd = t649;
    *(uint8_t*)0x7fff001feddc = t650;
    *(uint8_t*)0x7fff001feddb = t651;
    *(uint8_t*)0x7fff001fedda = t652;
    *(uint8_t*)0x7fff001fedd9 = t653;
    *(uint64_t*)0x7fff001fedd8 = v6986;

    // 0x180fd5ee9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t654;
    *(uint8_t*)0x7fff001fedf6 = t655;
    *(uint8_t*)0x7fff001fedf5 = t656;
    *(uint8_t*)0x7fff001fedf4 = t657;
    *(uint8_t*)0x7fff001fedf3 = t658;
    *(uint8_t*)0x7fff001fedf2 = t659;
    *(uint8_t*)0x7fff001fedf1 = t660;
    *(uint64_t*)0x7fff001fedf0 = v7001;

    // 0x180fd5ef7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t661;
    *(uint8_t*)0x7fff001fee1e = t662;
    *(uint8_t*)0x7fff001fee1d = t663;
    *(uint8_t*)0x7fff001fee1c = t664;
    *(uint8_t*)0x7fff001fee1b = t665;
    *(uint8_t*)0x7fff001fee1a = t666;
    *(uint8_t*)0x7fff001fee19 = t667;
    *(uint64_t*)0x7fff001fee18 = v7025;

    // 0x180fd5f33: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t668;
    *(uint8_t*)0x7fff001feebe = t669;
    *(uint8_t*)0x7fff001feebd = t670;
    *(uint8_t*)0x7fff001feebc = t671;
    *(uint8_t*)0x7fff001feebb = t672;
    *(uint8_t*)0x7fff001feeba = t673;
    *(uint8_t*)0x7fff001feeb9 = t674;
    *(uint64_t*)0x7fff001feeb8 = v7122;

    // 0x180fd5fef: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t675;
    *(uint8_t*)0x7fff001feec6 = t676;
    *(uint8_t*)0x7fff001feec5 = t677;
    *(uint8_t*)0x7fff001feec4 = t678;
    *(uint8_t*)0x7fff001feec3 = t679;
    *(uint8_t*)0x7fff001feec2 = t680;
    *(uint8_t*)0x7fff001feec1 = t681;
    *(uint64_t*)0x7fff001feec0 = v7359;

    // 0x180fd5ffa: mov qword ptr [rbx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t682;
    *(uint8_t*)0x7fff001feefe = t683;
    *(uint8_t*)0x7fff001feefd = t684;
    *(uint8_t*)0x7fff001feefc = t685;
    *(uint8_t*)0x7fff001feefb = t686;
    *(uint8_t*)0x7fff001feefa = t687;
    *(uint8_t*)0x7fff001feef9 = t688;
    *(uint64_t*)0x7fff001feef8 = v7378;

    // 0x180fd6016: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t689;
    *(uint8_t*)0x7fff001fee1e = t690;
    *(uint8_t*)0x7fff001fee1d = t691;
    *(uint8_t*)0x7fff001fee1c = t692;
    *(uint8_t*)0x7fff001fee1b = t693;
    *(uint8_t*)0x7fff001fee1a = t694;
    *(uint8_t*)0x7fff001fee19 = t695;
    *(uint64_t*)0x7fff001fee18 = v7395;

    // 0x180fd601a: mov eax, eax
    *(bytes<0>*)<sym> = t696;

    // 0x180fd6055: mov qword ptr [rbx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t697;
    *(uint8_t*)0x7fff001fef0e = t698;
    *(uint8_t*)0x7fff001fef0d = t699;
    *(uint8_t*)0x7fff001fef0c = t700;
    *(uint8_t*)0x7fff001fef0b = t701;
    *(uint8_t*)0x7fff001fef0a = t702;
    *(uint8_t*)0x7fff001fef09 = t703;
    *(uint64_t*)0x7fff001fef08 = v7489;

    // 0x180fd6075: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t704;
    *(uint8_t*)0x7fff001fef36 = t705;
    *(uint8_t*)0x7fff001fef35 = t706;
    *(uint8_t*)0x7fff001fef34 = t707;
    *(uint8_t*)0x7fff001fef33 = t708;
    *(uint8_t*)0x7fff001fef32 = t709;
    *(uint8_t*)0x7fff001fef31 = t710;
    *(uint64_t*)0x7fff001fef30 = v7524;

    // 0x180fd60c1: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t711;
    *(uint8_t*)0x7fff001fef3e = t712;
    *(uint8_t*)0x7fff001fef3d = t713;
    *(uint8_t*)0x7fff001fef3c = t714;
    *(uint8_t*)0x7fff001fef3b = t715;
    *(uint8_t*)0x7fff001fef3a = t716;
    *(uint8_t*)0x7fff001fef39 = t717;
    *(uint64_t*)0x7fff001fef38 = v7594;

    // 0x180fd60f9: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t718;
    *(uint8_t*)0x7fff001fef66 = t719;
    *(uint8_t*)0x7fff001fef65 = t720;
    *(uint8_t*)0x7fff001fef64 = t721;
    *(uint8_t*)0x7fff001fef63 = t722;
    *(uint8_t*)0x7fff001fef62 = t723;
    *(uint8_t*)0x7fff001fef61 = t724;
    *(uint64_t*)0x7fff001fef60 = v7654;

    // 0x180fd6130: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t725;
    *(uint8_t*)0x7fff001fed5e = t726;
    *(uint8_t*)0x7fff001fed5d = t727;
    *(uint8_t*)0x7fff001fed5c = t728;
    *(uint8_t*)0x7fff001fed5b = t729;
    *(uint8_t*)0x7fff001fed5a = t730;
    *(uint8_t*)0x7fff001fed59 = t731;
    *(uint64_t*)0x7fff001fed58 = v7120;

    // 0x180fd6141: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t732;
    *(uint8_t*)0x7fff001fef7e = t733;
    *(uint8_t*)0x7fff001fef7d = t734;
    *(uint8_t*)0x7fff001fef7c = t735;
    *(uint8_t*)0x7fff001fef7b = t736;
    *(uint8_t*)0x7fff001fef7a = t737;
    *(uint8_t*)0x7fff001fef79 = t738;
    *(uint64_t*)0x7fff001fef78 = v7745;

    // 0x180fd6193: movzx ecx, r8b
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x180fd61b6: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t741;
    *(uint8_t*)0x7fff001fef96 = t742;
    *(uint8_t*)0x7fff001fef95 = t743;
    *(uint8_t*)0x7fff001fef94 = t744;
    *(uint8_t*)0x7fff001fef93 = t745;
    *(uint8_t*)0x7fff001fef92 = t746;
    *(uint8_t*)0x7fff001fef91 = t747;
    *(uint64_t*)0x7fff001fef90 = v7886;

    // 0x180fd61bd: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t748;
    *(uint8_t*)0x7fff001fef9e = t749;
    *(uint8_t*)0x7fff001fef9d = t750;
    *(uint8_t*)0x7fff001fef9c = t751;
    *(uint8_t*)0x7fff001fef9b = t752;
    *(uint8_t*)0x7fff001fef9a = t753;
    *(uint8_t*)0x7fff001fef99 = t754;
    *(uint64_t*)0x7fff001fef98 = v7894;

    // 0x180fd61da: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t755;
    *(uint8_t*)0x7fff001fee06 = t756;
    *(uint8_t*)0x7fff001fee05 = t757;
    *(uint8_t*)0x7fff001fee04 = t758;
    *(uint8_t*)0x7fff001fee03 = t759;
    *(uint8_t*)0x7fff001fee02 = t760;
    *(uint8_t*)0x7fff001fee01 = t761;
    *(uint64_t*)0x7fff001fee00 = v7932;

    // 0x180fd61f8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t762;
    *(uint8_t*)0x7fff001fedc6 = t763;
    *(uint8_t*)0x7fff001fedc5 = t764;
    *(uint8_t*)0x7fff001fedc4 = t765;
    *(uint8_t*)0x7fff001fedc3 = t766;
    *(uint8_t*)0x7fff001fedc2 = t767;
    *(uint8_t*)0x7fff001fedc1 = t768;
    *(uint64_t*)0x7fff001fedc0 = v7969;

    // 0x180fd62d8: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t769;
    *(uint8_t*)0x7fff001fefb6 = t770;
    *(uint8_t*)0x7fff001fefb5 = t771;
    *(uint8_t*)0x7fff001fefb4 = t772;
    *(uint8_t*)0x7fff001fefb3 = t773;
    *(uint8_t*)0x7fff001fefb2 = t774;
    *(uint8_t*)0x7fff001fefb1 = t775;
    *(uint64_t*)0x7fff001fefb0 = v8207;

    // 0x180fd6311: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t776;
    *(uint8_t*)0x7fff001fefbe = t777;
    *(uint8_t*)0x7fff001fefbd = t778;
    *(uint8_t*)0x7fff001fefbc = t779;
    *(uint8_t*)0x7fff001fefbb = t780;
    *(uint8_t*)0x7fff001fefba = t781;
    *(uint8_t*)0x7fff001fefb9 = t782;
    *(uint64_t*)0x7fff001fefb8 = v8269;

    // 0x180fd6351: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t783;
    *(uint8_t*)0x7fff001fefde = t784;
    *(uint8_t*)0x7fff001fefdd = t785;
    *(uint8_t*)0x7fff001fefdc = t786;
    *(uint8_t*)0x7fff001fefdb = t787;
    *(uint8_t*)0x7fff001fefda = t788;
    *(uint8_t*)0x7fff001fefd9 = t789;
    *(uint64_t*)0x7fff001fefd8 = v8348;

    // 0x180fd6373: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x4a;
    *(uint8_t*)0x7fff001fefe6 = 0x41;
    *(uint8_t*)0x7fff001fefe5 = 0x5b;
    *(uint8_t*)0x7fff001fefe4 = 0xb2;
    *(uint8_t*)0x7fff001fefe3 = 0xce;
    *(uint8_t*)0x7fff001fefe2 = 0x91;
    *(uint8_t*)0x7fff001fefe1 = 0xbb;
    *(uint64_t*)0x7fff001fefe0 = v8378;

    // 0x180fd63b1: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t790;
    *(uint8_t*)0x7fff001fefee = t791;
    *(uint8_t*)0x7fff001fefed = t792;
    *(uint8_t*)0x7fff001fefec = t793;
    *(uint8_t*)0x7fff001fefeb = t794;
    *(uint8_t*)0x7fff001fefea = t795;
    *(uint8_t*)0x7fff001fefe9 = t796;
    *(uint64_t*)0x7fff001fefe8 = v8433;

    // 0x1803a3f15: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x1803a3f1a;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t797;

    // 0x1803a3f22: call qword ptr [rax + 0x118]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x1803a3f28;

    // 0x18: add dword ptr [rcx], eax
    *(uint8_t*)0x3 = t798;
    *(uint8_t*)0x2 = t799;
    *(uint8_t*)0x1 = t800;
    *(uint32_t*)0x0 = t801;
```

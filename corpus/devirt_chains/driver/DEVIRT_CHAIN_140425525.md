# Devirtualized pseudocode — chain driver_140425525

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425525` |
| seed | `0x893ac8d339efc` |
| insns_emulated | `1499` |
| expected_insns | `1438` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14049c7db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1304 |
| raw mem_writes | 1815 |
| stmts after lifting | 3119 |
| constant-only writes before fold | 1622 |
| constant-only writes after fold  | 1622 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1167 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3111 + v2831)
    t2 = (v3121 - v2835)
    t3 = (v3166 - v3133)
    t4 = (v3184 + v3133)
    t5 = (v3480 ^ v3476)
    t6 = (v3482 * v3476)
    t7 = (v3493 >> 0x3c)
    t8 = (v3502 >> 0x20)
    t9 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t10 = (v3511 ^ v3489)
   t11 = (v3547 * v3476)
   t12 = (v3560 ^ v3558)
   t13 = (v3562 * v3558)
   t14 = (v3573 >> 0x3c)
   t15 = (v3582 >> 0x20)
   t16 = (v3584 >> (zext<64>(extract<7:0>(v3575)) & 0x3f))
   t17 = (v3591 ^ v3569)
   t18 = (v3598 * v3558)
   t19 = (v3605 ^ v3554)
   t20 = (v3629 ^ v3627)
   t21 = (v3631 * v3627)
   t22 = (v3642 >> 0x3c)
   t23 = (v3651 >> 0x20)
   t24 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t25 = (v3667 + v3609)
   t26 = (v3660 ^ v3638)
   t27 = (v3677 * v3627)
   t28 = (v3684 ^ v3554)
   t29 = (v3697 ^ v3695)
   t30 = (v3701 * v3695)
   t31 = (v3712 >> 0x3c)
   t32 = (v3721 >> 0x20)
   t33 = (v3723 >> (zext<64>(extract<7:0>(v3714)) & 0x3f))
   t34 = (v3737 ^ v3688)
   t35 = (v3730 ^ v3708)
   t36 = (v3746 * v3695)
   t37 = (v3753 ^ v3554)
   t38 = (v3764 ^ v3757)
   t39 = (v3766 | v3739)
   t40 = concat(0x0, ((v3810 == 1) ? 0x1 : 0x0))
   t41 = (v3816 ^ v3814)
   t42 = (v3818 * v3814)
   t43 = (v3829 >> 0x3c)
   t44 = (v3838 >> 0x20)
   t45 = (v3840 >> (zext<64>(extract<7:0>(v3831)) & 0x3f))
   t46 = (v3847 ^ v3825)
   t47 = (v3867 * v3814)
   t48 = (v3874 ^ v3554)
   t49 = concat(0x0, ((v3900 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3946)
   t51 = (v3947 * v3669)
   t52 = (v4112 - v3954)
   t53 = (v4135 + v3954)
   t54 = (v4331 - v4323)
   t55 = (v4341 + v4333)
   t56 = (v4565 - v4355)
   t57 = (v4770 - v4355)
   t58 = (v4793 + v4785)
   t59 = (v4849 ^ v4845)
   t60 = (v4851 * v4845)
   t61 = (v4862 >> 0x3c)
   t62 = (v4871 >> 0x20)
   t63 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t64 = (v4880 ^ v4858)
   t65 = (v4896 ^ v4894)
   t66 = (v4898 * v4894)
   t67 = (v4909 >> 0x3c)
   t68 = (v4918 >> 0x20)
   t69 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
   t70 = (v4887 * v4845)
   t71 = (v4927 ^ v4905)
   t72 = (v4938 * v4894)
   t73 = (v4945 ^ v4934)
   t74 = (v4958 ^ v4956)
   t75 = (v4960 * v4956)
   t76 = (v4971 >> 0x3c)
   t77 = (v4980 >> 0x20)
   t78 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t79 = (v4996 ^ v4949)
   t80 = (v4989 ^ v4967)
   t81 = (v5005 * v4956)
   t82 = (v5012 ^ v4934)
   t83 = (v5023 ^ v5016)
   t84 = (v5051 - v5043)
   t85 = (v5025 | v4998)
   t86 = concat(0x771321, ((v5083 == 1) ? 0x1 : 0x0))
   t87 = (v5104 ^ v5102)
   t88 = (v5106 * v5102)
   t89 = (v5117 >> 0x3c)
   t90 = (v5126 >> 0x20)
   t91 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t92 = (v5135 ^ v5113)
   t93 = (v5159 * v5102)
   t94 = (v5166 ^ v4934)
   t95 = concat(0x0, ((v5199 == 1) ? 0x1 : 0x0))
   t96 = (v4847 ^ v5203)
   t97 = (v5205 * v5203)
   t98 = (v5216 >> 0x3c)
   t99 = (v5225 >> 0x20)
  t100 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
  t101 = (v5234 ^ v5212)
  t102 = (v5250 * v5203)
  t103 = (v5257 ^ v4934)
  t104 = (v5043 + v5268)
  t105 = (v5329 + v5261)
  t106 = (v5261 - v4355)
  t107 = (v5387 + v5379)
  t108 = (v5405 + v5397)
  t109 = (v5441 + v5433)
  t110 = (v5577 - v5579)
  t111 = (v5581 + v5599)
  t112 = (v5591 - v5629)
  t113 = (v5633 + v5599)
  t114 = (v5601 - v5629)
  t115 = (v5629 + v3070)
  t116 = (v5799 - v5792)
  t117 = (v5809 + v5801)
  t118 = (v5825 + v5819)
  t119 = (v6038 + v5419)
  t120 = zext<?>(v6154)
  t121 = zext<?>(v6215)
  t122 = zext<?>(v6306)
  t123 = zext<?>(v6367)
  t124 = zext<?>(v6398)
  t125 = zext<?>(v6429)
  t126 = zext<?>(v6610)
  t127 = zext<?>(v6701)
  t128 = zext<?>(v6762)
  t129 = zext<?>(v6853)
  t130 = (v6906 + v6904)
  t131 = (v6927 + v6904)
  t132 = (v6908 + 0x140003dc3)
  t133 = (v6956 + v6948)
  t134 = (v7024 ^ v7022)
  t135 = concat(0x0, (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0))
  t136 = (v7064 - v7026)
  t137 = (v7074 + v7066)
  t138 = (v7076 * v7050)
  t139 = (v7026 + v7018)
  t140 = (v7101 + v7097)
  t141 = (v7180 ^ v7022)
  t142 = (v7189 + v7182)
  t143 = (v7210 ^ v7022)
  t144 = (v7219 - v7212)
  t145 = (v7212 + v7018)
  t146 = (v7221 + v7239)
  t147 = (v7241 * v7050)
  t148 = (v7253 + v7229)
  t149 = (v7285 ^ v7022)
  t150 = (v7294 - v7287)
  t151 = (v7296 + v7016)
  t152 = (v7306 - v7020)
  t153 = (v7310 * v7050)
  t154 = concat(0x0, (((~(v7335) & ~(v7339)) == 1) ? 0x1 : 0x0))
  t155 = (v7296 + v7343)
  t156 = (v7351 - v7318)
  t157 = (v7367 + v7308)
  t158 = (v7369 + v7318)
  t159 = (v7359 * v7341)
  t160 = (v7379 + v7387)
  t161 = (v7423 ^ v7022)
  t162 = (v7427 - v7229)
  t163 = (v7442 + v7434)
  t164 = (v7452 ^ v7022)
  t165 = (v7476 + v7454)
  t166 = (v7492 ^ v7425)
  t167 = (v7484 - v7494)
  t168 = (v7511 + v7503)
  t169 = (v7513 * v7322)
  t170 = (v7343 - v7494)
  t171 = (v7525 - v7521)
  t172 = (v7541 + v7533)
  t173 = (v7494 + v7377)
  t174 = (v7551 + v7521)
  t175 = (v7543 * v7391)
  t176 = (v7570 + v7578)
  t177 = (v7590 ^ v7501)
  t178 = (v7056 - v7592)
  t179 = (v7607 + v7599)
  t180 = (v7609 * v7322)
  t181 = (v7592 + v7237)
  t182 = (v7623 + v7617)
  t183 = (v7650 ^ v7501)
  t184 = (v7665 ^ v7661)
  t185 = (v7667 * v7661)
  t186 = (v7678 >> 0x3c)
  t187 = (v7687 >> 0x20)
  t188 = (v7689 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t189 = (v7705 + v7652)
  t190 = (v7696 ^ v7674)
  t191 = (v7732 * v7661)
  t192 = (v7745 ^ v7743)
  t193 = (v7747 * v7743)
  t194 = (v7758 >> 0x3c)
  t195 = (v7767 >> 0x20)
  t196 = (v7769 >> (zext<64>(extract<7:0>(v7760)) & 0x3f))
  t197 = (v7776 ^ v7754)
  t198 = (v7783 * v7743)
  t199 = (v7790 ^ v7739)
  t200 = (v7814 ^ v7812)
  t201 = (v7816 * v7812)
  t202 = (v7827 >> 0x3c)
  t203 = (v7836 >> 0x20)
  t204 = (v7838 >> (zext<64>(extract<7:0>(v7829)) & 0x3f))
  t205 = (v7852 + v7794)
  t206 = (v7845 ^ v7823)
  t207 = (v7862 * v7812)
  t208 = (v7869 ^ v7739)
  t209 = (v7882 ^ v7880)
  t210 = (v7886 * v7880)
  t211 = (v7897 >> 0x3c)
  t212 = (v7906 >> 0x20)
  t213 = (v7908 >> (zext<64>(extract<7:0>(v7899)) & 0x3f))
  t214 = (v7922 ^ v7873)
  t215 = (v7915 ^ v7893)
  t216 = (v7931 * v7880)
  t217 = (v7938 ^ v7739)
  t218 = (v7949 ^ v7942)
  t219 = (v7444 * v7621)
  t220 = (v7958 + v7962)
  t221 = (v7951 | v7924)
  t222 = concat(0x0, ((v7995 == 1) ? 0x1 : 0x0))
  t223 = (v8001 ^ v7999)
  t224 = (v8003 * v7999)
  t225 = (v8014 >> 0x3c)
  t226 = (v8023 >> 0x20)
  t227 = (v8025 >> (zext<64>(extract<7:0>(v8016)) & 0x3f))
  t228 = (v8032 ^ v8010)
  t229 = (v8052 * v7999)
  t230 = (v8059 ^ v7739)
  t231 = concat(0x0, ((v8085 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v8131)
  t233 = (v8132 * v7854)
  t234 = zext<?>(v8288)
  t235 = concat(extract<63:8>(v8289), ((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7659)))
  t236 = (v8298 - v8139)
  t237 = zext<?>(v8309)
  t238 = (v8300 * v8310)
  t239 = (v8323 + v8139)
  t240 = (v8519 - v8511)
  t241 = (v8529 + v8521)
  t242 = zext<?>(v8742)
  t243 = concat(extract<63:8>(v8743), (extract<7:0>(v8740) & (((~(v7335) & ~(v7339)) == 1) ? 0x1 : 0x0)))
  t244 = (v8754 - v8543)
  t245 = zext<?>(v8765)
  t246 = (v8756 * v8766)
  t247 = (v8961 - v8543)
  t248 = (v8968 - v8779)
  t249 = (v8984 + v8976)
  t250 = concat(0x0, (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))
  t251 = (v9040 ^ v9036)
  t252 = (v9042 * v9036)
  t253 = (v9053 >> 0x3c)
  t254 = (v9062 >> 0x20)
  t255 = (v9064 >> (zext<64>(extract<7:0>(v9055)) & 0x3f))
  t256 = (v9071 ^ v9049)
  t257 = (v9087 ^ v9085)
  t258 = (v9089 * v9085)
  t259 = (v9100 >> 0x3c)
  t260 = (v9109 >> 0x20)
  t261 = (v9111 >> (zext<64>(extract<7:0>(v9102)) & 0x3f))
  t262 = (v9078 * v9036)
  t263 = (v9118 ^ v9096)
  t264 = (v9129 * v9085)
  t265 = (v9136 ^ v9125)
  t266 = (v9149 ^ v9147)
  t267 = (v9151 * v9147)
  t268 = (v9162 >> 0x3c)
  t269 = (v9171 >> 0x20)
  t270 = (v9173 >> (zext<64>(extract<7:0>(v9164)) & 0x3f))
  t271 = (v9187 ^ v9140)
  t272 = (v9180 ^ v9158)
  t273 = (v9196 * v9147)
  t274 = (v9203 ^ v9125)
  t275 = (v9214 ^ v9207)
  t276 = zext<?>(v9223)
  t277 = concat(extract<63:8>(v9224), (extract<7:0>(v9021) & (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0)))
  t278 = (v9233 + v8543)
  t279 = (v9243 - v9235)
  t280 = zext<?>(v9254)
  t281 = (v9245 * v9255)
  t282 = (v9216 | v9189)
  t283 = concat(extract<63:8>(v9224), ((v9277 == 1) ? 0x1 : 0x0))
  t284 = (v9298 ^ v9296)
  t285 = (v9300 * v9296)
  t286 = (v9311 >> 0x3c)
  t287 = (v9320 >> 0x20)
  t288 = (v9322 >> (zext<64>(extract<7:0>(v9313)) & 0x3f))
  t289 = (v9329 ^ v9307)
  t290 = (v9353 * v9296)
  t291 = concat(extract<63:8>(v9224), (((v9277 == 1) ? 0x1 : 0x0) & (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0)))
  t292 = (v9360 ^ v9125)
  t293 = concat(0x0, ((v9393 == 1) ? 0x1 : 0x0))
  t294 = (v9038 ^ v9397)
  t295 = (v9399 * v9397)
  t296 = (v9410 >> 0x3c)
  t297 = (v9419 >> 0x20)
  t298 = (v9421 >> (zext<64>(extract<7:0>(v9412)) & 0x3f))
  t299 = zext<?>(v9436)
  t300 = zext<?>(v9439)
  t301 = (v9428 ^ v9406)
  t302 = (v9447 * v9397)
  t303 = (v9454 ^ v9125)
  t304 = (v9235 + v9465)
  t305 = (v9475 ^ v9477)
  t306 = (v9465 + v7377)
  t307 = (v9505 + v9497)
  t308 = (v9497 - v9479)
  t309 = (v9534 + v9526)
  t310 = (v9526 + v9458)
  t311 = (v9458 - v8543)
  t312 = (v9552 - v8779)
  t313 = (v9568 - v9268)
  t314 = (v9584 + v9576)
  t315 = (v9467 + v9268)
  t316 = (v9602 + v9594)
  t317 = (v9586 * v9440)
  t318 = (v9604 + v9612)
  t319 = (v9536 * v9624)
  t320 = (v9544 - v9626)
  t321 = (v9638 + v9630)
  t322 = (v9640 * v9440)
  t323 = (v9440 | v9624)
  t324 = (v9672 - v9674)
  t325 = (v9688 | v9697)
  t326 = (v9706 | v9652)
  t327 = (v9676 * v9722)
  t328 = (v9729 + v9674)
  t329 = (v9774 - v9776)
  t330 = -(v9776)
  t331 = (v9778 + v9796)
  t332 = (v9806 * v9690)
  t333 = (v9814 * v9690)
  t334 = (v9690 * v9798)
  t335 = (v9788 - v9826)
  t336 = (v9830 + v9796)
  t337 = (v9798 - v9826)
  t338 = (v9826 + v7255)
  t339 = (v9838 * v9761)
  t340 = (v9846 - v9862)
  t341 = (v9854 + v9862)
  t342 = (v9866 * v9652)
  t343 = (v9874 + v9882)
  t344 = (v9905 ^ v9477)
  t345 = (v9918 - v9907)
  t346 = (v9936 + v9934)
  t347 = (v9907 + v9914)
  t348 = (v9954 + v9946)
  t349 = (v9938 * v9722)
  t350 = (v9956 + v9964)
  t351 = (v9987 ^ v9477)
  t352 = (v9996 - v9989)
  t353 = (v10006 + v9998)
  t354 = (v10008 * v9722)
  t355 = (v10020 + v9989)
  t356 = (v10022 + v10016)
  t357 = (v10049 ^ v9477)
  t358 = (v10051 - v10058)
  t359 = (v10068 + v10060)
  t360 = (v10070 * v9652)
  t361 = (v10078 + v10058)
  t362 = (v9626 + v9479)
  t363 = (v10109 + v10101)
  t364 = (v10111 + v9648)
  t365 = (v10173 + v9822)
  t366 = (v10175 * v9754)
  t367 = (v9822 - v10183)
  t368 = (v10195 + v10187)
  t369 = (v10197 * v9652)
  t370 = (v9808 + v7377)
  t371 = (v10209 + v10183)
  t372 = (v10217 + v10205)
  t373 = (v10233 + v10225)
  t374 = (v10235 + v9616)
  t375 = extract<63:56>(v2048)
  t376 = extract<55:48>(v2048)
  t377 = extract<47:40>(v2048)
  t378 = extract<39:32>(v2048)
  t379 = extract<31:24>(v2048)
  t380 = extract<23:16>(v2048)
  t381 = extract<15:8>(v2048)
  t382 = extract<63:56>(v2050)
  t383 = extract<55:48>(v2050)
  t384 = extract<47:40>(v2050)
  t385 = extract<39:32>(v2050)
  t386 = extract<31:24>(v2050)
  t387 = extract<23:16>(v2050)
  t388 = extract<15:8>(v2050)
  t389 = extract<63:56>(v2054)
  t390 = extract<55:48>(v2054)
  t391 = extract<47:40>(v2054)
  t392 = extract<39:32>(v2054)
  t393 = extract<31:24>(v2054)
  t394 = extract<23:16>(v2054)
  t395 = extract<15:8>(v2054)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2053)
  t418 = extract<55:48>(v2053)
  t419 = extract<47:40>(v2053)
  t420 = extract<39:32>(v2053)
  t421 = extract<31:24>(v2053)
  t422 = extract<23:16>(v2053)
  t423 = extract<15:8>(v2053)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2057)
  t432 = extract<55:48>(v2057)
  t433 = extract<47:40>(v2057)
  t434 = extract<39:32>(v2057)
  t435 = extract<31:24>(v2057)
  t436 = extract<23:16>(v2057)
  t437 = extract<15:8>(v2057)
  t438 = extract<63:56>(v2403)
  t439 = extract<55:48>(v2403)
  t440 = extract<47:40>(v2403)
  t441 = extract<39:32>(v2403)
  t442 = extract<31:24>(v2403)
  t443 = extract<23:16>(v2403)
  t444 = extract<15:8>(v2403)
  t445 = extract<63:56>(v2059)
  t446 = extract<55:48>(v2059)
  t447 = extract<47:40>(v2059)
  t448 = extract<39:32>(v2059)
  t449 = extract<31:24>(v2059)
  t450 = extract<23:16>(v2059)
  t451 = extract<15:8>(v2059)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2818)
  t460 = extract<55:48>(v2818)
  t461 = extract<47:40>(v2818)
  t462 = extract<39:32>(v2818)
  t463 = extract<31:24>(v2818)
  t464 = extract<23:16>(v2818)
  t465 = extract<15:8>(v2818)
  t466 = extract<63:56>(v2899)
  t467 = extract<55:48>(v2899)
  t468 = extract<47:40>(v2899)
  t469 = extract<39:32>(v2899)
  t470 = extract<31:24>(v2899)
  t471 = extract<23:16>(v2899)
  t472 = extract<15:8>(v2899)
  t473 = extract<63:56>(v2945)
  t474 = extract<55:48>(v2945)
  t475 = extract<47:40>(v2945)
  t476 = extract<39:32>(v2945)
  t477 = extract<31:24>(v2945)
  t478 = extract<23:16>(v2945)
  t479 = extract<15:8>(v2945)
  t480 = extract<63:56>(v2831)
  t481 = extract<55:48>(v2831)
  t482 = extract<47:40>(v2831)
  t483 = extract<39:32>(v2831)
  t484 = extract<31:24>(v2831)
  t485 = extract<23:16>(v2831)
  t486 = extract<15:8>(v2831)
  t487 = extract<63:56>(v3219)
  t488 = extract<55:48>(v3219)
  t489 = extract<47:40>(v3219)
  t490 = extract<39:32>(v3219)
  t491 = extract<31:24>(v3219)
  t492 = extract<23:16>(v3219)
  t493 = extract<15:8>(v3219)
  t494 = (v3878 - v3885)
  t495 = (extract<31:0>(v3902) & extract<31:0>(v3812))
  t496 = (v5177 - v5184)
  t497 = extract<63:56>(v5419)
  t498 = extract<55:48>(v5419)
  t499 = extract<47:40>(v5419)
  t500 = extract<39:32>(v5419)
  t501 = extract<31:24>(v5419)
  t502 = extract<23:16>(v5419)
  t503 = extract<15:8>(v5419)
  t504 = extract<63:56>(v5536)
  t505 = extract<55:48>(v5536)
  t506 = extract<47:40>(v5536)
  t507 = extract<39:32>(v5536)
  t508 = extract<31:24>(v5536)
  t509 = extract<23:16>(v5536)
  t510 = extract<15:8>(v5536)
  t511 = extract<63:56>(v5689)
  t512 = extract<55:48>(v5689)
  t513 = extract<47:40>(v5689)
  t514 = extract<39:32>(v5689)
  t515 = extract<31:24>(v5689)
  t516 = extract<23:16>(v5689)
  t517 = extract<15:8>(v5689)
  t518 = extract<63:56>(v5833)
  t519 = extract<55:48>(v5833)
  t520 = extract<47:40>(v5833)
  t521 = extract<39:32>(v5833)
  t522 = extract<31:24>(v5833)
  t523 = extract<23:16>(v5833)
  t524 = extract<15:8>(v5833)
  t525 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5842, v5843, v5844, v5845, v5846, v5847, v5848, v5849)
  t526 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t527 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t528 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t529 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5780, v5781, v5782, v5783, v5784, v5785, v5786, v5787)
  t530 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t531 = concat(v5698, v5699, v5700, v5701, v5702, v5703, v5704, v5705, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t532 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t533 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t534 = concat(v5545, v5546, v5547, v5548, v5549, v5550, v5551, v5552, v5465, v5466, v5467, v5468, v5469, v5470, v5471, v5472)
  t535 = extract<63:56>(v6908)
  t536 = extract<55:48>(v6908)
  t537 = extract<47:40>(v6908)
  t538 = extract<39:32>(v6908)
  t539 = extract<31:24>(v6908)
  t540 = extract<23:16>(v6908)
  t541 = extract<15:8>(v6908)
  t542 = extract<63:56>(v6929)
  t543 = extract<55:48>(v6929)
  t544 = extract<47:40>(v6929)
  t545 = extract<39:32>(v6929)
  t546 = extract<31:24>(v6929)
  t547 = extract<23:16>(v6929)
  t548 = extract<15:8>(v6929)
  t549 = extract<63:56>(v6064)
  t550 = extract<55:48>(v6064)
  t551 = extract<47:40>(v6064)
  t552 = extract<39:32>(v6064)
  t553 = extract<31:24>(v6064)
  t554 = extract<23:16>(v6064)
  t555 = extract<15:8>(v6064)
  t556 = extract<63:56>(v6990)
  t557 = extract<55:48>(v6990)
  t558 = extract<47:40>(v6990)
  t559 = extract<39:32>(v6990)
  t560 = extract<31:24>(v6990)
  t561 = extract<23:16>(v6990)
  t562 = extract<15:8>(v6990)
  t563 = extract<63:56>(v7003)
  t564 = extract<55:48>(v7003)
  t565 = extract<47:40>(v7003)
  t566 = extract<39:32>(v7003)
  t567 = extract<31:24>(v7003)
  t568 = extract<23:16>(v7003)
  t569 = extract<15:8>(v7003)
  t570 = (v7022 - v7033)
  t571 = extract<63:56>(v7084)
  t572 = extract<55:48>(v7084)
  t573 = extract<47:40>(v7084)
  t574 = extract<39:32>(v7084)
  t575 = extract<31:24>(v7084)
  t576 = extract<23:16>(v7084)
  t577 = extract<15:8>(v7084)
  t578 = extract<63:56>(v7130)
  t579 = extract<55:48>(v7130)
  t580 = extract<47:40>(v7130)
  t581 = extract<39:32>(v7130)
  t582 = extract<31:24>(v7130)
  t583 = extract<23:16>(v7130)
  t584 = extract<15:8>(v7130)
  t585 = extract<63:56>(v7016)
  t586 = extract<55:48>(v7016)
  t587 = extract<47:40>(v7016)
  t588 = extract<39:32>(v7016)
  t589 = extract<31:24>(v7016)
  t590 = extract<23:16>(v7016)
  t591 = extract<15:8>(v7016)
  t592 = extract<63:56>(v7191)
  t593 = extract<55:48>(v7191)
  t594 = extract<47:40>(v7191)
  t595 = extract<39:32>(v7191)
  t596 = extract<31:24>(v7191)
  t597 = extract<23:16>(v7191)
  t598 = extract<15:8>(v7191)
  t599 = extract<63:56>(v7255)
  t600 = extract<55:48>(v7255)
  t601 = extract<47:40>(v7255)
  t602 = extract<39:32>(v7255)
  t603 = extract<31:24>(v7255)
  t604 = extract<23:16>(v7255)
  t605 = extract<15:8>(v7255)
  t606 = extract<63:56>(v7229)
  t607 = extract<55:48>(v7229)
  t608 = extract<47:40>(v7229)
  t609 = extract<39:32>(v7229)
  t610 = extract<31:24>(v7229)
  t611 = extract<23:16>(v7229)
  t612 = extract<15:8>(v7229)
  t613 = (v7022 - v7324)
  t614 = extract<63:56>(v7404)
  t615 = extract<55:48>(v7404)
  t616 = extract<47:40>(v7404)
  t617 = extract<39:32>(v7404)
  t618 = extract<31:24>(v7404)
  t619 = extract<23:16>(v7404)
  t620 = extract<15:8>(v7404)
  t621 = extract<63:56>(v7631)
  t622 = extract<55:48>(v7631)
  t623 = extract<47:40>(v7631)
  t624 = extract<39:32>(v7631)
  t625 = extract<31:24>(v7631)
  t626 = extract<23:16>(v7631)
  t627 = extract<15:8>(v7631)
  t628 = extract<63:56>(v7713)
  t629 = extract<55:48>(v7713)
  t630 = extract<47:40>(v7713)
  t631 = extract<39:32>(v7713)
  t632 = extract<31:24>(v7713)
  t633 = extract<23:16>(v7713)
  t634 = extract<15:8>(v7713)
  t635 = extract<63:56>(v7964)
  t636 = extract<55:48>(v7964)
  t637 = extract<47:40>(v7964)
  t638 = extract<39:32>(v7964)
  t639 = extract<31:24>(v7964)
  t640 = extract<23:16>(v7964)
  t641 = extract<15:8>(v7964)
  t642 = extract<63:56>(v8039)
  t643 = extract<55:48>(v8039)
  t644 = extract<47:40>(v8039)
  t645 = extract<39:32>(v8039)
  t646 = extract<31:24>(v8039)
  t647 = extract<23:16>(v8039)
  t648 = extract<15:8>(v8039)
  t649 = (v8063 - v8070)
  t650 = (extract<31:0>(v8087) & extract<31:0>(v7997))
  t651 = extract<31:0>(v7621)
  t652 = ((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7659))
  t653 = zext<?>(v8308)
  t654 = extract<63:56>(v8310)
  t655 = extract<55:48>(v8310)
  t656 = extract<47:40>(v8310)
  t657 = extract<39:32>(v8310)
  t658 = extract<31:24>(v8309)
  t659 = extract<23:16>(v8309)
  t660 = extract<15:8>(v8309)
  t661 = extract<31:0>(v8740)
  t662 = (extract<7:0>(v8740) & (((~(v7335) & ~(v7339)) == 1) ? 0x1 : 0x0))
  t663 = zext<?>(v8764)
  t664 = extract<63:56>(v8766)
  t665 = extract<55:48>(v8766)
  t666 = extract<47:40>(v8766)
  t667 = extract<39:32>(v8766)
  t668 = extract<31:24>(v8765)
  t669 = extract<23:16>(v8765)
  t670 = extract<15:8>(v8765)
  t671 = extract<63:56>(v8836)
  t672 = extract<55:48>(v8836)
  t673 = extract<47:40>(v8836)
  t674 = extract<39:32>(v8836)
  t675 = extract<31:24>(v8836)
  t676 = extract<23:16>(v8836)
  t677 = extract<15:8>(v8836)
  t678 = (v8740 - v9011)
  t679 = extract<63:56>(v8740)
  t680 = extract<55:48>(v8740)
  t681 = extract<47:40>(v8740)
  t682 = extract<39:32>(v8740)
  t683 = extract<31:24>(v8740)
  t684 = extract<23:16>(v8740)
  t685 = extract<15:8>(v8740)
  t686 = extract<31:0>(v9021)
  t687 = (extract<7:0>(v9021) & (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))
  t688 = zext<?>(v9253)
  t689 = extract<63:56>(v9255)
  t690 = extract<55:48>(v9255)
  t691 = extract<47:40>(v9255)
  t692 = extract<39:32>(v9255)
  t693 = extract<31:24>(v9254)
  t694 = extract<23:16>(v9254)
  t695 = extract<15:8>(v9254)
  t696 = extract<63:56>(v9281)
  t697 = extract<55:48>(v9281)
  t698 = extract<47:40>(v9281)
  t699 = extract<39:32>(v9281)
  t700 = extract<31:24>(v9281)
  t701 = extract<23:16>(v9281)
  t702 = extract<15:8>(v9281)
  t703 = extract<63:56>(v9340)
  t704 = extract<55:48>(v9340)
  t705 = extract<47:40>(v9340)
  t706 = extract<39:32>(v9340)
  t707 = extract<31:24>(v9340)
  t708 = extract<23:16>(v9340)
  t709 = extract<15:8>(v9340)
  t710 = (v9371 - v9378)
  t711 = (((v9277 == 1) ? 0x1 : 0x0) & (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))
  t712 = zext<?>(v9435)
  t713 = (extract<31:0>(v9395) & v9436)
  t714 = extract<63:56>(v9479)
  t715 = extract<55:48>(v9479)
  t716 = extract<47:40>(v9479)
  t717 = extract<39:32>(v9479)
  t718 = extract<31:24>(v9479)
  t719 = extract<23:16>(v9479)
  t720 = extract<15:8>(v9479)
  t721 = extract<63:56>(v9507)
  t722 = extract<55:48>(v9507)
  t723 = extract<47:40>(v9507)
  t724 = extract<39:32>(v9507)
  t725 = extract<31:24>(v9507)
  t726 = extract<23:16>(v9507)
  t727 = extract<15:8>(v9507)
  t728 = extract<63:56>(v9616)
  t729 = extract<55:48>(v9616)
  t730 = extract<47:40>(v9616)
  t731 = extract<39:32>(v9616)
  t732 = extract<31:24>(v9616)
  t733 = extract<23:16>(v9616)
  t734 = extract<15:8>(v9616)
  t735 = extract<63:56>(v9733)
  t736 = extract<55:48>(v9733)
  t737 = extract<47:40>(v9733)
  t738 = extract<39:32>(v9733)
  t739 = extract<31:24>(v9733)
  t740 = extract<23:16>(v9733)
  t741 = extract<15:8>(v9733)
  t742 = extract<63:56>(v9754)
  t743 = extract<55:48>(v9754)
  t744 = extract<47:40>(v9754)
  t745 = extract<39:32>(v9754)
  t746 = extract<63:56>(v9886)
  t747 = extract<55:48>(v9886)
  t748 = extract<47:40>(v9886)
  t749 = extract<39:32>(v9886)
  t750 = extract<31:24>(v9886)
  t751 = extract<23:16>(v9886)
  t752 = extract<15:8>(v9886)
  t753 = extract<63:56>(v9968)
  t754 = extract<55:48>(v9968)
  t755 = extract<47:40>(v9968)
  t756 = extract<39:32>(v9968)
  t757 = extract<31:24>(v9968)
  t758 = extract<23:16>(v9968)
  t759 = extract<15:8>(v9968)
  t760 = extract<63:56>(v10030)
  t761 = extract<55:48>(v10030)
  t762 = extract<47:40>(v10030)
  t763 = extract<39:32>(v10030)
  t764 = extract<31:24>(v10030)
  t765 = extract<23:16>(v10030)
  t766 = extract<15:8>(v10030)
  t767 = extract<63:56>(v10082)
  t768 = extract<55:48>(v10082)
  t769 = extract<47:40>(v10082)
  t770 = extract<39:32>(v10082)
  t771 = extract<31:24>(v10082)
  t772 = extract<23:16>(v10082)
  t773 = extract<15:8>(v10082)
  t774 = extract<63:56>(v10119)
  t775 = extract<55:48>(v10119)
  t776 = extract<47:40>(v10119)
  t777 = extract<39:32>(v10119)
  t778 = extract<31:24>(v10119)
  t779 = extract<23:16>(v10119)
  t780 = extract<15:8>(v10119)
  t781 = extract<63:56>(v10154)
  t782 = extract<55:48>(v10154)
  t783 = extract<47:40>(v10154)
  t784 = extract<39:32>(v10154)
  t785 = extract<31:24>(v10154)
  t786 = extract<23:16>(v10154)
  t787 = extract<15:8>(v10154)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142746f1f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14191890a: mov rbp, rsp
    rbp = v2783;

    // 0x141918914: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14191891c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141918925: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14191892d: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141918935: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14191893d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x14191896d: mov rcx, r9
    rcx = v2867;

    // 0x141918973: mov rsi, rcx
    rsi = v2871;

    // 0x141918986: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141918992: imul rdi, r11
    rdi = v2891;

    // 0x14191899c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419189a8: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1419189b7: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141918a03: mov r10, rcx
    r10 = v2871;

    // 0x141918a0c: mov rdi, r14
    rdi = v2833;

    // 0x141918a1c: imul r10, r11
    r10 = v3056;

    // 0x141918a52: mov r14, r8
    r14 = v3102;

    // 0x141918a55: lea r8, [rdx + rbx]
    r8 = t1;

    // 0x141918a59: mov rbx, r13
    rbx = v2835;

    // 0x141918a5c: sub r8, r13
    r8 = t2;

    // 0x141918a5f: imul r8, r11
    r8 = v3125;

    // 0x141918a63: mov r13, r11
    r13 = v2865;

    // 0x141918a7e: sub rdx, r8
    rdx = t3;

    // 0x141918a81: mov r11, r14
    r11 = v3119;

    // 0x141918a87: mov r14, rbx
    r14 = v3123;

    // 0x141918a8a: add r11, r8
    r11 = t4;

    // 0x141918a91: mov r8, rax
    r8 = v3156;

    // 0x141918a98: add r11, rdx
    r11 = v3194;

    // 0x141918aa9: mov rbx, r15
    rbx = v2837;

    // 0x141918ad3: mov r11, rdi
    r11 = v3052;

    // 0x141918ad6: mov rax, r14
    rax = v3192;

    // 0x141918aec: mov rdx, rbx
    rdx = v3240;

    // 0x141918aff: imul rbx, r13
    rbx = v3328;

    // 0x141918b24: add r15, r11
    r15 = v3385;

    // 0x141918b44: imul r9, r13
    r9 = v3424;

    // 0x141918b48: mov r8, r13
    r8 = v3137;

    // 0x141918b65: mov rdi, rdx
    rdi = v3316;

    // 0x141918b72: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x141918b76: mov r14, rdx
    r14 = v3478;

    // 0x141918b79: xor r14, rbx
    r14 = t5;

    // 0x141918b7c: imul r14, rbx
    r14 = t6;

    // 0x141918b80: mov rcx, r14
    rcx = v3489;

    // 0x141918b83: shr rcx, 0x3c
    rcx = t7;

    // 0x141918b87: mov r9, r14
    r9 = v3489;

    // 0x141918b8a: shr r9, 0x20
    r9 = t8;

    // 0x141918b8e: shr r9, cl
    r9 = t9;

    // 0x141918ba5: xor r9, r14
    r9 = t10;

    // 0x141918ba8: imul r9, rbx
    r9 = t11;

    // 0x141918bb6: mov rbx, rdx
    rbx = v3478;

    // 0x141918bb9: xor rbx, r11
    rbx = t12;

    // 0x141918bbc: imul rbx, r11
    rbx = t13;

    // 0x141918bc0: mov rcx, rbx
    rcx = v3569;

    // 0x141918bc3: shr rcx, 0x3c
    rcx = t14;

    // 0x141918bc7: mov r14, rbx
    r14 = v3569;

    // 0x141918bca: shr r14, 0x20
    r14 = t15;

    // 0x141918bce: shr r14, cl
    r14 = t16;

    // 0x141918bd1: xor r14, rbx
    r14 = t17;

    // 0x141918bd4: imul r14, r11
    r14 = t18;

    // 0x141918bd8: xor r14, r9
    r14 = t19;

    // 0x141918bec: mov r13, rdx
    r13 = v3478;

    // 0x141918bef: xor r13, r12
    r13 = t20;

    // 0x141918bf2: imul r13, r12
    r13 = t21;

    // 0x141918bf6: mov rcx, r13
    rcx = v3638;

    // 0x141918bf9: shr rcx, 0x3c
    rcx = t22;

    // 0x141918bfd: mov rbx, r13
    rbx = v3638;

    // 0x141918c00: shr rbx, 0x20
    rbx = t23;

    // 0x141918c04: shr rbx, cl
    rbx = t24;

    // 0x141918c11: add r11, r14
    r11 = t25;

    // 0x141918c14: xor rbx, r13
    rbx = t26;

    // 0x141918c17: imul rbx, r12
    rbx = t27;

    // 0x141918c1b: xor rbx, r9
    rbx = t28;

    // 0x141918c28: mov r12, rdx
    r12 = v3478;

    // 0x141918c2b: mov rax, rdx
    rax = v3478;

    // 0x141918c2e: xor r12, r14
    r12 = t29;

    // 0x141918c31: imul r12, r14
    r12 = t30;

    // 0x141918c35: mov rcx, r12
    rcx = v3708;

    // 0x141918c38: shr rcx, 0x3c
    rcx = t31;

    // 0x141918c3c: mov r13, r12
    r13 = v3708;

    // 0x141918c3f: shr r13, 0x20
    r13 = t32;

    // 0x141918c43: shr r13, cl
    r13 = t33;

    // 0x141918c50: xor rcx, rbx
    rcx = t34;

    // 0x141918c53: xor r13, r12
    r13 = t35;

    // 0x141918c56: imul r13, r14
    r13 = t36;

    // 0x141918c5a: xor r13, r9
    r13 = t37;

    // 0x141918c67: xor r14, r13
    r14 = t38;

    // 0x141918c6a: imul rsi, r8
    rsi = v3259;

    // 0x141918c6e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3070;

    // 0x141918c7b: or r14, rcx
    r14 = t39;

    // 0x141918c7e: sete bl
    rbx = t40;

    // 0x141918c8b: mov r12, rax
    r12 = v3699;

    // 0x141918c8e: xor r12, r14
    r12 = t41;

    // 0x141918c91: imul r12, r14
    r12 = t42;

    // 0x141918c95: mov rcx, r12
    rcx = v3825;

    // 0x141918c98: shr rcx, 0x3c
    rcx = t43;

    // 0x141918c9c: mov r13, r12
    r13 = v3825;

    // 0x141918c9f: shr r13, 0x20
    r13 = t44;

    // 0x141918ca3: shr r13, cl
    r13 = t45;

    // 0x141918ca6: mov rax, qword ptr [rbp - 0x18]
    rax = v3006;

    // 0x141918cae: xor r13, r12
    r13 = t46;

    // 0x141918cb1: imul r13, r14
    r13 = t47;

    // 0x141918cb5: xor r13, r9
    r13 = t48;

    // 0x141918cc7: sete sil
    rsi = t49;

    // 0x141918cd5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2932;

    // 0x141918cd9: mov r14, rdx
    r14 = v3906;

    // 0x141918cdc: xor r14, r10
    r14 = v3904;

    // 0x141918ce3: mov rcx, r14
    rcx = v3917;

    // 0x141918cea: mov r9, r14
    r9 = v3917;

    // 0x141918cf4: and esi, ebx
    rsi = t50;

    // 0x141918cf6: imul rsi, r11
    rsi = t51;

    // 0x141918d0b: mov rbx, rdx
    rbx = v3906;

    // 0x141918d0e: xor rbx, r11
    rbx = v3969;

    // 0x141918d15: mov rcx, rbx
    rcx = v3980;

    // 0x141918d1c: mov r10, rbx
    r10 = v3980;

    // 0x141918d3a: mov rbx, rdx
    rbx = v3906;

    // 0x141918d3d: xor rbx, r11
    rbx = v4027;

    // 0x141918d44: mov rcx, rbx
    rcx = v4038;

    // 0x141918d4b: mov r14, rbx
    r14 = v4038;

    // 0x141918d89: sub r14, rsi
    r14 = t52;

    // 0x141918d93: imul r14, rax
    r14 = v4114;

    // 0x141918dab: mov rbx, rdx
    rbx = v3906;

    // 0x141918dae: xor rbx, rax
    rbx = v4155;

    // 0x141918db5: mov rcx, rbx
    rcx = v4166;

    // 0x141918dbc: mov r12, rbx
    r12 = v4166;

    // 0x141918de2: mov rbx, rcx
    rbx = v4230;

    // 0x141918def: mov r12, rdx
    r12 = v3906;

    // 0x141918df2: xor r12, rax
    r12 = v4234;

    // 0x141918df9: mov rcx, r12
    rcx = v4245;

    // 0x141918e00: mov rdx, r12
    rdx = v4245;

    // 0x141918e25: add r14, rsi
    r14 = t53;

    // 0x141918e28: mov rax, rdx
    rax = v4305;

    // 0x141918e2b: sub rax, r14
    rax = t54;

    // 0x141918e38: add r11, rax
    r11 = t55;

    // 0x141918e3f: add r11, r14
    r11 = v4323;

    // 0x141918e4c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2958;

    // 0x141918e50: mov rax, rdx
    rax = v4365;

    // 0x141918e5a: mov rcx, rax
    rcx = v4376;

    // 0x141918e61: mov rsi, rax
    rsi = v4376;

    // 0x141918e78: mov r12, rdx
    r12 = v4365;

    // 0x141918e7b: mov rbx, rdx
    rbx = v4365;

    // 0x141918e85: mov rcx, r12
    rcx = v4425;

    // 0x141918e8c: mov rax, r12
    rax = v4425;

    // 0x141918e93: shr rax, cl
    rax = v4440;

    // 0x141918eae: mov r14, rdx
    r14 = v4365;

    // 0x141918eb8: mov rcx, r14
    rcx = v4487;

    // 0x141918ebf: mov r12, r14
    r12 = v4487;

    // 0x141918eed: mov rdx, rdi
    rdx = v3474;

    // 0x141918ef3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3156;

    // 0x141918f04: sub r10, r11
    r10 = t56;

    // 0x141918f24: mov r14, rbx
    r14 = v4416;

    // 0x141918f2e: mov rcx, r14
    rcx = v4612;

    // 0x141918f35: mov r13, r14
    r13 = v4612;

    // 0x141918f49: mov r12, qword ptr [rbp - 8]
    r12 = v3219;

    // 0x141918f4d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3779;

    // 0x141918f7e: mov r9, rdi
    r9 = v4699;

    // 0x141918f8f: mov rdi, rbx
    rdi = v4416;

    // 0x141918f99: mov rcx, rdi
    rcx = v4730;

    // 0x141918fa0: mov r8, rdi
    r8 = v4730;

    // 0x141918fb4: sub r8, r11
    r8 = t57;

    // 0x141918fb7: sub r8, r10
    r8 = v4777;

    // 0x141918fc4: add rax, r8
    rax = t58;

    // 0x141918fcb: mov r14, rax
    r14 = v4803;

    // 0x141918fdf: mov rsi, rdx
    rsi = v4552;

    // 0x141918ff3: mov r9, qword ptr [rbp - 0x28]
    r9 = v2899;

    // 0x141918ff7: mov r8, r9
    r8 = v4847;

    // 0x141918ffa: xor r8, rdi
    r8 = t59;

    // 0x141918ffd: imul r8, rdi
    r8 = t60;

    // 0x141919001: mov rcx, r8
    rcx = v4858;

    // 0x141919004: shr rcx, 0x3c
    rcx = t61;

    // 0x141919008: mov rdx, r8
    rdx = v4858;

    // 0x14191900b: shr rdx, 0x20
    rdx = t62;

    // 0x14191900f: shr rdx, cl
    rdx = t63;

    // 0x141919012: xor rdx, r8
    rdx = t64;

    // 0x14191901f: mov rax, r9
    rax = v4847;

    // 0x141919022: xor rax, r13
    rax = t65;

    // 0x141919025: imul rax, r13
    rax = t66;

    // 0x141919029: mov rcx, rax
    rcx = v4905;

    // 0x14191902c: shr rcx, 0x3c
    rcx = t67;

    // 0x141919030: mov r8, rax
    r8 = v4905;

    // 0x141919033: shr r8, 0x20
    r8 = t68;

    // 0x141919037: shr r8, cl
    r8 = t69;

    // 0x14191903a: imul rdx, rdi
    rdx = t70;

    // 0x14191903e: xor r8, rax
    r8 = t71;

    // 0x141919041: imul r8, r13
    r8 = t72;

    // 0x141919045: xor r8, rdx
    r8 = t73;

    // 0x141919052: mov rdi, r9
    rdi = v4847;

    // 0x141919055: xor rdi, rax
    rdi = t74;

    // 0x141919058: imul rdi, rax
    rdi = t75;

    // 0x14191905c: mov rcx, rdi
    rcx = v4967;

    // 0x14191905f: shr rcx, 0x3c
    rcx = t76;

    // 0x141919063: mov r13, rdi
    r13 = v4967;

    // 0x141919066: shr r13, 0x20
    r13 = t77;

    // 0x14191906a: shr r13, cl
    r13 = t78;

    // 0x141919077: xor rcx, r8
    rcx = t79;

    // 0x14191907a: xor r13, rdi
    r13 = t80;

    // 0x14191907d: imul r13, rax
    r13 = t81;

    // 0x141919081: xor r13, rdx
    r13 = t82;

    // 0x14191908e: xor rax, r13
    rax = t83;

    // 0x14191909b: add rdi, r11
    rdi = v4355;

    // 0x1419190a8: sub r8, rdi
    r8 = t84;

    // 0x1419190b7: or rax, rcx
    rax = t85;

    // 0x1419190cc: sete r13b
    r13 = t86;

    // 0x1419190da: mov rax, r9
    rax = v4847;

    // 0x1419190dd: xor rax, rsi
    rax = t87;

    // 0x1419190e0: imul rax, rsi
    rax = t88;

    // 0x1419190e4: mov rcx, rax
    rcx = v5113;

    // 0x1419190e7: shr rcx, 0x3c
    rcx = t89;

    // 0x1419190eb: mov r15, rax
    r15 = v5113;

    // 0x1419190ee: shr r15, 0x20
    r15 = t90;

    // 0x1419190f2: shr r15, cl
    r15 = t91;

    // 0x1419190ff: mov r12, qword ptr [rbp - 0x88]
    r12 = v3446;

    // 0x141919106: mov r14, qword ptr [rbp - 0x80]
    r14 = v3528;

    // 0x14191910e: xor r15, rax
    r15 = t92;

    // 0x141919111: imul r15, rsi
    r15 = t93;

    // 0x141919118: xor r15, rdx
    r15 = t94;

    // 0x14191912a: sete sil
    rsi = t95;

    // 0x141919138: xor r9, rax
    r9 = t96;

    // 0x14191913b: imul r9, rax
    r9 = t97;

    // 0x14191913f: mov rcx, r9
    rcx = v5212;

    // 0x141919142: shr rcx, 0x3c
    rcx = t98;

    // 0x141919146: mov r15, r9
    r15 = v5212;

    // 0x141919149: shr r15, 0x20
    r15 = t99;

    // 0x14191914d: shr r15, cl
    r15 = t100;

    // 0x141919156: xor r15, r9
    r15 = t101;

    // 0x141919159: imul r15, rax
    r15 = t102;

    // 0x14191915d: xor r15, rdx
    r15 = t103;

    // 0x141919160: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2805;

    // 0x141919164: add rdi, rbx
    rdi = t104;

    // 0x141919171: mov r12, qword ptr [rbp - 0x60]
    r12 = v4552;

    // 0x1419191a1: add rbx, r15
    rbx = t105;

    // 0x1419191a4: sub r15, r11
    r15 = t106;

    // 0x1419191a7: sub r15, r10
    r15 = v5355;

    // 0x1419191aa: sub r15, qword ptr [rbp - 0x68]
    r15 = v5363;

    // 0x1419191ae: sub r15, r8
    r15 = v5371;

    // 0x1419191bb: add r10, r15
    r10 = t107;

    // 0x1419191be: add rdi, r8
    rdi = v5270;

    // 0x1419191cb: add r13, rdi
    r13 = t108;

    // 0x1419191d2: add r13, r10
    r13 = v5407;

    // 0x1419191d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5061;

    // 0x1419191dd: sub rbx, rax
    rbx = v5347;

    // 0x1419191ea: add r8, rbx
    r8 = t109;

    // 0x1419191f1: or rsi, rcx
    rsi = v5427;

    // 0x1419191f4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x1419191fe: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2818;

    // 0x141919202: mov r9, qword ptr [rbp - 0x10]
    r9 = v5087;

    // 0x141919206: sub rdi, r9
    rdi = v5475;

    // 0x141919209: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4276;

    // 0x14191920d: mov r10, rdx
    r10 = v5487;

    // 0x141919210: mov r11, qword ptr [rbp - 0x70]
    r11 = v4122;

    // 0x141919214: or r10, r11
    r10 = v5491;

    // 0x141919217: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4575;

    // 0x14191921b: or r11, rbx
    r11 = v5491;

    // 0x14191921e: or r11, rdx
    r11 = v5502;

    // 0x141919221: or r11, rsi
    r11 = v5509;

    // 0x141919224: mov rdx, qword ptr [rbp - 8]
    rdx = v4699;

    // 0x141919228: or r11, rdx
    r11 = v5516;

    // 0x14191922b: imul rdi, r11
    rdi = v5479;

    // 0x14191922f: add rdi, r9
    rdi = v5532;

    // 0x141919236: mov r9, rcx
    r9 = v5462;

    // 0x141919239: or rdx, rbx
    rdx = v5500;

    // 0x14191923c: mov rcx, rdx
    rcx = v5557;

    // 0x141919243: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2831;

    // 0x14191924a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3044;

    // 0x141919251: sub rbx, rdi
    rbx = t110;

    // 0x141919254: mov r14, qword ptr [rbp - 0x38]
    r14 = v2958;

    // 0x141919265: add rbx, r15
    rbx = t111;

    // 0x141919272: imul rdi, r10
    rdi = v5609;

    // 0x141919287: imul rdx, r10
    rdx = v5617;

    // 0x14191928b: imul r10, rbx
    r10 = v5601;

    // 0x14191928f: sub r14, r10
    r14 = t112;

    // 0x141919292: add r14, r15
    r14 = t113;

    // 0x141919295: sub rbx, r10
    rbx = t114;

    // 0x141919298: add r10, qword ptr [rbp - 0x50]
    r10 = t115;

    // 0x1419192a0: sub rbx, r14
    rbx = v5649;

    // 0x1419192a3: add r10, r14
    r10 = v5657;

    // 0x1419192aa: add r10, rbx
    r10 = v5677;

    // 0x1419192c1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3052;

    // 0x1419192c8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2932;

    // 0x1419192d2: mov r15, rbx
    r15 = v5729;

    // 0x1419192f2: imul rbx, r11
    rbx = v5741;

    // 0x14191930d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2945;

    // 0x141919314: sub r14, r10
    r14 = t116;

    // 0x141919321: add rbx, r14
    rbx = t117;

    // 0x141919324: imul rbx, r11
    rbx = v5811;

    // 0x141919335: add r11, rbx
    r11 = t118;

    // 0x14191934c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5087;

    // 0x141919350: sub r10, rcx
    r10 = v5854;

    // 0x141919364: add r11, rcx
    r11 = v5861;

    // 0x14191936e: add rax, qword ptr [rbp - 0x28]
    rax = v5282;

    // 0x14191937f: add rcx, r8
    rcx = v5914;

    // 0x14191939f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5310;

    // 0x1419193a3: add rcx, rax
    rcx = v5955;

    // 0x1419193bf: sub rdx, rax
    rdx = v5625;

    // 0x1419193d7: add rdi, rax
    rdi = v6012;

    // 0x1419193da: add rdi, rcx
    rdi = v6020;

    // 0x1419193ea: add rax, r13
    rax = t119;

    // 0x1419193ed: mov r12, r9
    r12 = v5555;

    // 0x1419193f7: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5922;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5957;

    // 0x14038d65a: mov rsp, r12
    rsp = v6054;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t120;
    zmm0 = t121;
    zmm0 = t122;
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;

    // 0x14038d691: mov r12, rsp
    r12 = v6876;

    // 0x141d1b3c5: mov rax, qword ptr [r12]
    rax = v5419;

    // 0x141d1b3d3: add rcx, rax
    rcx = t130;

    // 0x141d1b3e4: add rdx, rax
    rdx = t131;

    // 0x141d1b3ef: add rcx, qword ptr [r12 + 0xc0]
    rcx = t132;

    // 0x141d1b401: add rax, rcx
    rax = t133;

    // 0x14191890a: mov rbp, rsp
    rbp = v6968;

    // 0x141918914: mov rax, qword ptr [r12]
    rax = v6908;

    // 0x14191891c: mov rax, qword ptr [r12 + 8]
    rax = v5536;

    // 0x141918925: mov rbx, qword ptr [r12 + 0x88]
    rbx = v5689;

    // 0x14191893d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6929;

    // 0x14191894f: xor rdx, r15
    rdx = t134;

    // 0x141918962: seta r11b
    r11 = t135;

    // 0x14191896d: mov rcx, r9
    rcx = v7052;

    // 0x141918973: mov rsi, rcx
    rsi = v7056;

    // 0x141918976: sub rsi, rdx
    rsi = t136;

    // 0x141918983: add rdi, rsi
    rdi = t137;

    // 0x141918986: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141918992: imul rdi, r11
    rdi = t138;

    // 0x141918996: add rdx, r14
    rdx = t139;

    // 0x141918999: add rdx, rdi
    rdx = t140;

    // 0x1419189a8: mov rsi, qword ptr [r12 + 0x170]
    rsi = v5833;

    // 0x1419189e2: xor rdx, r15
    rdx = t141;

    // 0x1419189ef: add rax, rdx
    rax = t142;

    // 0x141918a00: xor rsi, r15
    rsi = t143;

    // 0x141918a03: mov r10, rcx
    r10 = v7056;

    // 0x141918a06: sub r10, rsi
    r10 = t144;

    // 0x141918a09: add rsi, r14
    rsi = t145;

    // 0x141918a0c: mov rdi, r14
    rdi = v7018;

    // 0x141918a19: add r10, rdx
    r10 = t146;

    // 0x141918a1c: imul r10, r11
    r10 = t147;

    // 0x141918a2a: add rax, rsi
    rax = t148;

    // 0x141918a42: xor r8, r15
    r8 = t149;

    // 0x141918a4f: sub rdx, r8
    rdx = t150;

    // 0x141918a52: mov r14, r8
    r14 = v7287;

    // 0x141918a55: lea r8, [rdx + rbx]
    r8 = t151;

    // 0x141918a59: mov rbx, r13
    rbx = v7020;

    // 0x141918a5c: sub r8, r13
    r8 = t152;

    // 0x141918a5f: imul r8, r11
    r8 = t153;

    // 0x141918a63: mov r13, r11
    r13 = v7050;

    // 0x141918a75: seta al
    rax = t154;

    // 0x141918a7b: add rdx, r9
    rdx = t155;

    // 0x141918a7e: sub rdx, r8
    rdx = t156;

    // 0x141918a81: mov r11, r14
    r11 = v7304;

    // 0x141918a84: add r11, rbx
    r11 = t157;

    // 0x141918a87: mov r14, rbx
    r14 = v7308;

    // 0x141918a8a: add r11, r8
    r11 = t158;

    // 0x141918a8d: imul rdx, rax
    rdx = t159;

    // 0x141918a91: mov r8, rax
    r8 = v7341;

    // 0x141918a98: add r11, rdx
    r11 = t160;

    // 0x141918aa9: mov rbx, r15
    rbx = v7022;

    // 0x141918aac: xor rdx, r15
    rdx = t161;

    // 0x141918aaf: sub rdx, rsi
    rdx = t162;

    // 0x141918abc: add rsi, rdx
    rsi = t163;

    // 0x141918ac9: xor rdx, r15
    rdx = t164;

    // 0x141918ad3: mov r11, rdi
    r11 = v7237;

    // 0x141918ad6: mov rax, r14
    rax = v7377;

    // 0x141918adc: add r11, rdx
    r11 = t165;

    // 0x141918ae9: xor r15, rbx
    r15 = t166;

    // 0x141918aec: mov rdx, rbx
    rdx = v7425;

    // 0x141918aef: sub r11, r15
    r11 = t167;

    // 0x141918afc: add rbx, r11
    rbx = t168;

    // 0x141918aff: imul rbx, r13
    rbx = t169;

    // 0x141918b03: sub r9, r15
    r9 = t170;

    // 0x141918b06: sub r9, rbx
    r9 = t171;

    // 0x141918b13: add r11, r9
    r11 = t172;

    // 0x141918b16: add r15, r14
    r15 = t173;

    // 0x141918b1d: add r15, rbx
    r15 = t174;

    // 0x141918b20: imul r11, r8
    r11 = t175;

    // 0x141918b24: add r15, r11
    r15 = t176;

    // 0x141918b31: xor r11, rdx
    r11 = t177;

    // 0x141918b34: sub rcx, r11
    rcx = t178;

    // 0x141918b41: add r9, rcx
    r9 = t179;

    // 0x141918b44: imul r9, r13
    r9 = t180;

    // 0x141918b48: mov r8, r13
    r8 = v7322;

    // 0x141918b4b: add r11, rdi
    r11 = t181;

    // 0x141918b4e: add r11, r9
    r11 = t182;

    // 0x141918b62: xor r11, rdx
    r11 = t183;

    // 0x141918b65: mov rdi, rdx
    rdi = v7501;

    // 0x141918b72: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7003;

    // 0x141918b76: mov r14, rdx
    r14 = v7663;

    // 0x141918b79: xor r14, rbx
    r14 = t184;

    // 0x141918b7c: imul r14, rbx
    r14 = t185;

    // 0x141918b80: mov rcx, r14
    rcx = v7674;

    // 0x141918b83: shr rcx, 0x3c
    rcx = t186;

    // 0x141918b87: mov r9, r14
    r9 = v7674;

    // 0x141918b8a: shr r9, 0x20
    r9 = t187;

    // 0x141918b8e: shr r9, cl
    r9 = t188;

    // 0x141918b9e: add rcx, r11
    rcx = t189;

    // 0x141918ba5: xor r9, r14
    r9 = t190;

    // 0x141918ba8: imul r9, rbx
    r9 = t191;

    // 0x141918bb6: mov rbx, rdx
    rbx = v7663;

    // 0x141918bb9: xor rbx, r11
    rbx = t192;

    // 0x141918bbc: imul rbx, r11
    rbx = t193;

    // 0x141918bc0: mov rcx, rbx
    rcx = v7754;

    // 0x141918bc3: shr rcx, 0x3c
    rcx = t194;

    // 0x141918bc7: mov r14, rbx
    r14 = v7754;

    // 0x141918bca: shr r14, 0x20
    r14 = t195;

    // 0x141918bce: shr r14, cl
    r14 = t196;

    // 0x141918bd1: xor r14, rbx
    r14 = t197;

    // 0x141918bd4: imul r14, r11
    r14 = t198;

    // 0x141918bd8: xor r14, r9
    r14 = t199;

    // 0x141918bec: mov r13, rdx
    r13 = v7663;

    // 0x141918bef: xor r13, r12
    r13 = t200;

    // 0x141918bf2: imul r13, r12
    r13 = t201;

    // 0x141918bf6: mov rcx, r13
    rcx = v7823;

    // 0x141918bf9: shr rcx, 0x3c
    rcx = t202;

    // 0x141918bfd: mov rbx, r13
    rbx = v7823;

    // 0x141918c00: shr rbx, 0x20
    rbx = t203;

    // 0x141918c04: shr rbx, cl
    rbx = t204;

    // 0x141918c11: add r11, r14
    r11 = t205;

    // 0x141918c14: xor rbx, r13
    rbx = t206;

    // 0x141918c17: imul rbx, r12
    rbx = t207;

    // 0x141918c1b: xor rbx, r9
    rbx = t208;

    // 0x141918c28: mov r12, rdx
    r12 = v7663;

    // 0x141918c2b: mov rax, rdx
    rax = v7663;

    // 0x141918c2e: xor r12, r14
    r12 = t209;

    // 0x141918c31: imul r12, r14
    r12 = t210;

    // 0x141918c35: mov rcx, r12
    rcx = v7893;

    // 0x141918c38: shr rcx, 0x3c
    rcx = t211;

    // 0x141918c3c: mov r13, r12
    r13 = v7893;

    // 0x141918c3f: shr r13, 0x20
    r13 = t212;

    // 0x141918c43: shr r13, cl
    r13 = t213;

    // 0x141918c50: xor rcx, rbx
    rcx = t214;

    // 0x141918c53: xor r13, r12
    r13 = t215;

    // 0x141918c56: imul r13, r14
    r13 = t216;

    // 0x141918c5a: xor r13, r9
    r13 = t217;

    // 0x141918c67: xor r14, r13
    r14 = t218;

    // 0x141918c6a: imul rsi, r8
    rsi = t219;

    // 0x141918c6e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7255;

    // 0x141918c72: add rsi, rdx
    rsi = t220;

    // 0x141918c7b: or r14, rcx
    r14 = t221;

    // 0x141918c7e: sete bl
    rbx = t222;

    // 0x141918c8b: mov r12, rax
    r12 = v7884;

    // 0x141918c8e: xor r12, r14
    r12 = t223;

    // 0x141918c91: imul r12, r14
    r12 = t224;

    // 0x141918c95: mov rcx, r12
    rcx = v8010;

    // 0x141918c98: shr rcx, 0x3c
    rcx = t225;

    // 0x141918c9c: mov r13, r12
    r13 = v8010;

    // 0x141918c9f: shr r13, 0x20
    r13 = t226;

    // 0x141918ca3: shr r13, cl
    r13 = t227;

    // 0x141918ca6: mov rax, qword ptr [rbp - 0x18]
    rax = v7191;

    // 0x141918cae: xor r13, r12
    r13 = t228;

    // 0x141918cb1: imul r13, r14
    r13 = t229;

    // 0x141918cb5: xor r13, r9
    r13 = t230;

    // 0x141918cc7: sete sil
    rsi = t231;

    // 0x141918cd5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7117;

    // 0x141918cd9: mov r14, rdx
    r14 = v8091;

    // 0x141918cdc: xor r14, r10
    r14 = v8089;

    // 0x141918ce3: mov rcx, r14
    rcx = v8102;

    // 0x141918cea: mov r9, r14
    r9 = v8102;

    // 0x141918cf4: and esi, ebx
    rsi = t232;

    // 0x141918cf6: imul rsi, r11
    rsi = t233;

    // 0x141918d0b: mov rbx, rdx
    rbx = v8091;

    // 0x141918d0e: xor rbx, r11
    rbx = v8154;

    // 0x141918d15: mov rcx, rbx
    rcx = v8165;

    // 0x141918d1c: mov r10, rbx
    r10 = v8165;

    // 0x141918d3a: mov rbx, rdx
    rbx = v8091;

    // 0x141918d3d: xor rbx, r11
    rbx = v8212;

    // 0x141918d44: mov rcx, rbx
    rcx = v8223;

    // 0x141918d4b: mov r14, rbx
    r14 = v8223;

    // 0x141918d79: mov ebx, r8d
    rbx = t234;

    // 0x141918d7c: and bl, dil
    rbx = t235;

    // 0x141918d89: sub r14, rsi
    r14 = t236;

    // 0x141918d8c: movzx eax, bl
    rax = t237;

    // 0x141918d93: imul r14, rax
    r14 = t238;

    // 0x141918dab: mov rbx, rdx
    rbx = v8091;

    // 0x141918dae: xor rbx, rax
    rbx = v8343;

    // 0x141918db5: mov rcx, rbx
    rcx = v8354;

    // 0x141918dbc: mov r12, rbx
    r12 = v8354;

    // 0x141918de2: mov rbx, rcx
    rbx = v8418;

    // 0x141918def: mov r12, rdx
    r12 = v8091;

    // 0x141918df2: xor r12, rax
    r12 = v8422;

    // 0x141918df9: mov rcx, r12
    rcx = v8433;

    // 0x141918e00: mov rdx, r12
    rdx = v8433;

    // 0x141918e25: add r14, rsi
    r14 = t239;

    // 0x141918e28: mov rax, rdx
    rax = v8493;

    // 0x141918e2b: sub rax, r14
    rax = t240;

    // 0x141918e38: add r11, rax
    r11 = t241;

    // 0x141918e3f: add r11, r14
    r11 = v8511;

    // 0x141918e4c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7143;

    // 0x141918e50: mov rax, rdx
    rax = v8553;

    // 0x141918e53: xor rax, r9
    rax = v8551;

    // 0x141918e5a: mov rcx, rax
    rcx = v8564;

    // 0x141918e61: mov rsi, rax
    rsi = v8564;

    // 0x141918e78: mov r12, rdx
    r12 = v8553;

    // 0x141918e7b: mov rbx, rdx
    rbx = v8553;

    // 0x141918e7e: xor r12, r14
    r12 = v8600;

    // 0x141918e85: mov rcx, r12
    rcx = v8613;

    // 0x141918e8c: mov rax, r12
    rax = v8613;

    // 0x141918e93: shr rax, cl
    rax = v8628;

    // 0x141918eae: mov r14, rdx
    r14 = v8553;

    // 0x141918eb1: xor r14, r9
    r14 = v8664;

    // 0x141918eb8: mov rcx, r14
    rcx = v8675;

    // 0x141918ebf: mov r12, r14
    r12 = v8675;

    // 0x141918eed: mov rdx, rdi
    rdx = v7659;

    // 0x141918ef0: mov r9d, edx
    r9 = t242;

    // 0x141918ef3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7341;

    // 0x141918ef7: and r9b, dil
    r9 = t243;

    // 0x141918f04: sub r10, r11
    r10 = t244;

    // 0x141918f07: movzx r9d, r9b
    r9 = t245;

    // 0x141918f0f: imul r10, r9
    r10 = t246;

    // 0x141918f24: mov r14, rbx
    r14 = v8604;

    // 0x141918f27: xor r14, r9
    r14 = v8792;

    // 0x141918f2e: mov rcx, r14
    rcx = v8803;

    // 0x141918f35: mov r13, r14
    r13 = v8803;

    // 0x141918f49: mov r12, qword ptr [rbp - 8]
    r12 = v7404;

    // 0x141918f4d: mov r8, qword ptr [rbp - 0x20]
    r8 = v7964;

    // 0x141918f7e: mov r9, rdi
    r9 = v8890;

    // 0x141918f8f: mov rdi, rbx
    rdi = v8604;

    // 0x141918f92: xor rdi, rsi
    rdi = v8910;

    // 0x141918f99: mov rcx, rdi
    rcx = v8921;

    // 0x141918fa0: mov r8, rdi
    r8 = v8921;

    // 0x141918fb4: sub r8, r11
    r8 = t247;

    // 0x141918fb7: sub r8, r10
    r8 = t248;

    // 0x141918fc4: add rax, r8
    rax = t249;

    // 0x141918fcb: mov r14, rax
    r14 = v8994;

    // 0x141918fdf: mov rsi, rdx
    rsi = v8740;

    // 0x141918fe6: seta bl
    rbx = t250;

    // 0x141918ff3: mov r9, qword ptr [rbp - 0x28]
    r9 = v7084;

    // 0x141918ff7: mov r8, r9
    r8 = v9038;

    // 0x141918ffa: xor r8, rdi
    r8 = t251;

    // 0x141918ffd: imul r8, rdi
    r8 = t252;

    // 0x141919001: mov rcx, r8
    rcx = v9049;

    // 0x141919004: shr rcx, 0x3c
    rcx = t253;

    // 0x141919008: mov rdx, r8
    rdx = v9049;

    // 0x14191900b: shr rdx, 0x20
    rdx = t254;

    // 0x14191900f: shr rdx, cl
    rdx = t255;

    // 0x141919012: xor rdx, r8
    rdx = t256;

    // 0x14191901f: mov rax, r9
    rax = v9038;

    // 0x141919022: xor rax, r13
    rax = t257;

    // 0x141919025: imul rax, r13
    rax = t258;

    // 0x141919029: mov rcx, rax
    rcx = v9096;

    // 0x14191902c: shr rcx, 0x3c
    rcx = t259;

    // 0x141919030: mov r8, rax
    r8 = v9096;

    // 0x141919033: shr r8, 0x20
    r8 = t260;

    // 0x141919037: shr r8, cl
    r8 = t261;

    // 0x14191903a: imul rdx, rdi
    rdx = t262;

    // 0x14191903e: xor r8, rax
    r8 = t263;

    // 0x141919041: imul r8, r13
    r8 = t264;

    // 0x141919045: xor r8, rdx
    r8 = t265;

    // 0x141919052: mov rdi, r9
    rdi = v9038;

    // 0x141919055: xor rdi, rax
    rdi = t266;

    // 0x141919058: imul rdi, rax
    rdi = t267;

    // 0x14191905c: mov rcx, rdi
    rcx = v9158;

    // 0x14191905f: shr rcx, 0x3c
    rcx = t268;

    // 0x141919063: mov r13, rdi
    r13 = v9158;

    // 0x141919066: shr r13, 0x20
    r13 = t269;

    // 0x14191906a: shr r13, cl
    r13 = t270;

    // 0x141919077: xor rcx, r8
    rcx = t271;

    // 0x14191907a: xor r13, rdi
    r13 = t272;

    // 0x14191907d: imul r13, rax
    r13 = t273;

    // 0x141919081: xor r13, rdx
    r13 = t274;

    // 0x14191908e: xor rax, r13
    rax = t275;

    // 0x141919091: mov r13d, esi
    r13 = t276;

    // 0x141919094: and r13b, bl
    r13 = t277;

    // 0x141919097: lea rdi, [r10 + r14]
    rdi = v8779;

    // 0x14191909b: add rdi, r11
    rdi = t278;

    // 0x1419190a8: sub r8, rdi
    r8 = t279;

    // 0x1419190ab: movzx esi, r13b
    rsi = t280;

    // 0x1419190b3: imul r8, rsi
    r8 = t281;

    // 0x1419190b7: or rax, rcx
    rax = t282;

    // 0x1419190c4: mov rax, qword ptr [rax + r15]
    rax = v8836;

    // 0x1419190cc: sete r13b
    r13 = t283;

    // 0x1419190da: mov rax, r9
    rax = v9038;

    // 0x1419190dd: xor rax, rsi
    rax = t284;

    // 0x1419190e0: imul rax, rsi
    rax = t285;

    // 0x1419190e4: mov rcx, rax
    rcx = v9307;

    // 0x1419190e7: shr rcx, 0x3c
    rcx = t286;

    // 0x1419190eb: mov r15, rax
    r15 = v9307;

    // 0x1419190ee: shr r15, 0x20
    r15 = t287;

    // 0x1419190f2: shr r15, cl
    r15 = t288;

    // 0x1419190ff: mov r12, qword ptr [rbp - 0x88]
    r12 = v7631;

    // 0x141919106: mov r14, qword ptr [rbp - 0x80]
    r14 = v7713;

    // 0x14191910e: xor r15, rax
    r15 = t289;

    // 0x141919111: imul r15, rsi
    r15 = t290;

    // 0x141919115: and r13b, bl
    r13 = t291;

    // 0x141919118: xor r15, rdx
    r15 = t292;

    // 0x14191912a: sete sil
    rsi = t293;

    // 0x141919138: xor r9, rax
    r9 = t294;

    // 0x14191913b: imul r9, rax
    r9 = t295;

    // 0x14191913f: mov rcx, r9
    rcx = v9406;

    // 0x141919142: shr rcx, 0x3c
    rcx = t296;

    // 0x141919146: mov r15, r9
    r15 = v9406;

    // 0x141919149: shr r15, 0x20
    r15 = t297;

    // 0x14191914d: shr r15, cl
    r15 = t298;

    // 0x141919150: movzx ecx, r13b
    rcx = t299;

    // 0x141919154: and esi, ecx
    rsi = t300;

    // 0x141919156: xor r15, r9
    r15 = t301;

    // 0x141919159: imul r15, rax
    r15 = t302;

    // 0x14191915d: xor r15, rdx
    r15 = t303;

    // 0x141919160: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6990;

    // 0x141919164: add rdi, rbx
    rdi = t304;

    // 0x141919171: mov r12, qword ptr [rbp - 0x60]
    r12 = v8740;

    // 0x141919175: xor rax, r12
    rax = t305;

    // 0x14191917c: add rbx, qword ptr [rbp - 0x58]
    rbx = t306;

    // 0x14191918a: add rcx, rbx
    rcx = t307;

    // 0x141919191: sub rbx, rax
    rbx = t308;

    // 0x14191919e: add rax, rbx
    rax = t309;

    // 0x1419191a1: add rbx, r15
    rbx = t310;

    // 0x1419191a4: sub r15, r11
    r15 = t311;

    // 0x1419191a7: sub r15, r10
    r15 = t312;

    // 0x1419191aa: sub r15, qword ptr [rbp - 0x68]
    r15 = v9560;

    // 0x1419191ae: sub r15, r8
    r15 = t313;

    // 0x1419191bb: add r10, r15
    r10 = t314;

    // 0x1419191be: add rdi, r8
    rdi = t315;

    // 0x1419191cb: add r13, rdi
    r13 = t316;

    // 0x1419191ce: imul r10, rsi
    r10 = t317;

    // 0x1419191d2: add r13, r10
    r13 = t318;

    // 0x1419191d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9255;

    // 0x1419191d9: imul rax, rcx
    rax = t319;

    // 0x1419191dd: sub rbx, rax
    rbx = t320;

    // 0x1419191ea: add r8, rbx
    r8 = t321;

    // 0x1419191ed: imul r8, rsi
    r8 = t322;

    // 0x1419191f1: or rsi, rcx
    rsi = t323;

    // 0x1419191f4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6885;

    // 0x1419191fe: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7003;

    // 0x141919202: mov r9, qword ptr [rbp - 0x10]
    r9 = v9281;

    // 0x141919206: sub rdi, r9
    rdi = t324;

    // 0x141919209: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8464;

    // 0x14191920d: mov r10, rdx
    r10 = v9684;

    // 0x141919210: mov r11, qword ptr [rbp - 0x70]
    r11 = v8310;

    // 0x141919214: or r10, r11
    r10 = v9688;

    // 0x141919217: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8766;

    // 0x14191921b: or r11, rbx
    r11 = t325;

    // 0x14191921e: or r11, rdx
    r11 = v9699;

    // 0x141919221: or r11, rsi
    r11 = t326;

    // 0x141919224: mov rdx, qword ptr [rbp - 8]
    rdx = v8890;

    // 0x141919228: or r11, rdx
    r11 = v9713;

    // 0x14191922b: imul rdi, r11
    rdi = t327;

    // 0x14191922f: add rdi, r9
    rdi = t328;

    // 0x141919236: mov r9, rcx
    r9 = v9659;

    // 0x141919239: or rdx, rbx
    rdx = v9697;

    // 0x14191923c: mov rcx, rdx
    rcx = v9754;

    // 0x141919243: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7016;

    // 0x14191924a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7229;

    // 0x141919251: sub rbx, rdi
    rbx = t329;

    // 0x141919254: mov r14, qword ptr [rbp - 0x38]
    r14 = v7143;

    // 0x141919258: sub r14, rdi
    r14 = t330;

    // 0x141919265: add rbx, r15
    rbx = t331;

    // 0x141919272: imul rdi, r10
    rdi = t332;

    // 0x141919287: imul rdx, r10
    rdx = t333;

    // 0x14191928b: imul r10, rbx
    r10 = t334;

    // 0x14191928f: sub r14, r10
    r14 = t335;

    // 0x141919292: add r14, r15
    r14 = t336;

    // 0x141919295: sub rbx, r10
    rbx = t337;

    // 0x141919298: add r10, qword ptr [rbp - 0x50]
    r10 = t338;

    // 0x14191929c: imul r14, rcx
    r14 = t339;

    // 0x1419192a0: sub rbx, r14
    rbx = t340;

    // 0x1419192a3: add r10, r14
    r10 = t341;

    // 0x1419192a6: imul rbx, rsi
    rbx = t342;

    // 0x1419192aa: add r10, rbx
    r10 = t343;

    // 0x1419192be: xor r10, r12
    r10 = t344;

    // 0x1419192c1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7237;

    // 0x1419192c8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7117;

    // 0x1419192cf: sub rbx, r10
    rbx = t345;

    // 0x1419192d2: mov r15, rbx
    r15 = v9926;

    // 0x1419192df: add rbx, r15
    rbx = t346;

    // 0x1419192e2: add r10, r14
    r10 = t347;

    // 0x1419192ef: add r14, r10
    r14 = t348;

    // 0x1419192f2: imul rbx, r11
    rbx = t349;

    // 0x1419192f6: add r14, rbx
    r14 = t350;

    // 0x14191930a: xor r10, r12
    r10 = t351;

    // 0x14191930d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7130;

    // 0x141919314: sub r14, r10
    r14 = t352;

    // 0x141919321: add rbx, r14
    rbx = t353;

    // 0x141919324: imul rbx, r11
    rbx = t354;

    // 0x141919332: add r11, r10
    r11 = t355;

    // 0x141919335: add r11, rbx
    r11 = t356;

    // 0x141919349: xor r10, r12
    r10 = t357;

    // 0x14191934c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9281;

    // 0x141919350: sub r10, rcx
    r10 = t358;

    // 0x14191935d: add r11, r10
    r11 = t359;

    // 0x141919360: imul r11, rsi
    r11 = t360;

    // 0x141919364: add r11, rcx
    r11 = t361;

    // 0x14191936e: add rax, qword ptr [rbp - 0x28]
    rax = t362;

    // 0x14191937c: add rcx, rax
    rcx = t363;

    // 0x14191937f: add rcx, r8
    rcx = t364;

    // 0x14191939f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9507;

    // 0x1419193a3: add rcx, rax
    rcx = v10152;

    // 0x1419193b7: add rax, rdx
    rax = t365;

    // 0x1419193ba: imul rax, qword ptr [rbp - 8]
    rax = t366;

    // 0x1419193bf: sub rdx, rax
    rdx = t367;

    // 0x1419193cc: add rcx, rdx
    rcx = t368;

    // 0x1419193cf: imul rcx, rsi
    rcx = t369;

    // 0x1419193d3: add rdi, qword ptr [rbp - 0x58]
    rdi = t370;

    // 0x1419193d7: add rdi, rax
    rdi = t371;

    // 0x1419193da: add rdi, rcx
    rdi = t372;

    // 0x1419193e7: add rax, rdi
    rax = t373;

    // 0x1419193ea: add rax, r13
    rax = t374;

    // 0x1419193ed: mov r12, r9
    r12 = v9752;

    // 0x1419193f7: pop rbp
    rbp = v6064;

    // 0x14049c7cb: mov rsp, r12
    rsp = v10251;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9733;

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
    rsi = v9886;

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
    rax = v9968;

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
    rdx = v10030;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049c7db: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t417;
    *(uint8_t*)0x7fff001fef3e = t418;
    *(uint8_t*)0x7fff001fef3d = t419;
    *(uint8_t*)0x7fff001fef3c = t420;
    *(uint8_t*)0x7fff001fef3b = t421;
    *(uint8_t*)0x7fff001fef3a = t422;
    *(uint8_t*)0x7fff001fef39 = t423;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t445;
    *(uint8_t*)0x7fff001fef9e = t446;
    *(uint8_t*)0x7fff001fef9d = t447;
    *(uint8_t*)0x7fff001fef9c = t448;
    *(uint8_t*)0x7fff001fef9b = t449;
    *(uint8_t*)0x7fff001fef9a = t450;
    *(uint8_t*)0x7fff001fef99 = t451;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14042553c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142746f30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142746f3e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142746f53: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141918909: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141918918: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141918921: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x14191895f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x795c3813c5bebe4;

    // 0x14191898e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x1419189a4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2932;

    // 0x1419189b0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v2945;

    // 0x1419189bf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2958;

    // 0x1419189cd: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x7fff001fed77 = t480;
    *(uint8_t*)0x7fff001fed76 = t481;
    *(uint8_t*)0x7fff001fed75 = t482;
    *(uint8_t*)0x7fff001fed74 = t483;
    *(uint8_t*)0x7fff001fed73 = t484;
    *(uint8_t*)0x7fff001fed72 = t485;
    *(uint8_t*)0x7fff001fed71 = t486;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x1419189d1: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1419189f2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3006;

    // 0x141918a2d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3070;

    // 0x141918a31: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xf7;
    *(uint8_t*)0x7fff001fed8e = 0xd8;
    *(uint8_t*)0x7fff001fed8d = 0xe0;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0x6c;
    *(uint8_t*)0x7fff001fed8a = 0xfd;
    *(uint8_t*)0x7fff001fed89 = 0x7e;
    *(uint64_t*)0x7fff001fed88 = v3044;

    // 0x141918a72: cmp r15, r11
    *(bytes<0>*)<sym> = 0xfc5f729659527918;

    // 0x141918a94: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3156;

    // 0x141918a9b: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t487;
    *(uint8_t*)0x7fff001fee2e = t488;
    *(uint8_t*)0x7fff001fee2d = t489;
    *(uint8_t*)0x7fff001fee2c = t490;
    *(uint8_t*)0x7fff001fee2b = t491;
    *(uint8_t*)0x7fff001fee2a = t492;
    *(uint8_t*)0x7fff001fee29 = t493;
    *(uint64_t*)0x7fff001fee28 = v3219;

    // 0x141918acc: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3052;

    // 0x141918b19: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3192;

    // 0x141918b51: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x67;
    *(uint8_t*)0x7fff001fedae = 0x5c;
    *(uint8_t*)0x7fff001fedad = 0x8d;
    *(uint8_t*)0x7fff001fedac = 0x80;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0xc1;
    *(uint8_t*)0x7fff001feda9 = 0x1f;
    *(uint64_t*)0x7fff001feda8 = v3446;

    // 0x141918ba1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x2d;
    *(uint8_t*)0x7fff001fedb6 = 0xa;
    *(uint8_t*)0x7fff001fedb5 = 0x8a;
    *(uint8_t*)0x7fff001fedb4 = 0xe;
    *(uint8_t*)0x7fff001fedb3 = 0x98;
    *(uint8_t*)0x7fff001fedb2 = 0xe2;
    *(uint8_t*)0x7fff001fedb1 = 0xc3;
    *(uint64_t*)0x7fff001fedb0 = v3528;

    // 0x141918bdb: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141918c75: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3779;

    // 0x141918caa: mov qword ptr [r10 + rdx], rax
    *(uint64_t*)0x7fff001fed70 = v3854;

    // 0x141918cc4: cmp r13, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x141918cf4: and esi, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x141918d8f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4122;

    // 0x141918ddc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5d763c660c96fede;

    // 0x141918e10: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4276;

    // 0x141918e1e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xf2;
    *(uint8_t*)0x7fff001feda6 = 0x91;
    *(uint8_t*)0x7fff001feda5 = 0xbe;
    *(uint8_t*)0x7fff001feda4 = 0xc3;
    *(uint8_t*)0x7fff001feda3 = 0x50;
    *(uint8_t*)0x7fff001feda2 = 0xd9;
    *(uint8_t*)0x7fff001feda1 = 0xec;
    *(uint64_t*)0x7fff001feda0 = v4305;

    // 0x141918f0b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4575;

    // 0x141918f51: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4645;

    // 0x141918f6c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1eeab646844c61c7;

    // 0x141918f81: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4699;

    // 0x141918fce: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4803;

    // 0x141918fdc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdea80adad3913d9e;

    // 0x141918fe2: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4552;

    // 0x1419190af: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5061;

    // 0x1419190c8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5087;

    // 0x14191910a: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001fed77 = 0x2d;
    *(uint8_t*)0x7fff001fed76 = 0xa;
    *(uint8_t*)0x7fff001fed75 = 0x8a;
    *(uint8_t*)0x7fff001fed74 = 0xe;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xe2;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v5146;

    // 0x141919127: cmp r15, rax
    *(bytes<0>*)<sym> = t496;

    // 0x141919178: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5282;

    // 0x14191918d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5310;

    // 0x1419191fb: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t497;
    *(uint8_t*)0x7fff001fee46 = t498;
    *(uint8_t*)0x7fff001fee45 = t499;
    *(uint8_t*)0x7fff001fee44 = t500;
    *(uint8_t*)0x7fff001fee43 = t501;
    *(uint8_t*)0x7fff001fee42 = t502;
    *(uint8_t*)0x7fff001fee41 = t503;
    *(uint64_t*)0x7fff001fee40 = v5419;

    // 0x141919232: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t504;
    *(uint8_t*)0x7fff001fee4e = t505;
    *(uint8_t*)0x7fff001fee4d = t506;
    *(uint8_t*)0x7fff001fee4c = t507;
    *(uint8_t*)0x7fff001fee4b = t508;
    *(uint8_t*)0x7fff001fee4a = t509;
    *(uint8_t*)0x7fff001fee49 = t510;
    *(uint64_t*)0x7fff001fee48 = v5536;

    // 0x14191923f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5557;

    // 0x1419192ad: mov qword ptr [r9 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t511;
    *(uint8_t*)0x7fff001feece = t512;
    *(uint8_t*)0x7fff001feecd = t513;
    *(uint8_t*)0x7fff001feecc = t514;
    *(uint8_t*)0x7fff001feecb = t515;
    *(uint8_t*)0x7fff001feeca = t516;
    *(uint8_t*)0x7fff001feec9 = t517;
    *(uint64_t*)0x7fff001feec8 = v5689;

    // 0x1419192f9: mov qword ptr [r9 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v5771;

    // 0x141919338: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v5833;

    // 0x141919367: mov qword ptr [r9 + 0x198], r11
    *(uint64_t*)0x7fff001fefd8 = v5885;

    // 0x141919382: mov qword ptr [r9 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5922;

    // 0x1419193a6: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v5957;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6068;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t525;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v5842;
    *(uint8_t*)0x7fff001ff00e = v5843;
    *(uint8_t*)0x7fff001ff00d = v5844;
    *(uint8_t*)0x7fff001ff00c = v5845;
    *(uint8_t*)0x7fff001ff00b = v5846;
    *(uint8_t*)0x7fff001ff00a = v5847;
    *(uint8_t*)0x7fff001ff009 = v5848;
    *(uint128_t*)0x7fff001ff008 = v6154;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t526;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6215;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t527;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6306;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t528;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6367;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t529;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5780;
    *(uint8_t*)0x7fff001fef8e = v5781;
    *(uint8_t*)0x7fff001fef8d = v5782;
    *(uint8_t*)0x7fff001fef8c = v5783;
    *(uint8_t*)0x7fff001fef8b = v5784;
    *(uint8_t*)0x7fff001fef8a = v5785;
    *(uint8_t*)0x7fff001fef89 = v5786;
    *(uint128_t*)0x7fff001fef88 = v6398;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t530;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6429;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t531;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5698;
    *(uint8_t*)0x7fff001fef26 = v5699;
    *(uint8_t*)0x7fff001fef25 = v5700;
    *(uint8_t*)0x7fff001fef24 = v5701;
    *(uint8_t*)0x7fff001fef23 = v5702;
    *(uint8_t*)0x7fff001fef22 = v5703;
    *(uint8_t*)0x7fff001fef21 = v5704;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6610;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t532;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6701;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t533;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6762;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t534;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5545;
    *(uint8_t*)0x7fff001feea6 = v5546;
    *(uint8_t*)0x7fff001feea5 = v5547;
    *(uint8_t*)0x7fff001feea4 = v5548;
    *(uint8_t*)0x7fff001feea3 = v5549;
    *(uint8_t*)0x7fff001feea2 = v5550;
    *(uint8_t*)0x7fff001feea1 = v5551;
    *(uint8_t*)0x7fff001fee9f = v5465;
    *(uint8_t*)0x7fff001fee9e = v5466;
    *(uint8_t*)0x7fff001fee9d = v5467;
    *(uint8_t*)0x7fff001fee9c = v5468;
    *(uint8_t*)0x7fff001fee9b = v5469;
    *(uint8_t*)0x7fff001fee9a = v5470;
    *(uint8_t*)0x7fff001fee99 = v5471;
    *(uint128_t*)0x7fff001fee98 = v6853;

    // 0x141d1b3d6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t535;
    *(uint8_t*)0x7fff001fee9e = t536;
    *(uint8_t*)0x7fff001fee9d = t537;
    *(uint8_t*)0x7fff001fee9c = t538;
    *(uint8_t*)0x7fff001fee9b = t539;
    *(uint8_t*)0x7fff001fee9a = t540;
    *(uint8_t*)0x7fff001fee99 = t541;
    *(uint64_t*)0x7fff001fee98 = v6908;

    // 0x141d1b3e7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t542;
    *(uint8_t*)0x7fff001ff03e = t543;
    *(uint8_t*)0x7fff001ff03d = t544;
    *(uint8_t*)0x7fff001ff03c = t545;
    *(uint8_t*)0x7fff001ff03b = t546;
    *(uint8_t*)0x7fff001ff03a = t547;
    *(uint8_t*)0x7fff001ff039 = t548;
    *(uint64_t*)0x7fff001ff038 = v6929;

    // 0x141918909: push rbp
    *(uint8_t*)0x7fff001fee87 = t549;
    *(uint8_t*)0x7fff001fee86 = t550;
    *(uint8_t*)0x7fff001fee85 = t551;
    *(uint8_t*)0x7fff001fee84 = t552;
    *(uint8_t*)0x7fff001fee83 = t553;
    *(uint8_t*)0x7fff001fee82 = t554;
    *(uint8_t*)0x7fff001fee81 = t555;
    *(uint64_t*)0x7fff001fee80 = v6064;

    // 0x141918918: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = t556;
    *(uint8_t*)0x7fff001fee56 = t557;
    *(uint8_t*)0x7fff001fee55 = t558;
    *(uint8_t*)0x7fff001fee54 = t559;
    *(uint8_t*)0x7fff001fee53 = t560;
    *(uint8_t*)0x7fff001fee52 = t561;
    *(uint8_t*)0x7fff001fee51 = t562;
    *(uint64_t*)0x7fff001fee50 = v6990;

    // 0x141918921: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t563;
    *(uint8_t*)0x7fff001fee3e = t564;
    *(uint8_t*)0x7fff001fee3d = t565;
    *(uint8_t*)0x7fff001fee3c = t566;
    *(uint8_t*)0x7fff001fee3b = t567;
    *(uint8_t*)0x7fff001fee3a = t568;
    *(uint8_t*)0x7fff001fee39 = t569;
    *(uint64_t*)0x7fff001fee38 = v7003;

    // 0x14191895f: cmp r15, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x14191898e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t571;
    *(uint8_t*)0x7fff001fee5e = t572;
    *(uint8_t*)0x7fff001fee5d = t573;
    *(uint8_t*)0x7fff001fee5c = t574;
    *(uint8_t*)0x7fff001fee5b = t575;
    *(uint8_t*)0x7fff001fee5a = t576;
    *(uint8_t*)0x7fff001fee59 = t577;
    *(uint64_t*)0x7fff001fee58 = v7084;

    // 0x1419189a4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v7117;

    // 0x1419189b0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fedcf = t578;
    *(uint8_t*)0x7fff001fedce = t579;
    *(uint8_t*)0x7fff001fedcd = t580;
    *(uint8_t*)0x7fff001fedcc = t581;
    *(uint8_t*)0x7fff001fedcb = t582;
    *(uint8_t*)0x7fff001fedca = t583;
    *(uint8_t*)0x7fff001fedc9 = t584;
    *(uint64_t*)0x7fff001fedc8 = v7130;

    // 0x1419189bf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7143;

    // 0x1419189cd: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x7fff001fedc7 = t585;
    *(uint8_t*)0x7fff001fedc6 = t586;
    *(uint8_t*)0x7fff001fedc5 = t587;
    *(uint8_t*)0x7fff001fedc4 = t588;
    *(uint8_t*)0x7fff001fedc3 = t589;
    *(uint8_t*)0x7fff001fedc2 = t590;
    *(uint8_t*)0x7fff001fedc1 = t591;
    *(uint64_t*)0x7fff001fedc0 = v7016;

    // 0x1419189d1: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v7016;

    // 0x1419189f2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t592;
    *(uint8_t*)0x7fff001fee6e = t593;
    *(uint8_t*)0x7fff001fee6d = t594;
    *(uint8_t*)0x7fff001fee6c = t595;
    *(uint8_t*)0x7fff001fee6b = t596;
    *(uint8_t*)0x7fff001fee6a = t597;
    *(uint8_t*)0x7fff001fee69 = t598;
    *(uint64_t*)0x7fff001fee68 = v7191;

    // 0x141918a2d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee37 = t599;
    *(uint8_t*)0x7fff001fee36 = t600;
    *(uint8_t*)0x7fff001fee35 = t601;
    *(uint8_t*)0x7fff001fee34 = t602;
    *(uint8_t*)0x7fff001fee33 = t603;
    *(uint8_t*)0x7fff001fee32 = t604;
    *(uint8_t*)0x7fff001fee31 = t605;
    *(uint64_t*)0x7fff001fee30 = v7255;

    // 0x141918a31: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001feddf = t606;
    *(uint8_t*)0x7fff001fedde = t607;
    *(uint8_t*)0x7fff001feddd = t608;
    *(uint8_t*)0x7fff001feddc = t609;
    *(uint8_t*)0x7fff001feddb = t610;
    *(uint8_t*)0x7fff001fedda = t611;
    *(uint8_t*)0x7fff001fedd9 = t612;
    *(uint64_t*)0x7fff001fedd8 = v7229;

    // 0x141918a72: cmp r15, r11
    *(bytes<0>*)<sym> = t613;

    // 0x141918a94: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee70 = v7341;

    // 0x141918a9b: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee7f = t614;
    *(uint8_t*)0x7fff001fee7e = t615;
    *(uint8_t*)0x7fff001fee7d = t616;
    *(uint8_t*)0x7fff001fee7c = t617;
    *(uint8_t*)0x7fff001fee7b = t618;
    *(uint8_t*)0x7fff001fee7a = t619;
    *(uint8_t*)0x7fff001fee79 = t620;
    *(uint64_t*)0x7fff001fee78 = v7404;

    // 0x141918acc: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7237;

    // 0x141918b19: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v7377;

    // 0x141918b51: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedff = t621;
    *(uint8_t*)0x7fff001fedfe = t622;
    *(uint8_t*)0x7fff001fedfd = t623;
    *(uint8_t*)0x7fff001fedfc = t624;
    *(uint8_t*)0x7fff001fedfb = t625;
    *(uint8_t*)0x7fff001fedfa = t626;
    *(uint8_t*)0x7fff001fedf9 = t627;
    *(uint64_t*)0x7fff001fedf8 = v7631;

    // 0x141918ba1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee07 = t628;
    *(uint8_t*)0x7fff001fee06 = t629;
    *(uint8_t*)0x7fff001fee05 = t630;
    *(uint8_t*)0x7fff001fee04 = t631;
    *(uint8_t*)0x7fff001fee03 = t632;
    *(uint8_t*)0x7fff001fee02 = t633;
    *(uint8_t*)0x7fff001fee01 = t634;
    *(uint64_t*)0x7fff001fee00 = v7713;

    // 0x141918bdb: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v6885;

    // 0x141918c75: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t635;
    *(uint8_t*)0x7fff001fee66 = t636;
    *(uint8_t*)0x7fff001fee65 = t637;
    *(uint8_t*)0x7fff001fee64 = t638;
    *(uint8_t*)0x7fff001fee63 = t639;
    *(uint8_t*)0x7fff001fee62 = t640;
    *(uint8_t*)0x7fff001fee61 = t641;
    *(uint64_t*)0x7fff001fee60 = v7964;

    // 0x141918caa: mov qword ptr [r10 + rdx], rax
    *(uint8_t*)0x7fff001fedc7 = t642;
    *(uint8_t*)0x7fff001fedc6 = t643;
    *(uint8_t*)0x7fff001fedc5 = t644;
    *(uint8_t*)0x7fff001fedc4 = t645;
    *(uint8_t*)0x7fff001fedc3 = t646;
    *(uint8_t*)0x7fff001fedc2 = t647;
    *(uint8_t*)0x7fff001fedc1 = t648;
    *(uint64_t*)0x7fff001fedc0 = v8039;

    // 0x141918cc4: cmp r13, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x141918cf4: and esi, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x141918d79: mov ebx, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x141918d8c: movzx eax, bl
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x141918d8f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = t654;
    *(uint8_t*)0x7fff001fee16 = t655;
    *(uint8_t*)0x7fff001fee15 = t656;
    *(uint8_t*)0x7fff001fee14 = t657;
    *(uint8_t*)0x7fff001fee13 = t658;
    *(uint8_t*)0x7fff001fee12 = t659;
    *(uint8_t*)0x7fff001fee11 = t660;
    *(uint64_t*)0x7fff001fee10 = v8310;

    // 0x141918ddc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5d763c660c96fede;

    // 0x141918e10: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v8464;

    // 0x141918e1e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xf2;
    *(uint8_t*)0x7fff001fedf6 = 0x91;
    *(uint8_t*)0x7fff001fedf5 = 0xbe;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0xd9;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v8493;

    // 0x141918ef0: mov r9d, edx
    *(bytes<0>*)<sym> = t661;

    // 0x141918f07: movzx r9d, r9b
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x141918f0b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fee0f = t664;
    *(uint8_t*)0x7fff001fee0e = t665;
    *(uint8_t*)0x7fff001fee0d = t666;
    *(uint8_t*)0x7fff001fee0c = t667;
    *(uint8_t*)0x7fff001fee0b = t668;
    *(uint8_t*)0x7fff001fee0a = t669;
    *(uint8_t*)0x7fff001fee09 = t670;
    *(uint64_t*)0x7fff001fee08 = v8766;

    // 0x141918f51: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001fedc7 = t671;
    *(uint8_t*)0x7fff001fedc6 = t672;
    *(uint8_t*)0x7fff001fedc5 = t673;
    *(uint8_t*)0x7fff001fedc4 = t674;
    *(uint8_t*)0x7fff001fedc3 = t675;
    *(uint8_t*)0x7fff001fedc2 = t676;
    *(uint8_t*)0x7fff001fedc1 = t677;
    *(uint64_t*)0x7fff001fedc0 = v8836;

    // 0x141918f6c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xed917d969eb610e3;

    // 0x141918f81: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee78 = v8890;

    // 0x141918fce: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8994;

    // 0x141918fdc: cmp rdx, rax
    *(bytes<0>*)<sym> = t678;

    // 0x141918fe2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee27 = t679;
    *(uint8_t*)0x7fff001fee26 = t680;
    *(uint8_t*)0x7fff001fee25 = t681;
    *(uint8_t*)0x7fff001fee24 = t682;
    *(uint8_t*)0x7fff001fee23 = t683;
    *(uint8_t*)0x7fff001fee22 = t684;
    *(uint8_t*)0x7fff001fee21 = t685;
    *(uint64_t*)0x7fff001fee20 = v8740;

    // 0x141919091: mov r13d, esi
    *(bytes<0>*)<sym> = t686;

    // 0x1419190ab: movzx esi, r13b
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x1419190af: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t689;
    *(uint8_t*)0x7fff001fee66 = t690;
    *(uint8_t*)0x7fff001fee65 = t691;
    *(uint8_t*)0x7fff001fee64 = t692;
    *(uint8_t*)0x7fff001fee63 = t693;
    *(uint8_t*)0x7fff001fee62 = t694;
    *(uint8_t*)0x7fff001fee61 = t695;
    *(uint64_t*)0x7fff001fee60 = v9255;

    // 0x1419190c8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t696;
    *(uint8_t*)0x7fff001fee76 = t697;
    *(uint8_t*)0x7fff001fee75 = t698;
    *(uint8_t*)0x7fff001fee74 = t699;
    *(uint8_t*)0x7fff001fee73 = t700;
    *(uint8_t*)0x7fff001fee72 = t701;
    *(uint8_t*)0x7fff001fee71 = t702;
    *(uint64_t*)0x7fff001fee70 = v9281;

    // 0x14191910a: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001fedc7 = t703;
    *(uint8_t*)0x7fff001fedc6 = t704;
    *(uint8_t*)0x7fff001fedc5 = t705;
    *(uint8_t*)0x7fff001fedc4 = t706;
    *(uint8_t*)0x7fff001fedc3 = t707;
    *(uint8_t*)0x7fff001fedc2 = t708;
    *(uint8_t*)0x7fff001fedc1 = t709;
    *(uint64_t*)0x7fff001fedc0 = v9340;

    // 0x141919127: cmp r15, rax
    *(bytes<0>*)<sym> = t710;

    // 0x141919150: movzx ecx, r13b
    *(bytes<0>*)<sym> = t711;
    *(bytes<0>*)<sym> = t712;

    // 0x141919154: and esi, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x141919178: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t714;
    *(uint8_t*)0x7fff001fee5e = t715;
    *(uint8_t*)0x7fff001fee5d = t716;
    *(uint8_t*)0x7fff001fee5c = t717;
    *(uint8_t*)0x7fff001fee5b = t718;
    *(uint8_t*)0x7fff001fee5a = t719;
    *(uint8_t*)0x7fff001fee59 = t720;
    *(uint64_t*)0x7fff001fee58 = v9479;

    // 0x14191918d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee57 = t721;
    *(uint8_t*)0x7fff001fee56 = t722;
    *(uint8_t*)0x7fff001fee55 = t723;
    *(uint8_t*)0x7fff001fee54 = t724;
    *(uint8_t*)0x7fff001fee53 = t725;
    *(uint8_t*)0x7fff001fee52 = t726;
    *(uint8_t*)0x7fff001fee51 = t727;
    *(uint64_t*)0x7fff001fee50 = v9507;

    // 0x1419191fb: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee9f = t728;
    *(uint8_t*)0x7fff001fee9e = t729;
    *(uint8_t*)0x7fff001fee9d = t730;
    *(uint8_t*)0x7fff001fee9c = t731;
    *(uint8_t*)0x7fff001fee9b = t732;
    *(uint8_t*)0x7fff001fee9a = t733;
    *(uint8_t*)0x7fff001fee99 = t734;
    *(uint64_t*)0x7fff001fee98 = v9616;

    // 0x141919232: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001feea7 = t735;
    *(uint8_t*)0x7fff001feea6 = t736;
    *(uint8_t*)0x7fff001feea5 = t737;
    *(uint8_t*)0x7fff001feea4 = t738;
    *(uint8_t*)0x7fff001feea3 = t739;
    *(uint8_t*)0x7fff001feea2 = t740;
    *(uint8_t*)0x7fff001feea1 = t741;
    *(uint64_t*)0x7fff001feea0 = v9733;

    // 0x14191923f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee7f = t742;
    *(uint8_t*)0x7fff001fee7e = t743;
    *(uint8_t*)0x7fff001fee7d = t744;
    *(uint8_t*)0x7fff001fee7c = t745;
    *(uint8_t*)0x7fff001fee7b = t668;
    *(uint8_t*)0x7fff001fee7a = t669;
    *(uint8_t*)0x7fff001fee79 = t670;
    *(uint64_t*)0x7fff001fee78 = v9754;

    // 0x1419192ad: mov qword ptr [r9 + 0x88], r10
    *(uint8_t*)0x7fff001fef27 = t746;
    *(uint8_t*)0x7fff001fef26 = t747;
    *(uint8_t*)0x7fff001fef25 = t748;
    *(uint8_t*)0x7fff001fef24 = t749;
    *(uint8_t*)0x7fff001fef23 = t750;
    *(uint8_t*)0x7fff001fef22 = t751;
    *(uint8_t*)0x7fff001fef21 = t752;
    *(uint64_t*)0x7fff001fef20 = v9886;

    // 0x1419192f9: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef8f = t753;
    *(uint8_t*)0x7fff001fef8e = t754;
    *(uint8_t*)0x7fff001fef8d = t755;
    *(uint8_t*)0x7fff001fef8c = t756;
    *(uint8_t*)0x7fff001fef8b = t757;
    *(uint8_t*)0x7fff001fef8a = t758;
    *(uint8_t*)0x7fff001fef89 = t759;
    *(uint64_t*)0x7fff001fef88 = v9968;

    // 0x141919338: mov qword ptr [r9 + 0x170], r11
    *(uint8_t*)0x7fff001ff00f = t760;
    *(uint8_t*)0x7fff001ff00e = t761;
    *(uint8_t*)0x7fff001ff00d = t762;
    *(uint8_t*)0x7fff001ff00c = t763;
    *(uint8_t*)0x7fff001ff00b = t764;
    *(uint8_t*)0x7fff001ff00a = t765;
    *(uint8_t*)0x7fff001ff009 = t766;
    *(uint64_t*)0x7fff001ff008 = v10030;

    // 0x141919367: mov qword ptr [r9 + 0x198], r11
    *(uint8_t*)0x7fff001ff037 = t767;
    *(uint8_t*)0x7fff001ff036 = t768;
    *(uint8_t*)0x7fff001ff035 = t769;
    *(uint8_t*)0x7fff001ff034 = t770;
    *(uint8_t*)0x7fff001ff033 = t771;
    *(uint8_t*)0x7fff001ff032 = t772;
    *(uint8_t*)0x7fff001ff031 = t773;
    *(uint64_t*)0x7fff001ff030 = v10082;

    // 0x141919382: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff03f = t774;
    *(uint8_t*)0x7fff001ff03e = t775;
    *(uint8_t*)0x7fff001ff03d = t776;
    *(uint8_t*)0x7fff001ff03c = t777;
    *(uint8_t*)0x7fff001ff03b = t778;
    *(uint8_t*)0x7fff001ff03a = t779;
    *(uint8_t*)0x7fff001ff039 = t780;
    *(uint64_t*)0x7fff001ff038 = v10119;

    // 0x1419193a6: mov qword ptr [r9 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff047 = t781;
    *(uint8_t*)0x7fff001ff046 = t782;
    *(uint8_t*)0x7fff001ff045 = t783;
    *(uint8_t*)0x7fff001ff044 = t784;
    *(uint8_t*)0x7fff001ff043 = t785;
    *(uint8_t*)0x7fff001ff042 = t786;
    *(uint8_t*)0x7fff001ff041 = t787;
    *(uint64_t*)0x7fff001ff040 = v10154;

    // 0x14049c7ce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x49;
    *(uint8_t*)0x7fff001fee91 = 0xc7;
    *(uint64_t*)0x7fff001fee90 = 0x14049c7d3;
```

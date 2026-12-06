# Devirtualized pseudocode — chain bdll_1803ade30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ade30` |
| seed | `0x2c8155a64cdfd023` |
| insns_emulated | `1027` |
| expected_insns | `4514` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803e865d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803e865d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 1196 |
| stmts after lifting | 2095 |
| constant-only writes before fold | 898 |
| constant-only writes after fold  | 898 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 372 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x1803e864c
   rcx = 0x0
   rdx = 0x498a6b5a04d4ee29
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fee38
   rip = 0x1803e865d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2832)
    t2 = zext<?>(v2835)
    t3 = (v2845 * v2815)
    t4 = zext<?>(v2851)
    t5 = zext<?>(v2854)
    t6 = (v2862 >> 0x1b)
    t7 = zext<?>(v2884)
    t8 = zext<?>(v2887)
    t9 = (v2895 >> 0x1b)
   t10 = concat(0x0, (((~(v2924) & ~(v2928)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2932)
   t12 = zext<?>(v2941)
   t13 = zext<?>(v2952)
   t14 = (v2942 << 0x1b)
   t15 = (v2855 | v2960)
   t16 = (v2974 >> 0x36)
   t17 = (v2983 >> 0x36)
   t18 = zext<?>(v2992)
   t19 = concat(0x0, (((~(v3010) & ~(v3014)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3030 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3034)
   t22 = zext<?>(v3042)
   t23 = zext<?>(v3050)
   t24 = (v3051 << 0x36)
   t25 = (v2967 & v3066)
   t26 = (v3068 | v3059)
   t27 = (v3216 - v3075)
   t28 = (v3277 ^ v3275)
   t29 = (v3281 * v3275)
   t30 = (v3292 >> 0x3c)
   t31 = (v3301 >> 0x20)
   t32 = (v3303 >> (zext<64>(extract<7:0>(v3294)) & 0x3f))
   t33 = (v3310 ^ v3288)
   t34 = (v3326 ^ v3324)
   t35 = (v3328 * v3324)
   t36 = (v3339 >> 0x3c)
   t37 = (v3348 >> 0x20)
   t38 = (v3350 >> (zext<64>(extract<7:0>(v3341)) & 0x3f))
   t39 = (v3317 * v3275)
   t40 = (v3357 ^ v3335)
   t41 = (v3368 * v3324)
   t42 = (v3375 ^ v3364)
   t43 = concat(0x0, ((v3401 == 1) ? 0x1 : 0x0))
   t44 = (v3414 ^ v3412)
   t45 = (v3416 * v3412)
   t46 = (v3427 >> 0x3c)
   t47 = (v3436 >> 0x20)
   t48 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t49 = (v3445 ^ v3423)
   t50 = (v3452 * v3412)
   t51 = (v3459 ^ v3364)
   t52 = concat(0x7ffff, ((v3478 == 1) ? 0x1 : 0x0))
   t53 = (v3488 ^ v3486)
   t54 = (v3490 * v3486)
   t55 = (v3501 >> 0x3c)
   t56 = (v3510 >> 0x20)
   t57 = (v3512 >> (zext<64>(extract<7:0>(v3503)) & 0x3f))
   t58 = (v3519 ^ v3497)
   t59 = (v3526 * v3486)
   t60 = zext<?>(v3537)
   t61 = concat(extract<63:8>(v3538), (((v3478 == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)))
   t62 = (v3533 ^ v3364)
   t63 = concat(0x0, ((v3569 == 1) ? 0x1 : 0x0))
   t64 = (v3582 ^ v3580)
   t65 = (v3584 * v3580)
   t66 = (v3595 >> 0x3c)
   t67 = (v3604 >> 0x20)
   t68 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t69 = (v3613 ^ v3591)
   t70 = (v3620 * v3580)
   t71 = (v3633 ^ v3631)
   t72 = (v3637 * v3631)
   t73 = (v3648 >> 0x3c)
   t74 = (v3657 >> 0x20)
   t75 = (v3659 >> (zext<64>(extract<7:0>(v3650)) & 0x3f))
   t76 = (v3666 ^ v3644)
   t77 = (v3682 ^ v3680)
   t78 = (v3695 * v3680)
   t79 = (v3706 >> 0x3c)
   t80 = (v3715 >> 0x20)
   t81 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t82 = (v3673 * v3631)
   t83 = (v3724 ^ v3702)
   t84 = (v3735 * v3680)
   t85 = (v3748 ^ v3746)
   t86 = (v3750 * v3746)
   t87 = (v3761 >> 0x3c)
   t88 = (v3770 >> 0x20)
   t89 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t90 = (v3779 ^ v3757)
   t91 = (v3786 * v3746)
   t92 = zext<?>(v3798)
   t93 = zext<?>(v3801)
   t94 = (v3627 ^ v3731)
   t95 = (v3742 ^ v3731)
   t96 = (v3793 ^ v3731)
   t97 = (v3878 ^ v3871)
   t98 = concat(0x0, ((v3892 == 1) ? 0x1 : 0x0))
   t99 = (v3903 ^ v3864)
  t100 = concat(0x0, ((v3917 == 1) ? 0x1 : 0x0))
  t101 = (v3939 ^ v3857)
  t102 = concat(extract<63:8>(v3635), 0x0)
  t103 = zext<?>(v4245)
  t104 = concat(extract<63:8>(v4246), 0x0)
  t105 = (v3941 | v3887)
  t106 = (v4302 | v3912)
  t107 = concat(0x0, ((v4378 == 0) ? 0x1 : 0x0))
  t108 = concat(0x0, (((v4378 == 0) ? 0x1 : 0x0) & 0x64))
  t109 = zext<?>(v4397)
  t110 = (v4398 | v4349)
  t111 = (v4407 * v4400)
  t112 = (v4413 + v4409)
  t113 = (v4463 ^ v4461)
  t114 = (v4465 * v4461)
  t115 = (v4476 >> 0x3c)
  t116 = (v4485 >> 0x20)
  t117 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
  t118 = (v4494 ^ v4472)
  t119 = (v4501 * v4461)
  t120 = (v4508 ^ v3364)
  t121 = (v4538 ^ v4536)
  t122 = (v4542 * v4536)
  t123 = (v4553 >> 0x3c)
  t124 = (v4562 >> 0x20)
  t125 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
  t126 = (v4571 ^ v4549)
  t127 = (v4587 ^ v4585)
  t128 = (v4591 * v4585)
  t129 = (v4602 >> 0x3c)
  t130 = (v4611 >> 0x20)
  t131 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
  t132 = (v4578 * v4536)
  t133 = (v4620 ^ v4598)
  t134 = (v4631 * v4585)
  t135 = (v4659 * v4661)
  t136 = (v4678 + v4519)
  t137 = (v4680 * v4661)
  t138 = (v4714 - v4688)
  t139 = (v4655 ^ v4627)
  t140 = (v4735 ^ v4728)
  t141 = concat(0xc9ab632a8a2aca, ((v4742 == 1) ? 0x1 : 0x0))
  t142 = (v4774 ^ v4761)
  t143 = (v4776 * v4761)
  t144 = (v4787 >> 0x3c)
  t145 = (v4796 >> 0x20)
  t146 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
  t147 = (v4805 ^ v4783)
  t148 = (v4812 * v4761)
  t149 = (v4819 ^ v4627)
  t150 = (v4830 ^ v4823)
  t151 = concat(0x0, ((v4837 == 1) ? 0x1 : 0x0))
  t152 = (v4858 ^ v4856)
  t153 = (v4860 * v4856)
  t154 = (v4871 >> 0x3c)
  t155 = (v4880 >> 0x20)
  t156 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
  t157 = (v4889 ^ v4867)
  t158 = (v4896 * v4856)
  t159 = (v4903 ^ v4627)
  t160 = concat(0x0, (((v4837 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)))
  t161 = (v4921 ^ v4907)
  t162 = concat(extract<63:8>(v4923), ((v4928 == 1) ? 0x1 : 0x0))
  t163 = (v4951 ^ v4947)
  t164 = (v4953 * v4947)
  t165 = (v4964 >> 0x3c)
  t166 = (v4973 >> 0x20)
  t167 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t168 = (v4982 ^ v4960)
  t169 = (v4998 ^ v4996)
  t170 = (v5000 * v4996)
  t171 = (v5011 >> 0x3c)
  t172 = (v5020 >> 0x20)
  t173 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
  t174 = (v4989 * v4947)
  t175 = (v5029 ^ v5007)
  t176 = (v5040 * v4996)
  t177 = concat(0x0, ((((v4837 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)) & ((v4928 == 1) ? 0x1 : 0x0)))
  t178 = (v5047 ^ v5036)
  t179 = (v5065 ^ v5058)
  t180 = concat(0x995765a598cad9, ((v5072 == 1) ? 0x1 : 0x0))
  t181 = (v5093 ^ v5091)
  t182 = (v5095 * v5091)
  t183 = (v5106 >> 0x3c)
  t184 = (v5115 >> 0x20)
  t185 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t186 = (v5124 ^ v5102)
  t187 = (v5131 * v5091)
  t188 = (v5138 ^ v5036)
  t189 = (v5149 ^ v5142)
  t190 = concat(extract<63:8>(v4589), ((v5156 == 1) ? 0x1 : 0x0))
  t191 = (v5177 ^ v5175)
  t192 = (v5179 * v5175)
  t193 = (v5190 >> 0x3c)
  t194 = (v5199 >> 0x20)
  t195 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
  t196 = (v5208 ^ v5186)
  t197 = (v5314 * v5175)
  t198 = zext<?>(v5325)
  t199 = concat(extract<63:8>(v5326), (((v5156 == 1) ? 0x1 : 0x0) & ((v5072 == 1) ? 0x1 : 0x0)))
  t200 = (v5321 ^ v5036)
  t201 = (v5342 ^ v5335)
  t202 = concat(extract<63:8>(v4589), ((v5349 == 1) ? 0x1 : 0x0))
  t203 = (v5370 ^ v5368)
  t204 = (v5372 * v5368)
  t205 = (v5383 >> 0x3c)
  t206 = (v5392 >> 0x20)
  t207 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
  t208 = (v5401 ^ v5379)
  t209 = (v5408 * v5368)
  t210 = (v5415 ^ v5036)
  t211 = (v4724 + v4688)
  t212 = (v5445 - v5437)
  t213 = (v5455 + v5447)
  t214 = concat(extract<63:8>(v5326), ((((v5156 == 1) ? 0x1 : 0x0) & ((v5072 == 1) ? 0x1 : 0x0)) & ((v5349 == 1) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v5326), (((((v5156 == 1) ? 0x1 : 0x0) & ((v5072 == 1) ? 0x1 : 0x0)) & ((v5349 == 1) ? 0x1 : 0x0)) | ((((v4837 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)) & ((v4928 == 1) ? 0x1 : 0x0))))
  t216 = zext<?>(v5480)
  t217 = zext<?>(v5483)
  t218 = (v5457 * v5484)
  t219 = (v5510 ^ v5508)
  t220 = (v5512 * v5508)
  t221 = (v5523 >> 0x3c)
  t222 = (v5532 >> 0x20)
  t223 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t224 = (v5491 + v5437)
  t225 = (v5541 ^ v5519)
  t226 = (v5556 * v5508)
  t227 = (v5563 ^ v3731)
  t228 = (v4712 - v5548)
  t229 = (v5612 - v5548)
  t230 = (v5614 - v5606)
  t231 = (v5672 + v5622)
  t232 = concat(extract<63:8>(v5622), ((v3946 == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v5622), (((v3946 == 1) ? 0x1 : 0x0) & v3936))
  t234 = concat(extract<63:8>(v5622), ((((v3946 == 1) ? 0x1 : 0x0) & v3936) & 0x1))
  t235 = zext<?>(v5717)
  t236 = zext<?>(v5720)
  t237 = (v5674 * v5721)
  t238 = (v5728 + v5606)
  t239 = (v5734 + v5548)
  t240 = (v5693 - v5548)
  t241 = (v5744 - v5606)
  t242 = (v5752 - v5728)
  t243 = (v5768 - v5736)
  t244 = (v5760 - v5778)
  t245 = (v5790 + v5782)
  t246 = (v5736 + v5217)
  t247 = (v5800 + v5778)
  t248 = (v5832 + v5836)
  t249 = (v5846 * v5836)
  t250 = (v5848 + v5854)
  t251 = (v5858 * v5495)
  t252 = (v5854 - v5866)
  t253 = (v5878 - v5836)
  t254 = (v5888 + v5880)
  t255 = (v5915 | v5732)
  t256 = (v5870 - v5909)
  t257 = (v5935 * v5928)
  t258 = (v5866 + v5838)
  t259 = (v5947 + v5909)
  t260 = (v5955 + v5943)
  t261 = -(v5984)
  t262 = (v5998 * v5984)
  t263 = (v6000 - v5994)
  t264 = (v6004 * v5732)
  t265 = (v6012 + v5994)
  t266 = (v5984 + v6016)
  t267 = -(v6016)
  t268 = (v6040 + v6024)
  t269 = (v6054 * v5243)
  t270 = zext<?>(v6084)
  t271 = (v6101 & v6099)
  t272 = zext<?>(v6112)
  t273 = zext<?>(v6120)
  t274 = (v6128 >> 0x1b)
  t275 = concat(0x0, (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v6154)
  t277 = zext<?>(v6165)
  t278 = zext<?>(v6189)
  t279 = (v6181 << 0x1b)
  t280 = (v6121 | v6197)
  t281 = (v6056 >> 0x36)
  t282 = concat(0x0, ((v6230 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v6234)
  t284 = zext<?>(v6242)
  t285 = concat(extract<63:16>(v6243), extract<15:0>(v6242))
  t286 = zext<?>(v6268)
  t287 = (v6269 << 0x36)
  t288 = (v6278 & v6204)
  t289 = (v6280 | v6271)
  t290 = (v6099 & v6287)
  t291 = (v6294 * v6103)
  t292 = (v6305 >> 0x28)
  t293 = zext<?>(v6314)
  t294 = (v6287 >> 0x28)
  t295 = zext<?>(v6326)
  t296 = zext<?>(v6331)
  t297 = (v6332 << 0x28)
  t298 = (v6340 + v6301)
  t299 = (v6355 * v6347)
  t300 = (v6361 * v6347)
  t301 = (v6357 - v6367)
  t302 = (v6377 + v6367)
  t303 = (v6363 - v6381)
  t304 = (v6383 * v5484)
  t305 = (v6381 + v6391)
  t306 = (v6391 + v6377)
  t307 = -(v6403)
  t308 = (v6419 - v6367)
  t309 = (v6429 + v6421)
  t310 = (v6439 * v6367)
  t311 = (v6395 + v6447)
  t312 = (v6411 - v6447)
  t313 = (v6441 + v6459)
  t314 = (v6467 * v6475)
  t315 = (v6451 + v6477)
  t316 = (v6459 - v6477)
  t317 = (v6497 + v6481)
  t318 = (v6531 | v4737)
  t319 = (v6533 | v4923)
  t320 = concat(0x0, ((v6559 == 0) ? 0x1 : 0x0))
  t321 = (v6563 | v5067)
  t322 = (v6565 | v5151)
  t323 = (0x48d05 + (v6592 + v5820))
  t324 = concat(0x0, ((v6584 == 0) ? 0x1 : 0x0))
  t325 = zext<?>(v6672)
  t326 = (v6691 | v6475)
  t327 = (v6698 | v6673)
  t328 = (v6705 * v6523)
  t329 = (v6744 | v6689)
  t330 = concat(0xffffffff000000, ((v4928 == 1) ? 0x1 : 0x0))
  t331 = concat(0xffffffff000000, (((v4928 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)))
  t332 = concat(0xffffffff000000, ((((v4928 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)) & ((v4837 == 1) ? 0x1 : 0x0)))
  t333 = concat(extract<63:8>(v6673), ((v5156 == 1) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v6673), (((v5156 == 1) ? 0x1 : 0x0) & ((v5349 == 1) ? 0x1 : 0x0)))
  t335 = concat(extract<63:8>(v6673), ((((v5156 == 1) ? 0x1 : 0x0) & ((v5349 == 1) ? 0x1 : 0x0)) & ((v5072 == 1) ? 0x1 : 0x0)))
  t336 = concat(extract<63:8>(v6673), (((((v5156 == 1) ? 0x1 : 0x0) & ((v5349 == 1) ? 0x1 : 0x0)) & ((v5072 == 1) ? 0x1 : 0x0)) | ((((v4928 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)) & ((v4837 == 1) ? 0x1 : 0x0))))
  t337 = zext<?>(v6859)
  t338 = zext<?>(v6874)
  t339 = zext<?>(v6879)
  t340 = zext<?>(v6928)
  t341 = concat(extract<63:8>(v6929), (((v3569 == 1) ? 0x1 : 0x0) & ((v3478 == 1) ? 0x1 : 0x0)))
  t342 = zext<?>(v6939)
  t343 = zext<?>(v6942)
  t344 = zext<?>(v6945)
  t345 = zext<?>(v6953)
  t346 = zext<?>(v6988)
  t347 = concat(extract<63:8>(v6989), (((v3892 == 1) ? 0x1 : 0x0) & ((v3946 == 1) ? 0x1 : 0x0)))
  t348 = concat(0x0, (0x1 & (((v3892 == 1) ? 0x1 : 0x0) & ((v3946 == 1) ? 0x1 : 0x0))))
  t349 = zext<?>(v7008)
  t350 = zext<?>(v7011)
  t351 = zext<?>(v7014)
  t352 = zext<?>(v7022)
  t353 = zext<?>(v7037)
  t354 = (v6812 * v7038)
  t355 = (v7038 * v6802)
  t356 = extract<127:64>((zext<?>(v7038) * 0xffffffff6891a4ad))
  t357 = (v7050 + v7045)
  t358 = (v7049 + v6795)
  t359 = (v7054 + zext<?>(v7064))
  t360 = (v7117 * v7124)
  t361 = (v6793 + v7126)
  t362 = (v7132 - v7130)
  t363 = (v7126 + v7146)
  t364 = (v7168 - v7160)
  t365 = (v7180 + v7170)
  t366 = (v7188 * v7196)
  t367 = (v7146 + v7198)
  t368 = (v7130 + v7202)
  t369 = (v7134 - v7202)
  t370 = (v7226 - v7160)
  t371 = (v7228 + v7152)
  t372 = (v7236 - v7198)
  t373 = (v7250 - v7246)
  t374 = (v7268 + v7266)
  t375 = -(v7160)
  t376 = (v7280 - v6793)
  t377 = (v7288 - v7198)
  t378 = (v7210 + v7246)
  t379 = (v7296 - v7246)
  t380 = (v7270 * v7320)
  t381 = (v7304 + v7322)
  t382 = (v7312 - v7322)
  t383 = (v7344 + v7326)
  t384 = (v7369 * v7124)
  t385 = (v7377 + v7381)
  t386 = (v7377 - v7385)
  t387 = (v7397 + v7389)
  t388 = (v7399 * v7196)
  t389 = (v7389 - v7407)
  t390 = (v7381 + v7411)
  t391 = (v7442 - v7444)
  t392 = (v7454 + v7444)
  t393 = -(v7466)
  t394 = (v7476 + v7458)
  t395 = (v7499 + v4512)
  t396 = (v7501 * v7124)
  t397 = (v7517 - v7509)
  t398 = (v7533 + v7509)
  t399 = (v7545 - v7537)
  t400 = (v7557 + v7537)
  t401 = (v7575 + v7573)
  t402 = (v7577 + v7585)
  t403 = (v7411 - v7431)
  t404 = (v7616 + v7608)
  t405 = (v7618 * v7320)
  t406 = (v7632 * v7630)
  t407 = (v7608 - v7626)
  t408 = (v7630 + v7638)
  t409 = (v7638 - v7654)
  t410 = (v7666 + v7658)
  t411 = (v7634 + v7513)
  t412 = (v7680 + v7385)
  t413 = (v7688 + v7407)
  t414 = (v7696 + v7431)
  t415 = (v7704 + v7626)
  t416 = (v7712 + v7654)
  t417 = (v7736 + v7728)
  t418 = (v7738 + v6594)
  t419 = zext<?>(v7770)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2050)
  t428 = extract<55:48>(v2050)
  t429 = extract<47:40>(v2050)
  t430 = extract<39:32>(v2050)
  t431 = extract<31:24>(v2050)
  t432 = extract<23:16>(v2050)
  t433 = extract<15:8>(v2050)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2049)
  t449 = extract<55:48>(v2049)
  t450 = extract<47:40>(v2049)
  t451 = extract<39:32>(v2049)
  t452 = extract<31:24>(v2049)
  t453 = extract<23:16>(v2049)
  t454 = extract<15:8>(v2049)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2247)
  t477 = extract<55:48>(v2247)
  t478 = extract<47:40>(v2247)
  t479 = extract<39:32>(v2247)
  t480 = extract<31:24>(v2247)
  t481 = extract<23:16>(v2247)
  t482 = extract<15:8>(v2247)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2815)
  t505 = extract<55:48>(v2815)
  t506 = extract<47:40>(v2815)
  t507 = extract<39:32>(v2815)
  t508 = extract<31:24>(v2815)
  t509 = extract<23:16>(v2815)
  t510 = extract<15:8>(v2815)
  t511 = extract<31:0>(v2828)
  t512 = (v2832 & 0x7ffffff)
  t513 = extract<31:0>((v2847 + v2828))
  t514 = (v2851 & 0x7ffffff)
  t515 = extract<63:56>(v2828)
  t516 = extract<55:48>(v2828)
  t517 = extract<47:40>(v2828)
  t518 = extract<39:32>(v2828)
  t519 = extract<31:24>(v2828)
  t520 = extract<23:16>(v2828)
  t521 = extract<15:8>(v2828)
  t522 = extract<31:0>(v2877)
  t523 = (v2884 & 0x7ffffff)
  t524 = extract<63:56>(v2847)
  t525 = extract<55:48>(v2847)
  t526 = extract<47:40>(v2847)
  t527 = extract<39:32>(v2847)
  t528 = extract<31:24>(v2847)
  t529 = extract<23:16>(v2847)
  t530 = extract<15:8>(v2847)
  t531 = (v2835 - v2854)
  t532 = (extract<31:0>(v2908) + extract<31:0>(v2930))
  t533 = (extract<31:0>(v2877) + v2932)
  t534 = (v2941 & 0x7ffffff)
  t535 = (extract<31:0>(v2985) + extract<31:0>(v2976))
  t536 = (v2887 - v2952)
  t537 = (v2932 & 0x7ffffff)
  t538 = (extract<31:0>(v3032) & extract<31:0>(v2930))
  t539 = (v3034 | extract<31:0>(v3016))
  t540 = (v3042 + v2992)
  t541 = extract<63:56>(v3075)
  t542 = extract<55:48>(v3075)
  t543 = extract<47:40>(v3075)
  t544 = extract<39:32>(v3075)
  t545 = extract<31:24>(v3075)
  t546 = extract<23:16>(v3075)
  t547 = extract<15:8>(v3075)
  t548 = extract<63:56>(v3228)
  t549 = extract<55:48>(v3228)
  t550 = extract<47:40>(v3228)
  t551 = extract<39:32>(v3228)
  t552 = extract<31:24>(v3228)
  t553 = extract<23:16>(v3228)
  t554 = extract<15:8>(v3228)
  t555 = (v3379 - v3386)
  t556 = ((v3401 == 1) ? 0x1 : 0x0)
  t557 = extract<31:0>(v3403)
  t558 = (v3463 - v3470)
  t559 = ((v3478 == 1) ? 0x1 : 0x0)
  t560 = extract<31:0>(v3480)
  t561 = (v3547 - v3554)
  t562 = ((v3569 == 1) ? 0x1 : 0x0)
  t563 = extract<31:0>(v3571)
  t564 = extract<63:56>(v3635)
  t565 = extract<55:48>(v3635)
  t566 = extract<47:40>(v3635)
  t567 = extract<39:32>(v3635)
  t568 = extract<31:24>(v3635)
  t569 = extract<23:16>(v3635)
  t570 = extract<15:8>(v3635)
  t571 = (((v3478 == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v3797)
  t573 = (v3798 & extract<31:0>(v3571))
  t574 = extract<63:56>(v3802)
  t575 = extract<55:48>(v3802)
  t576 = extract<47:40>(v3802)
  t577 = extract<39:32>(v3802)
  t578 = extract<31:24>(v3801)
  t579 = extract<23:16>(v3801)
  t580 = extract<15:8>(v3801)
  t581 = extract<63:56>(v3731)
  t582 = extract<55:48>(v3731)
  t583 = extract<47:40>(v3731)
  t584 = extract<39:32>(v3731)
  t585 = extract<31:24>(v3731)
  t586 = extract<23:16>(v3731)
  t587 = extract<15:8>(v3731)
  t588 = ((v3892 == 1) ? 0x1 : 0x0)
  t589 = extract<31:0>(v3894)
  t590 = extract<63:56>(v3912)
  t591 = extract<55:48>(v3912)
  t592 = extract<47:40>(v3912)
  t593 = extract<39:32>(v3912)
  t594 = extract<31:24>(v3912)
  t595 = extract<23:16>(v3912)
  t596 = extract<15:8>(v3912)
  t597 = ((v3917 == 1) ? 0x1 : 0x0)
  t598 = extract<31:0>(v3930)
  t599 = ((v3946 == 1) ? 0x1 : 0x0)
  t600 = extract<31:0>(v4082)
  t601 = (((v4378 == 0) ? 0x1 : 0x0) & 0x64)
  t602 = zext<?>(v4396)
  t603 = extract<63:56>(v4512)
  t604 = extract<55:48>(v4512)
  t605 = extract<47:40>(v4512)
  t606 = extract<39:32>(v4512)
  t607 = extract<31:24>(v4512)
  t608 = extract<23:16>(v4512)
  t609 = extract<15:8>(v4512)
  t610 = extract<63:56>(v4663)
  t611 = extract<55:48>(v4663)
  t612 = extract<47:40>(v4663)
  t613 = extract<39:32>(v4663)
  t614 = extract<31:24>(v4663)
  t615 = extract<23:16>(v4663)
  t616 = extract<15:8>(v4663)
  t617 = extract<63:56>(v4737)
  t618 = extract<55:48>(v4737)
  t619 = extract<47:40>(v4737)
  t620 = extract<39:32>(v4737)
  t621 = extract<31:24>(v4737)
  t622 = extract<23:16>(v4737)
  t623 = extract<15:8>(v4737)
  t624 = ((v4742 == 1) ? 0x1 : 0x0)
  t625 = extract<63:56>(v4589)
  t626 = extract<55:48>(v4589)
  t627 = extract<47:40>(v4589)
  t628 = extract<39:32>(v4589)
  t629 = extract<31:24>(v4589)
  t630 = extract<23:16>(v4589)
  t631 = extract<15:8>(v4589)
  t632 = extract<63:56>(v4832)
  t633 = extract<55:48>(v4832)
  t634 = extract<47:40>(v4832)
  t635 = extract<39:32>(v4832)
  t636 = extract<31:24>(v4832)
  t637 = extract<23:16>(v4832)
  t638 = extract<15:8>(v4832)
  t639 = ((v4837 == 1) ? 0x1 : 0x0)
  t640 = extract<63:56>(v4923)
  t641 = extract<55:48>(v4923)
  t642 = extract<47:40>(v4923)
  t643 = extract<39:32>(v4923)
  t644 = extract<31:24>(v4923)
  t645 = extract<23:16>(v4923)
  t646 = extract<15:8>(v4923)
  t647 = ((v4928 == 1) ? 0x1 : 0x0)
  t648 = extract<63:56>(v5067)
  t649 = extract<55:48>(v5067)
  t650 = extract<47:40>(v5067)
  t651 = extract<39:32>(v5067)
  t652 = extract<31:24>(v5067)
  t653 = extract<23:16>(v5067)
  t654 = extract<15:8>(v5067)
  t655 = ((v5072 == 1) ? 0x1 : 0x0)
  t656 = extract<63:56>(v5151)
  t657 = extract<55:48>(v5151)
  t658 = extract<47:40>(v5151)
  t659 = extract<39:32>(v5151)
  t660 = extract<31:24>(v5151)
  t661 = extract<23:16>(v5151)
  t662 = extract<15:8>(v5151)
  t663 = ((v5156 == 1) ? 0x1 : 0x0)
  t664 = extract<63:56>(v5243)
  t665 = extract<55:48>(v5243)
  t666 = extract<47:40>(v5243)
  t667 = extract<39:32>(v5243)
  t668 = extract<31:24>(v5243)
  t669 = extract<23:16>(v5243)
  t670 = extract<15:8>(v5243)
  t671 = extract<31:0>(v5169)
  t672 = extract<63:56>(v5344)
  t673 = extract<55:48>(v5344)
  t674 = extract<47:40>(v5344)
  t675 = extract<39:32>(v5344)
  t676 = extract<31:24>(v5344)
  t677 = extract<23:16>(v5344)
  t678 = extract<15:8>(v5344)
  t679 = ((v5349 == 1) ? 0x1 : 0x0)
  t680 = extract<63:56>(v5419)
  t681 = extract<55:48>(v5419)
  t682 = extract<47:40>(v5419)
  t683 = extract<39:32>(v5419)
  t684 = extract<31:24>(v5419)
  t685 = extract<23:16>(v5419)
  t686 = extract<15:8>(v5419)
  t687 = (((((v5156 == 1) ? 0x1 : 0x0) & ((v5072 == 1) ? 0x1 : 0x0)) & ((v5349 == 1) ? 0x1 : 0x0)) | ((((v4837 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)) & ((v4928 == 1) ? 0x1 : 0x0)))
  t688 = zext<?>(v5479)
  t689 = (v5480 & 0x1)
  t690 = extract<63:56>(v5484)
  t691 = extract<55:48>(v5484)
  t692 = extract<47:40>(v5484)
  t693 = extract<39:32>(v5484)
  t694 = extract<31:24>(v5483)
  t695 = extract<23:16>(v5483)
  t696 = extract<15:8>(v5483)
  t697 = extract<63:56>(v5567)
  t698 = extract<55:48>(v5567)
  t699 = extract<47:40>(v5567)
  t700 = extract<39:32>(v5567)
  t701 = extract<31:24>(v5567)
  t702 = extract<23:16>(v5567)
  t703 = extract<15:8>(v5567)
  t704 = ((((v3946 == 1) ? 0x1 : 0x0) & v3936) & 0x1)
  t705 = zext<?>(v5716)
  t706 = (v5717 & extract<31:0>(v3894))
  t707 = extract<63:56>(v5732)
  t708 = extract<55:48>(v5732)
  t709 = extract<47:40>(v5732)
  t710 = extract<39:32>(v5732)
  t711 = extract<31:24>(v5720)
  t712 = extract<23:16>(v5720)
  t713 = extract<15:8>(v5720)
  t714 = extract<63:56>(v5963)
  t715 = extract<55:48>(v5963)
  t716 = extract<47:40>(v5963)
  t717 = extract<39:32>(v5963)
  t718 = extract<31:24>(v5963)
  t719 = extract<23:16>(v5963)
  t720 = extract<15:8>(v5963)
  t721 = extract<31:0>(v6056)
  t722 = (v6084 & 0x7ffffff)
  t723 = -(v6112)
  t724 = (extract<31:0>(v6130) + extract<31:0>(v6152))
  t725 = (v6154 & 0x7ffffff)
  t726 = (0x7ffffff & v6154)
  t727 = (extract<31:0>(v6232) & extract<31:0>(v6152))
  t728 = (v6234 + extract<31:0>(v6211))
  t729 = extract<15:0>(v6242)
  t730 = zext<?>(v6267)
  t731 = (extract<31:0>(v6307) * extract<31:0>(v6204))
  t732 = (extract<31:0>(v5256) * extract<31:0>(v6319))
  t733 = (v6326 + v6314)
  t734 = extract<63:56>(v6594)
  t735 = extract<55:48>(v6594)
  t736 = extract<47:40>(v6594)
  t737 = extract<39:32>(v6594)
  t738 = extract<31:24>(v6594)
  t739 = extract<23:16>(v6594)
  t740 = extract<15:8>(v6594)
  t741 = extract<63:56>(v6620)
  t742 = extract<55:48>(v6620)
  t743 = extract<47:40>(v6620)
  t744 = extract<39:32>(v6620)
  t745 = extract<31:24>(v6620)
  t746 = extract<23:16>(v6620)
  t747 = extract<15:8>(v6620)
  t748 = extract<63:56>(v6046)
  t749 = extract<55:48>(v6046)
  t750 = extract<47:40>(v6046)
  t751 = extract<39:32>(v6046)
  t752 = extract<31:24>(v6046)
  t753 = extract<23:16>(v6046)
  t754 = extract<15:8>(v6046)
  t755 = extract<63:56>(v6501)
  t756 = extract<55:48>(v6501)
  t757 = extract<47:40>(v6501)
  t758 = extract<39:32>(v6501)
  t759 = extract<31:24>(v6501)
  t760 = extract<23:16>(v6501)
  t761 = extract<15:8>(v6501)
  t762 = (extract<31:0>(v6670) & extract<31:0>(v6561))
  t763 = extract<63:56>(v6716)
  t764 = extract<55:48>(v6716)
  t765 = extract<47:40>(v6716)
  t766 = extract<39:32>(v6716)
  t767 = extract<31:24>(v6716)
  t768 = extract<23:16>(v6716)
  t769 = extract<15:8>(v6716)
  t770 = extract<31:0>(v6852)
  t771 = (((((v5156 == 1) ? 0x1 : 0x0) & ((v5349 == 1) ? 0x1 : 0x0)) & ((v5072 == 1) ? 0x1 : 0x0)) | ((((v4928 == 1) ? 0x1 : 0x0) & ((v4742 == 1) ? 0x1 : 0x0)) & ((v4837 == 1) ? 0x1 : 0x0)))
  t772 = zext<?>(v6873)
  t773 = (v6874 & 0x1)
  t774 = (((v3569 == 1) ? 0x1 : 0x0) & ((v3478 == 1) ? 0x1 : 0x0))
  t775 = zext<?>(v6938)
  t776 = (v6942 & v6939)
  t777 = (v6945 | 0x1)
  t778 = (0x1 & (((v3892 == 1) ? 0x1 : 0x0) & ((v3946 == 1) ? 0x1 : 0x0)))
  t779 = zext<?>(v7007)
  t780 = (v7011 & v7008)
  t781 = (v7014 | v6953)
  t782 = (v6879 | v7022)
  t783 = extract<63:56>(v7070)
  t784 = extract<55:48>(v7070)
  t785 = extract<47:40>(v7070)
  t786 = extract<39:32>(v7070)
  t787 = extract<31:24>(v7070)
  t788 = extract<23:16>(v7070)
  t789 = extract<15:8>(v7070)
  t790 = extract<63:56>(v7062)
  t791 = extract<55:48>(v7062)
  t792 = extract<47:40>(v7062)
  t793 = extract<39:32>(v7062)
  t794 = extract<31:24>(v7062)
  t795 = extract<23:16>(v7062)
  t796 = extract<15:8>(v7062)
  t797 = extract<63:56>(v7348)
  t798 = extract<55:48>(v7348)
  t799 = extract<47:40>(v7348)
  t800 = extract<39:32>(v7348)
  t801 = extract<31:24>(v7348)
  t802 = extract<23:16>(v7348)
  t803 = extract<15:8>(v7348)
  t804 = extract<63:56>(v7480)
  t805 = extract<55:48>(v7480)
  t806 = extract<47:40>(v7480)
  t807 = extract<39:32>(v7480)
  t808 = extract<31:24>(v7480)
  t809 = extract<23:16>(v7480)
  t810 = extract<15:8>(v7480)
  t811 = extract<63:56>(v7589)
  t812 = extract<55:48>(v7589)
  t813 = extract<47:40>(v7589)
  t814 = extract<39:32>(v7589)
  t815 = extract<31:24>(v7589)
  t816 = extract<23:16>(v7589)
  t817 = extract<15:8>(v7589)
  t818 = concat(v7489, v7490, v7491, v7492, v7493, v7494, v7495, v7496, v7357, v7358, v7359, v7360, v7361, v7362, v7363, v7364)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f2989d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806241dd: mov rbp, rsp
    rbp = v2791;

    // 0x1806241e7: mov r15, r12
    r15 = v2673;

    // 0x1806241ea: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1806241f3: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806241fd: mov esi, eax
    rsi = t1;

    // 0x1806241ff: and esi, ebx
    rsi = t2;

    // 0x18062420f: imul r9, rcx
    r9 = t3;

    // 0x180624213: lea r10d, [r9 + rax]
    r10 = t4;

    // 0x180624217: and r10d, ebx
    r10 = t5;

    // 0x18062421a: mov rdi, rax
    rdi = v2828;

    // 0x18062421d: mov r8, rax
    r8 = v2828;

    // 0x180624227: shr rdi, 0x1b
    rdi = t6;

    // 0x18062422b: mov edx, edi
    rdx = t7;

    // 0x18062422d: and edx, ebx
    rdx = t8;

    // 0x18062422f: mov rcx, r9
    rcx = v2847;

    // 0x180624236: shr rcx, 0x1b
    rcx = t9;

    // 0x18062423f: seta al
    rax = t10;

    // 0x180624242: add ecx, eax
    rcx = t11;

    // 0x180624244: add edi, ecx
    rdi = t12;

    // 0x180624246: mov esi, edi
    rsi = t12;

    // 0x180624248: and esi, ebx
    rsi = t13;

    // 0x18062424a: shl rdi, 0x1b
    rdi = t14;

    // 0x18062424e: or r10, rdi
    r10 = t15;

    // 0x180624251: mov rdi, r8
    rdi = v2864;

    // 0x180624254: shr rdi, 0x36
    rdi = t16;

    // 0x180624258: mov r8, r9
    r8 = v2847;

    // 0x18062425b: shr r8, 0x36
    r8 = t17;

    // 0x18062425f: add r8d, edi
    r8 = t18;

    // 0x180624266: seta dil
    rdi = t19;

    // 0x180624272: sete dl
    rdx = t20;

    // 0x180624275: and edx, eax
    rdx = t21;

    // 0x180624277: or edx, edi
    rdx = t22;

    // 0x180624279: add edx, r8d
    rdx = t23;

    // 0x18062427c: shl rdx, 0x36
    rdx = t24;

    // 0x18062428a: and r10, rax
    r10 = t25;

    // 0x18062428d: or r10, rdx
    r10 = t26;

    // 0x180624294: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x180624304: sub rax, r10
    rax = t27;

    // 0x18062430a: imul rax, rcx
    rax = v3218;

    // 0x180624326: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18062433f: mov rsi, rax
    rsi = v3262;

    // 0x180624342: mov r10, rax
    r10 = v3262;

    // 0x180624345: xor rsi, rdx
    rsi = t28;

    // 0x180624348: imul rsi, rdx
    rsi = t29;

    // 0x18062434c: mov rcx, rsi
    rcx = v3288;

    // 0x18062434f: shr rcx, 0x3c
    rcx = t30;

    // 0x180624353: mov r12, rsi
    r12 = v3288;

    // 0x180624356: shr r12, 0x20
    r12 = t31;

    // 0x18062435a: shr r12, cl
    r12 = t32;

    // 0x18062435d: xor r12, rsi
    r12 = t33;

    // 0x18062436a: mov rdi, rax
    rdi = v3262;

    // 0x18062436d: xor rdi, rsi
    rdi = t34;

    // 0x180624370: imul rdi, rsi
    rdi = t35;

    // 0x180624374: mov rcx, rdi
    rcx = v3335;

    // 0x180624377: shr rcx, 0x3c
    rcx = t36;

    // 0x18062437b: mov r9, rdi
    r9 = v3335;

    // 0x18062437e: shr r9, 0x20
    r9 = t37;

    // 0x180624382: shr r9, cl
    r9 = t38;

    // 0x180624385: imul r12, rdx
    r12 = t39;

    // 0x180624389: xor r9, rdi
    r9 = t40;

    // 0x18062438c: imul r9, rsi
    r9 = t41;

    // 0x180624390: xor r9, r12
    r9 = t42;

    // 0x1806243a2: sete al
    rax = t43;

    // 0x1806243b5: mov rsi, r10
    rsi = v3279;

    // 0x1806243b8: xor rsi, rdx
    rsi = t44;

    // 0x1806243bb: imul rsi, rdx
    rsi = t45;

    // 0x1806243bf: mov rcx, rsi
    rcx = v3423;

    // 0x1806243c2: shr rcx, 0x3c
    rcx = t46;

    // 0x1806243c6: mov rdi, rsi
    rdi = v3423;

    // 0x1806243c9: shr rdi, 0x20
    rdi = t47;

    // 0x1806243cd: shr rdi, cl
    rdi = t48;

    // 0x1806243d0: xor rdi, rsi
    rdi = t49;

    // 0x1806243d3: imul rdi, rdx
    rdi = t50;

    // 0x1806243d7: xor rdi, r12
    rdi = t51;

    // 0x1806243e7: sete bl
    rbx = t52;

    // 0x1806243f7: mov rsi, r10
    rsi = v3279;

    // 0x1806243fa: xor rsi, rdx
    rsi = t53;

    // 0x1806243fd: imul rsi, rdx
    rsi = t54;

    // 0x180624401: mov rcx, rsi
    rcx = v3497;

    // 0x180624404: shr rcx, 0x3c
    rcx = t55;

    // 0x180624408: mov rdi, rsi
    rdi = v3497;

    // 0x18062440b: shr rdi, 0x20
    rdi = t56;

    // 0x18062440f: shr rdi, cl
    rdi = t57;

    // 0x180624412: xor rdi, rsi
    rdi = t58;

    // 0x180624415: imul rdi, rdx
    rdi = t59;

    // 0x180624419: mov edx, ebx
    rdx = t60;

    // 0x18062441b: and dl, al
    rdx = t61;

    // 0x18062441d: xor rdi, r12
    rdi = t62;

    // 0x18062442f: sete al
    rax = t63;

    // 0x18062443f: mov r9, r10
    r9 = v3279;

    // 0x180624442: xor r9, rdi
    r9 = t64;

    // 0x180624445: imul r9, rdi
    r9 = t65;

    // 0x180624449: mov rcx, r9
    rcx = v3591;

    // 0x18062444c: shr rcx, 0x3c
    rcx = t66;

    // 0x180624450: mov rsi, r9
    rsi = v3591;

    // 0x180624453: shr rsi, 0x20
    rsi = t67;

    // 0x180624457: shr rsi, cl
    rsi = t68;

    // 0x18062445a: xor rsi, r9
    rsi = t69;

    // 0x18062445d: imul rsi, rdi
    rsi = t70;

    // 0x18062446b: mov r9, r10
    r9 = v3279;

    // 0x18062446e: mov r14, r10
    r14 = v3279;

    // 0x180624471: xor r9, rdi
    r9 = t71;

    // 0x180624474: imul r9, rdi
    r9 = t72;

    // 0x180624478: mov rcx, r9
    rcx = v3644;

    // 0x18062447b: shr rcx, 0x3c
    rcx = t73;

    // 0x18062447f: mov r10, r9
    r10 = v3644;

    // 0x180624482: shr r10, 0x20
    r10 = t74;

    // 0x180624486: shr r10, cl
    r10 = t75;

    // 0x180624489: xor r10, r9
    r10 = t76;

    // 0x180624496: mov rbx, r14
    rbx = v3635;

    // 0x18062449d: xor rbx, r11
    rbx = t77;

    // 0x1806244a0: imul rbx, r11
    rbx = t78;

    // 0x1806244a4: mov rcx, rbx
    rcx = v3702;

    // 0x1806244a7: shr rcx, 0x3c
    rcx = t79;

    // 0x1806244ab: mov r9, rbx
    r9 = v3702;

    // 0x1806244ae: shr r9, 0x20
    r9 = t80;

    // 0x1806244b2: shr r9, cl
    r9 = t81;

    // 0x1806244b5: imul r10, rdi
    r10 = t82;

    // 0x1806244b9: xor r9, rbx
    r9 = t83;

    // 0x1806244bc: imul r9, r11
    r9 = t84;

    // 0x1806244ca: mov r11, r14
    r11 = v3635;

    // 0x1806244cd: xor r11, rdi
    r11 = t85;

    // 0x1806244d0: imul r11, rdi
    r11 = t86;

    // 0x1806244d4: mov rcx, r11
    rcx = v3757;

    // 0x1806244d7: shr rcx, 0x3c
    rcx = t87;

    // 0x1806244db: mov rbx, r11
    rbx = v3757;

    // 0x1806244de: shr rbx, 0x20
    rbx = t88;

    // 0x1806244e2: shr rbx, cl
    rbx = t89;

    // 0x1806244e5: xor rbx, r11
    rbx = t90;

    // 0x1806244e8: imul rbx, rdi
    rbx = t91;

    // 0x1806244ec: movzx ecx, dl
    rcx = t92;

    // 0x1806244ef: and ecx, eax
    rcx = t93;

    // 0x1806244f8: mov rax, r13
    rax = v3093;

    // 0x18062450b: xor rsi, r10
    rsi = t94;

    // 0x18062450e: xor r9, r10
    r9 = t95;

    // 0x180624511: xor rbx, r10
    rbx = t96;

    // 0x180624520: xor r13, rbx
    r13 = t97;

    // 0x180624523: sete cl
    rcx = t98;

    // 0x180624535: xor rdx, r9
    rdx = t99;

    // 0x18062453c: sete cl
    rcx = t100;

    // 0x18062454c: xor r9, rsi
    r9 = t101;

    // 0x180624553: mov r10, qword ptr [r15 + 0x170]
    r10 = v2411;

    // 0x180624564: mov r11, r10
    r11 = v3952;

    // 0x180624567: xor r11, rsi
    r11 = v3954;

    // 0x18062456e: mov rcx, r11
    rcx = v3965;

    // 0x180624575: mov rbx, r11
    rbx = v3965;

    // 0x180624590: mov r11, r10
    r11 = v3952;

    // 0x180624593: xor r11, rsi
    r11 = v4005;

    // 0x18062459a: mov rcx, r11
    rcx = v4016;

    // 0x1806245a1: mov r15, r11
    r15 = v4016;

    // 0x1806245c7: sete r14b
    r14 = t102;

    // 0x1806245d9: mov rax, r10
    rax = v3952;

    // 0x1806245dc: xor rax, r11
    rax = v4088;

    // 0x1806245e3: mov rcx, rax
    rcx = v4099;

    // 0x1806245ea: mov rbx, rax
    rbx = v4099;

    // 0x180624624: mov r11, r10
    r11 = v3952;

    // 0x18062462e: xor r11, rax
    r11 = v4183;

    // 0x180624635: mov rcx, r11
    rcx = v4205;

    // 0x18062463c: mov rbx, r11
    rbx = v4205;

    // 0x18062464d: mov eax, r14d
    rax = t103;

    // 0x180624650: and al, dl
    rax = t104;

    // 0x180624656: and al, r8b
    rax = t104;

    // 0x180624671: or r9, r13
    r9 = t105;

    // 0x18062468b: or rax, rcx
    rax = v4329;

    // 0x18062468e: mov rdx, rax
    rdx = v4342;

    // 0x18062469b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3112;

    // 0x1806246a5: or r9, qword ptr [rbp - 0x20]
    r9 = t106;

    // 0x1806246a9: setne cl
    rcx = t107;

    // 0x1806246ac: or cl, sil
    rcx = t107;

    // 0x1806246af: and cl, al
    rcx = t108;

    // 0x1806246b1: movzx eax, cl
    rax = t109;

    // 0x1806246b4: or rax, rdx
    rax = t110;

    // 0x1806246c1: imul rcx, rax
    rcx = t111;

    // 0x1806246cf: add rax, rcx
    rax = t112;

    // 0x1806246d2: mov r9, rax
    r9 = v4415;

    // 0x1806246dc: sub rcx, r10
    rcx = v4425;

    // 0x1806246e7: imul rax, rcx
    rax = v4427;

    // 0x1806246fc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3635;

    // 0x180624700: xor rdx, rax
    rdx = t113;

    // 0x180624703: imul rdx, rax
    rdx = t114;

    // 0x180624707: mov rcx, rdx
    rcx = v4472;

    // 0x18062470a: shr rcx, 0x3c
    rcx = t115;

    // 0x18062470e: mov rsi, rdx
    rsi = v4472;

    // 0x180624711: shr rsi, 0x20
    rsi = t116;

    // 0x180624715: shr rsi, cl
    rsi = t117;

    // 0x180624718: xor rsi, rdx
    rsi = t118;

    // 0x18062471b: imul rsi, rax
    rsi = t119;

    // 0x18062471f: xor rsi, r12
    rsi = t120;

    // 0x180624722: mov r8, rsi
    r8 = v4512;

    // 0x18062472c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2673;

    // 0x180624733: mov rax, qword ptr [r14 + 0xc8]
    rax = v2051;

    // 0x180624744: mov rsi, rax
    rsi = v4534;

    // 0x180624747: mov r10, rax
    r10 = v4534;

    // 0x18062474a: xor rsi, rdx
    rsi = t121;

    // 0x18062474d: imul rsi, rdx
    rsi = t122;

    // 0x180624751: mov rcx, rsi
    rcx = v4549;

    // 0x180624754: shr rcx, 0x3c
    rcx = t123;

    // 0x180624758: mov rax, rsi
    rax = v4549;

    // 0x18062475b: shr rax, 0x20
    rax = t124;

    // 0x18062475f: shr rax, cl
    rax = t125;

    // 0x180624762: xor rax, rsi
    rax = t126;

    // 0x18062476f: mov rdi, r10
    rdi = v4540;

    // 0x180624772: mov rbx, r10
    rbx = v4540;

    // 0x180624775: xor rdi, rsi
    rdi = t127;

    // 0x180624778: imul rdi, rsi
    rdi = t128;

    // 0x18062477c: mov rcx, rdi
    rcx = v4598;

    // 0x18062477f: shr rcx, 0x3c
    rcx = t129;

    // 0x180624783: mov r11, rdi
    r11 = v4598;

    // 0x180624786: shr r11, 0x20
    r11 = t130;

    // 0x18062478a: shr r11, cl
    r11 = t131;

    // 0x18062478d: imul rax, rdx
    rax = t132;

    // 0x180624791: xor r11, rdi
    r11 = t133;

    // 0x180624794: mov r10, r14
    r10 = v4532;

    // 0x1806247a6: imul r11, rsi
    r11 = t134;

    // 0x1806247b1: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3802;

    // 0x1806247b8: imul rcx, rdx
    rcx = t135;

    // 0x1806247cd: add r12, r8
    r12 = t136;

    // 0x1806247d0: imul r12, rdx
    r12 = t137;

    // 0x1806247d4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3093;

    // 0x1806247e9: mov r14, r13
    r14 = v4712;

    // 0x1806247ec: sub r14, r12
    r14 = t138;

    // 0x1806247ef: imul r14, rcx
    r14 = v4716;

    // 0x1806247f3: xor r11, rax
    r11 = t139;

    // 0x180624800: xor rcx, r11
    rcx = t140;

    // 0x18062480a: sete sil
    rsi = t141;

    // 0x180624823: mov rdi, rbx
    rdi = v4589;

    // 0x180624826: xor rdi, rdx
    rdi = t142;

    // 0x180624829: imul rdi, rdx
    rdi = t143;

    // 0x18062482d: mov rcx, rdi
    rcx = v4783;

    // 0x180624830: shr rcx, 0x3c
    rcx = t144;

    // 0x180624834: mov r11, rdi
    r11 = v4783;

    // 0x180624837: shr r11, 0x20
    r11 = t145;

    // 0x18062483b: shr r11, cl
    r11 = t146;

    // 0x18062483e: xor r11, rdi
    r11 = t147;

    // 0x180624841: imul r11, rdx
    r11 = t148;

    // 0x180624845: xor r11, rax
    r11 = t149;

    // 0x180624852: xor rcx, r11
    rcx = t150;

    // 0x18062485c: sete r9b
    r9 = t151;

    // 0x18062486e: mov rdi, rbx
    rdi = v4589;

    // 0x180624871: xor rdi, rdx
    rdi = t152;

    // 0x180624874: imul rdi, rdx
    rdi = t153;

    // 0x180624878: mov rcx, rdi
    rcx = v4867;

    // 0x18062487b: shr rcx, 0x3c
    rcx = t154;

    // 0x18062487f: mov r11, rdi
    r11 = v4867;

    // 0x180624882: shr r11, 0x20
    r11 = t155;

    // 0x180624886: shr r11, cl
    r11 = t156;

    // 0x180624889: xor r11, rdi
    r11 = t157;

    // 0x18062488c: imul r11, rdx
    r11 = t158;

    // 0x180624890: xor r11, rax
    r11 = t159;

    // 0x180624893: and r9b, sil
    r9 = t160;

    // 0x1806248a0: xor rax, r11
    rax = t161;

    // 0x1806248aa: sete al
    rax = t162;

    // 0x1806248ba: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2847;

    // 0x1806248be: mov rdi, rsi
    rdi = v4949;

    // 0x1806248c1: xor rdi, r8
    rdi = t163;

    // 0x1806248c4: imul rdi, r8
    rdi = t164;

    // 0x1806248c8: mov rcx, rdi
    rcx = v4960;

    // 0x1806248cb: shr rcx, 0x3c
    rcx = t165;

    // 0x1806248cf: mov rdx, rdi
    rdx = v4960;

    // 0x1806248d2: shr rdx, 0x20
    rdx = t166;

    // 0x1806248d6: shr rdx, cl
    rdx = t167;

    // 0x1806248d9: xor rdx, rdi
    rdx = t168;

    // 0x1806248e6: mov r15, rsi
    r15 = v4949;

    // 0x1806248e9: xor r15, rdi
    r15 = t169;

    // 0x1806248ec: imul r15, rdi
    r15 = t170;

    // 0x1806248f0: mov rcx, r15
    rcx = v5007;

    // 0x1806248f3: shr rcx, 0x3c
    rcx = t171;

    // 0x1806248f7: mov r11, r15
    r11 = v5007;

    // 0x1806248fa: shr r11, 0x20
    r11 = t172;

    // 0x1806248fe: shr r11, cl
    r11 = t173;

    // 0x180624901: imul rdx, r8
    rdx = t174;

    // 0x180624905: xor r11, r15
    r11 = t175;

    // 0x180624908: imul r11, rdi
    r11 = t176;

    // 0x18062490c: and r9b, al
    r9 = t177;

    // 0x18062490f: xor r11, rdx
    r11 = t178;

    // 0x18062491c: xor rax, r11
    rax = t179;

    // 0x180624926: sete r8b
    r8 = t180;

    // 0x180624938: mov rdi, rsi
    rdi = v4949;

    // 0x18062493b: xor rdi, rax
    rdi = t181;

    // 0x18062493e: imul rdi, rax
    rdi = t182;

    // 0x180624942: mov rcx, rdi
    rcx = v5102;

    // 0x180624945: shr rcx, 0x3c
    rcx = t183;

    // 0x180624949: mov r11, rdi
    r11 = v5102;

    // 0x18062494c: shr r11, 0x20
    r11 = t184;

    // 0x180624950: shr r11, cl
    r11 = t185;

    // 0x180624953: xor r11, rdi
    r11 = t186;

    // 0x180624956: imul r11, rax
    r11 = t187;

    // 0x18062495a: xor r11, rdx
    r11 = t188;

    // 0x180624967: xor rax, r11
    rax = t189;

    // 0x180624971: sete bl
    rbx = t190;

    // 0x180624981: mov r11, rsi
    r11 = v4949;

    // 0x180624984: xor r11, rax
    r11 = t191;

    // 0x180624987: imul r11, rax
    r11 = t192;

    // 0x18062498b: mov rcx, r11
    rcx = v5186;

    // 0x18062498e: shr rcx, 0x3c
    rcx = t193;

    // 0x180624992: mov r15, r11
    r15 = v5186;

    // 0x180624995: shr r15, 0x20
    r15 = t194;

    // 0x180624999: shr r15, cl
    r15 = t195;

    // 0x18062499c: mov rcx, r10
    rcx = v4638;

    // 0x18062499f: mov rdi, qword ptr [r10]
    rdi = v2710;

    // 0x1806249a6: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2234;

    // 0x1806249b1: mov rdi, qword ptr [r10 + 0x80]
    rdi = v2049;

    // 0x1806249bf: mov r10, qword ptr [r10 + 0xb8]
    r10 = v2054;

    // 0x1806249f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3075;

    // 0x1806249f4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3228;

    // 0x180624a00: xor r15, r11
    r15 = t196;

    // 0x180624a03: imul r15, rax
    r15 = t197;

    // 0x180624a07: mov eax, ebx
    rax = t198;

    // 0x180624a09: and al, r8b
    rax = t199;

    // 0x180624a0c: xor r15, rdx
    r15 = t200;

    // 0x180624a19: xor rcx, r15
    rcx = t201;

    // 0x180624a23: sete bl
    rbx = t202;

    // 0x180624a33: mov rdi, rsi
    rdi = v4949;

    // 0x180624a36: xor rdi, r11
    rdi = t203;

    // 0x180624a39: imul rdi, r11
    rdi = t204;

    // 0x180624a3d: mov rcx, rdi
    rcx = v5379;

    // 0x180624a40: shr rcx, 0x3c
    rcx = t205;

    // 0x180624a44: mov rsi, rdi
    rsi = v5379;

    // 0x180624a47: shr rsi, 0x20
    rsi = t206;

    // 0x180624a4b: shr rsi, cl
    rsi = t207;

    // 0x180624a4e: xor rsi, rdi
    rsi = t208;

    // 0x180624a51: imul rsi, r11
    rsi = t209;

    // 0x180624a55: xor rsi, rdx
    rsi = t210;

    // 0x180624a5f: add r14, r12
    r14 = t211;

    // 0x180624a62: mov rcx, rsi
    rcx = v5419;

    // 0x180624a65: sub rcx, r14
    rcx = t212;

    // 0x180624a72: add rsi, rcx
    rsi = t213;

    // 0x180624a75: and al, bl
    rax = t214;

    // 0x180624a77: or al, r9b
    rax = t215;

    // 0x180624a7a: movzx eax, al
    rax = t216;

    // 0x180624a7d: and eax, dword ptr [rbp - 0x10]
    rax = t217;

    // 0x180624a80: imul rsi, rax
    rsi = t218;

    // 0x180624a84: mov r12, rax
    r12 = v5484;

    // 0x180624a95: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3635;

    // 0x180624a99: xor rdx, rax
    rdx = t219;

    // 0x180624a9c: imul rdx, rax
    rdx = t220;

    // 0x180624aa0: mov rcx, rdx
    rcx = v5519;

    // 0x180624aa3: shr rcx, 0x3c
    rcx = t221;

    // 0x180624aa7: mov r8, rdx
    r8 = v5519;

    // 0x180624aaa: shr r8, 0x20
    r8 = t222;

    // 0x180624aae: shr r8, cl
    r8 = t223;

    // 0x180624ab1: add rsi, r14
    rsi = t224;

    // 0x180624ab4: xor r8, rdx
    r8 = t225;

    // 0x180624ab7: imul r8, rax
    r8 = t226;

    // 0x180624abb: xor r8, qword ptr [rbp - 0x58]
    r8 = t227;

    // 0x180624ac3: mov rax, qword ptr [rbp - 0x70]
    rax = v3093;

    // 0x180624acd: sub r13, rsi
    r13 = t228;

    // 0x180624ad3: imul r13, rax
    r13 = v5596;

    // 0x180624ad7: mov r14, rax
    r14 = v5604;

    // 0x180624ada: mov rdx, r8
    rdx = v5567;

    // 0x180624add: sub rdx, rsi
    rdx = t229;

    // 0x180624ae0: sub rdx, r13
    rdx = t230;

    // 0x180624aed: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3952;

    // 0x180624af4: mov r11, rbx
    r11 = v5632;

    // 0x180624af7: xor r11, r8
    r11 = v5630;

    // 0x180624afe: mov rcx, r11
    rcx = v5643;

    // 0x180624b05: mov rax, r11
    rax = v5643;

    // 0x180624b19: add rcx, rdx
    rcx = t231;

    // 0x180624b2a: mov dl, byte ptr [rbp - 1]
    rdx = t232;

    // 0x180624b2d: and dl, byte ptr [rbp - 0x28]
    rdx = t233;

    // 0x180624b30: and dl, dil
    rdx = t234;

    // 0x180624b33: movzx edx, dl
    rdx = t235;

    // 0x180624b36: and edx, dword ptr [rbp - 0x2c]
    rdx = t236;

    // 0x180624b39: imul rcx, rdx
    rcx = t237;

    // 0x180624b3d: mov r8, rdx
    r8 = v5721;

    // 0x180624b40: lea r9, [rcx + r13]
    r9 = t238;

    // 0x180624b44: add r9, rsi
    r9 = t239;

    // 0x180624b47: sub rax, rsi
    rax = t240;

    // 0x180624b4a: sub rax, r13
    rax = t241;

    // 0x180624b4d: sub rax, rcx
    rax = t242;

    // 0x180624b5a: sub rcx, r9
    rcx = t243;

    // 0x180624b5d: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v5770;

    // 0x180624b65: sub rax, rcx
    rax = t244;

    // 0x180624b72: add rsi, rax
    rsi = t245;

    // 0x180624b75: add r9, qword ptr [rbp - 0x20]
    r9 = t246;

    // 0x180624b79: add r9, rcx
    r9 = t247;

    // 0x180624b84: add r9, rsi
    r9 = v5808;

    // 0x180624b91: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4694;

    // 0x180624b95: imul rax, rsi
    rax = v5828;

    // 0x180624b99: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2815;

    // 0x180624b9d: add rax, rdi
    rax = t248;

    // 0x180624baa: imul rdx, rdi
    rdx = t249;

    // 0x180624bb8: imul rcx, rsi
    rcx = v5852;

    // 0x180624bbc: add rdx, rcx
    rdx = t250;

    // 0x180624bbf: imul rdx, r12
    rdx = t251;

    // 0x180624bc3: sub rcx, rdx
    rcx = t252;

    // 0x180624bc6: mov rsi, rcx
    rsi = v5870;

    // 0x180624bc9: sub rsi, rdi
    rsi = t253;

    // 0x180624bd6: add r11, rsi
    r11 = t254;

    // 0x180624bdd: imul r11, r14
    r11 = v5890;

    // 0x180624be1: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4342;

    // 0x180624be8: mov rsi, r12
    rsi = v5913;

    // 0x180624bef: or rsi, r8
    rsi = t255;

    // 0x180624bf2: sub rcx, r11
    rcx = t256;

    // 0x180624bf5: imul rcx, rsi
    rcx = t257;

    // 0x180624bf9: add rdx, rax
    rdx = t258;

    // 0x180624bfc: add rdx, r11
    rdx = t259;

    // 0x180624bff: add rdx, rcx
    rdx = t260;

    // 0x180624c06: mov rax, rbx
    rax = v5632;

    // 0x180624c09: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2828;

    // 0x180624c10: sub rax, rcx
    rax = t261;

    // 0x180624c13: imul rax, r14
    rax = v5986;

    // 0x180624c21: imul r11, rcx
    r11 = t262;

    // 0x180624c25: sub r11, rax
    r11 = t263;

    // 0x180624c28: imul r11, r8
    r11 = t264;

    // 0x180624c2c: add r11, rax
    r11 = t265;

    // 0x180624c2f: add rcx, r11
    rcx = t266;

    // 0x180624c32: neg r11
    r11 = t267;

    // 0x180624c35: imul r11, r12
    r11 = v6032;

    // 0x180624c39: mov r8, r12
    r8 = v5913;

    // 0x180624c3c: add r11, rcx
    r11 = t268;

    // 0x180624c49: imul rdx, qword ptr [rbp - 0x90]
    rdx = t269;

    // 0x180624c51: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5301;

    // 0x180624c65: lea ecx, [rsi + rdx]
    rcx = t270;

    // 0x180624c68: mov rax, rsi
    rax = v6060;

    // 0x180624c6b: mov r13d, ecx
    r13 = t270;

    // 0x180624c6e: sub ecx, edi
    rcx = t270;

    // 0x180624c7a: mov r15, r10
    r15 = v5256;

    // 0x180624c7d: and r15, rdi
    r15 = t271;

    // 0x180624c85: and r13d, esi
    r13 = t272;

    // 0x180624c88: and ecx, esi
    rcx = t273;

    // 0x180624c8a: mov r14, rdx
    r14 = v6056;

    // 0x180624c8d: shr r14, 0x1b
    r14 = t274;

    // 0x180624c97: seta r12b
    r12 = t275;

    // 0x180624c9b: add r14d, r12d
    r14 = t276;

    // 0x180624c9e: mov eax, r14d
    rax = t276;

    // 0x180624ca1: and eax, esi
    rax = t277;

    // 0x180624ca6: sbb r14d, 0
    r14 = t276;

    // 0x180624caa: and esi, r14d
    rsi = t278;

    // 0x180624cad: shl r14, 0x1b
    r14 = t279;

    // 0x180624cb1: or rcx, r14
    rcx = t280;

    // 0x180624cb4: shr rdx, 0x36
    rdx = t281;

    // 0x180624cbd: sete r14b
    r14 = t282;

    // 0x180624cc1: and r14d, r12d
    r14 = t283;

    // 0x180624cc4: add r14d, edx
    r14 = t284;

    // 0x180624cc9: sbb r14w, 0
    r14 = t285;

    // 0x180624cce: movzx eax, r14w
    rax = t286;

    // 0x180624cd2: shl rax, 0x36
    rax = t287;

    // 0x180624ce0: and rdx, rcx
    rdx = t288;

    // 0x180624ce3: or rdx, rax
    rdx = t289;

    // 0x180624ce6: and rdi, rdx
    rdi = t290;

    // 0x180624ce9: imul rdi, r15
    rdi = t291;

    // 0x180624ced: mov rax, r10
    rax = v5256;

    // 0x180624cf0: shr rax, 0x28
    rax = t292;

    // 0x180624cf4: imul eax, ecx
    rax = t293;

    // 0x180624cf7: shr rdx, 0x28
    rdx = t294;

    // 0x180624cfb: imul r10d, edx
    r10 = t295;

    // 0x180624cff: add r10d, eax
    r10 = t296;

    // 0x180624d02: shl r10, 0x28
    r10 = t297;

    // 0x180624d06: add r10, rdi
    r10 = t298;

    // 0x180624d13: imul rdx, r10
    rdx = t299;

    // 0x180624d21: imul rax, r10
    rax = t300;

    // 0x180624d25: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5243;

    // 0x180624d2c: sub rdx, rdi
    rdx = t301;

    // 0x180624d2f: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6369;

    // 0x180624d34: lea rcx, [rdx + rdi]
    rcx = t302;

    // 0x180624d38: sub rax, rcx
    rax = t303;

    // 0x180624d3b: imul rax, qword ptr [rbp - 0x48]
    rax = t304;

    // 0x180624d40: add rcx, rax
    rcx = t305;

    // 0x180624d43: add rax, rdx
    rax = t306;

    // 0x180624d46: neg rax
    rax = t307;

    // 0x180624d49: mov rdx, rax
    rdx = v6411;

    // 0x180624d4c: sub rdx, rdi
    rdx = t308;

    // 0x180624d59: add rsi, rdx
    rsi = t309;

    // 0x180624d66: imul rdx, rdi
    rdx = t310;

    // 0x180624d6a: mov r12, qword ptr [rbp - 0x38]
    r12 = v5610;

    // 0x180624d6e: imul rsi, r12
    rsi = v6431;

    // 0x180624d72: add rcx, rsi
    rcx = t311;

    // 0x180624d75: sub rax, rsi
    rax = t312;

    // 0x180624d78: add rdx, rax
    rdx = t313;

    // 0x180624d7b: mov r15, qword ptr [rbp - 0x18]
    r15 = v5732;

    // 0x180624d7f: imul rdx, r15
    rdx = t314;

    // 0x180624d83: add rcx, rdx
    rcx = t315;

    // 0x180624d86: sub rax, rdx
    rax = t316;

    // 0x180624d89: imul rax, r8
    rax = v6489;

    // 0x180624d8d: add rax, rcx
    rax = t317;

    // 0x180624d9a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5301;

    // 0x180624db0: add rdi, qword ptr [rbp - 0x110]
    rdi = v4589;

    // 0x180624db7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4832;

    // 0x180624dbe: or rsi, qword ptr [rbp - 0x120]
    rsi = t318;

    // 0x180624dca: or rsi, qword ptr [rbp - 0x108]
    rsi = t319;

    // 0x180624dd1: setne dl
    rdx = t320;

    // 0x180624dd4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5344;

    // 0x180624ddb: or r10, qword ptr [rbp - 0x100]
    r10 = t321;

    // 0x180624de4: or r10, qword ptr [rbp - 0xf8]
    r10 = t322;

    // 0x180624deb: mov r10, qword ptr [rbp - 0x98]
    r10 = v3952;

    // 0x180624df2: mov r14, qword ptr [rbp - 0x138]
    r14 = v4446;

    // 0x180624e07: lea r13, [rcx + r9 + 0x48d05]
    r13 = t323;

    // 0x180624e13: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2673;

    // 0x180624e1d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5963;

    // 0x180624e30: mov rax, qword ptr [rbp - 0x130]
    rax = v4640;

    // 0x180624e3e: mov r11, r9
    r11 = v6607;

    // 0x180624e41: setne sil
    rsi = t324;

    // 0x180624e45: and esi, edx
    rsi = t325;

    // 0x180624e47: mov rax, qword ptr [rbp - 0x160]
    rax = v3196;

    // 0x180624e4e: or rax, r12
    rax = v6445;

    // 0x180624e51: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4342;

    // 0x180624e5b: or rax, r15
    rax = t326;

    // 0x180624e5e: or rax, rsi
    rax = t327;

    // 0x180624e61: imul rax, rdi
    rax = t328;

    // 0x180624e65: add rax, r8
    rax = v6712;

    // 0x180624e6f: mov r8, r11
    r8 = v6668;

    // 0x180624e72: or rbx, qword ptr [rbp - 0xc8]
    rbx = v3112;

    // 0x180624e79: or rbx, r15
    rbx = v6475;

    // 0x180624e7c: or rbx, r9
    rbx = t329;

    // 0x180624e7f: mov rax, r10
    rax = v6586;

    // 0x180624e82: sub rax, r14
    rax = v6758;

    // 0x180624e89: add rbx, r14
    rbx = v6590;

    // 0x180624e96: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5284;

    // 0x180624e9d: mov r14, rdx
    r14 = v6782;

    // 0x180624eaa: or r14, r11
    r14 = v6793;

    // 0x180624eb0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5258;

    // 0x180624eba: mov al, byte ptr [rbp - 5]
    rax = t330;

    // 0x180624ebd: and al, byte ptr [rbp - 6]
    rax = t331;

    // 0x180624ec0: and al, byte ptr [rbp - 7]
    rax = t332;

    // 0x180624ec3: mov sil, byte ptr [rbp - 3]
    rsi = t333;

    // 0x180624ec7: and sil, byte ptr [rbp - 2]
    rsi = t334;

    // 0x180624ecb: and sil, byte ptr [rbp - 4]
    rsi = t335;

    // 0x180624ecf: or sil, al
    rsi = t336;

    // 0x180624ed2: mov eax, esi
    rax = t337;

    // 0x180624ed4: mov r12, qword ptr [rbp - 0x70]
    r12 = v3093;

    // 0x180624ede: movzx eax, al
    rax = t338;

    // 0x180624ee5: and eax, r9d
    rax = t339;

    // 0x180624ef5: mov r9, r12
    r9 = v6903;

    // 0x180624f02: mov edi, dword ptr [rbp - 0x80]
    rdi = t340;

    // 0x180624f05: and dil, byte ptr [rbp - 9]
    rdi = t341;

    // 0x180624f09: movzx r9d, dil
    r9 = t342;

    // 0x180624f0d: mov edi, dword ptr [rbp - 0x84]
    rdi = t343;

    // 0x180624f13: and edi, r9d
    rdi = t344;

    // 0x180624f16: or edi, esi
    rdi = t345;

    // 0x180624f2d: mov r9d, dword ptr [rbp - 0x2c]
    r9 = t346;

    // 0x180624f31: and r9b, byte ptr [rbp - 1]
    r9 = t347;

    // 0x180624f38: and sil, r9b
    rsi = t348;

    // 0x180624f3b: movzx esi, sil
    rsi = t349;

    // 0x180624f3f: mov r9d, dword ptr [rbp - 0x28]
    r9 = t350;

    // 0x180624f43: and r9d, esi
    r9 = t351;

    // 0x180624f46: or r9d, edi
    r9 = t352;

    // 0x180624f49: or r9d, r10d
    r9 = t352;

    // 0x180624f4c: or eax, r9d
    rax = t353;

    // 0x180624f4f: imul rcx, rax
    rcx = t354;

    // 0x180624f53: mul rdx
    rax = t355;
    rdx = t356;

    // 0x180624f56: add rdx, rcx
    rdx = t357;

    // 0x180624f59: add rax, r14
    rax = t358;

    // 0x180624f5c: adc rdx, qword ptr [rbp - 0xb8]
    rdx = t359;

    // 0x180624f63: mov r15, r8
    r15 = v6735;

    // 0x180624f7b: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5271;

    // 0x180624f8f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3802;

    // 0x180624f96: imul r9, r10
    r9 = t360;

    // 0x180624f9a: lea rax, [r11 + r9]
    rax = t361;

    // 0x180624fa8: sub rcx, rax
    rcx = t362;

    // 0x180624fab: mov rsi, rcx
    rsi = v7134;

    // 0x180624fae: mov r13, qword ptr [rbp - 0x68]
    r13 = v4694;

    // 0x180624fb2: imul rsi, r13
    rsi = v7142;

    // 0x180624fb6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5217;

    // 0x180624fbd: add r9, rsi
    r9 = t363;

    // 0x180624fc0: mov r8, qword ptr [rbp - 0x128]
    r8 = v5419;

    // 0x180624fc7: sub r8, r9
    r8 = t364;

    // 0x180624fd7: add rdx, r8
    rdx = t365;

    // 0x180624fda: mov r14, qword ptr [rbp - 0x48]
    r14 = v5484;

    // 0x180624fde: imul rdx, r14
    rdx = t366;

    // 0x180624fe2: add rsi, rdx
    rsi = t367;

    // 0x180624fe5: add rax, rsi
    rax = t368;

    // 0x180624fe8: sub rcx, rsi
    rcx = t369;

    // 0x180624feb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5567;

    // 0x180624fef: sub rsi, r9
    rsi = t370;

    // 0x180624ff2: add rsi, rdi
    rsi = t371;

    // 0x180624ff5: mov r8, qword ptr [rbp - 0x38]
    r8 = v5610;

    // 0x180624ff9: imul rcx, r8
    rcx = v7218;

    // 0x180624ffd: sub rsi, rdx
    rsi = t372;

    // 0x180625000: sub rsi, rcx
    rsi = t373;

    // 0x180625003: mov rdi, rsi
    rdi = v7258;

    // 0x180625010: add rsi, rdi
    rsi = t374;

    // 0x180625019: sub rdi, r9
    rdi = t375;

    // 0x18062501c: sub rdi, r11
    rdi = t376;

    // 0x18062501f: sub rdi, rdx
    rdi = t377;

    // 0x180625022: add rax, rcx
    rax = t378;

    // 0x180625025: sub rdi, rcx
    rdi = t379;

    // 0x180625028: mov r12, qword ptr [rbp - 0x18]
    r12 = v5732;

    // 0x18062502c: imul rsi, r12
    rsi = t380;

    // 0x180625030: add rax, rsi
    rax = t381;

    // 0x180625033: sub rdi, rsi
    rdi = t382;

    // 0x180625036: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4329;

    // 0x18062503d: imul rdi, r9
    rdi = v7334;

    // 0x180625041: add rdi, rax
    rdi = t383;

    // 0x18062505c: imul rbx, r10
    rbx = t384;

    // 0x18062506a: lea rax, [rbx + rdi]
    rax = t385;

    // 0x18062506e: imul rax, r13
    rax = v7383;

    // 0x180625072: sub rbx, rax
    rbx = t386;

    // 0x18062507f: add rcx, rbx
    rcx = t387;

    // 0x180625082: imul rcx, r14
    rcx = t388;

    // 0x180625086: sub rbx, rcx
    rbx = t389;

    // 0x180625089: add rdi, rbx
    rdi = t390;

    // 0x18062508c: imul rdi, r8
    rdi = v7419;

    // 0x180625090: mov r14, rdi
    r14 = v7427;

    // 0x180625093: mov rdx, r8
    rdx = v7244;

    // 0x1806250a3: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4663;

    // 0x1806250aa: sub rsi, rdi
    rsi = t391;

    // 0x1806250ad: imul rsi, rdx
    rsi = v7446;

    // 0x1806250b1: add rsi, rdi
    rsi = t392;

    // 0x1806250b4: mov rdi, rsi
    rdi = v7458;

    // 0x1806250b7: neg rdi
    rdi = t393;

    // 0x1806250ba: imul rdi, r9
    rdi = v7468;

    // 0x1806250be: add rdi, rsi
    rdi = t394;

    // 0x1806250d2: add rsi, qword ptr [rbp - 0x158]
    rsi = t395;

    // 0x1806250d9: imul rsi, r10
    rsi = t396;

    // 0x1806250dd: mov r11, qword ptr [rbp - 0x140]
    r11 = v5230;

    // 0x1806250f1: sub r8, rsi
    r8 = t397;

    // 0x1806250f4: imul r8, rdx
    r8 = v7525;

    // 0x1806250f8: add r8, rsi
    r8 = t398;

    // 0x180625100: sub rdx, r8
    rdx = t399;

    // 0x180625103: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5217;

    // 0x18062510a: add rsi, r8
    rsi = t400;

    // 0x18062510d: mov rdi, rsi
    rdi = v7565;

    // 0x18062511a: add rsi, rdi
    rsi = t401;

    // 0x18062511d: imul rdx, r9
    rdx = v7547;

    // 0x180625121: add rsi, rdx
    rsi = t402;

    // 0x18062512b: sub rbx, r14
    rbx = t403;

    // 0x180625138: add rsi, rbx
    rsi = t404;

    // 0x18062513b: imul rsi, r12
    rsi = t405;

    // 0x180625149: mov rdx, r10
    rdx = v7124;

    // 0x18062514c: imul rdx, rdi
    rdx = t406;

    // 0x180625150: sub rbx, rsi
    rbx = t407;

    // 0x180625153: add rdi, rbx
    rdi = t408;

    // 0x180625156: imul rdi, r9
    rdi = v7646;

    // 0x18062515a: sub rbx, rdi
    rbx = t409;

    // 0x180625167: add r8, rbx
    r8 = t410;

    // 0x18062516a: imul r8, qword ptr [rbp - 0xe0]
    r8 = 0x0;

    // 0x180625172: add rdx, r11
    rdx = t411;

    // 0x180625175: add rdx, rax
    rdx = t412;

    // 0x180625178: add rdx, rcx
    rdx = t413;

    // 0x18062517b: add rdx, r14
    rdx = t414;

    // 0x18062517e: add rdx, rsi
    rdx = t415;

    // 0x180625181: add rdx, rdi
    rdx = t416;

    // 0x180625184: add rdx, r8
    rdx = v7720;

    // 0x180625191: add rax, rdx
    rax = t417;

    // 0x180625194: add rax, qword ptr [rbp - 0x50]
    rax = t418;

    // 0x180625198: mov r12, r15
    r12 = v7078;

    // 0x1806251a2: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803e864c: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v7589;

    // 0x1803e8654: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t419;

    // 0x1803ade38: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x1803ade3d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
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
    *(uint8_t*)0x7fff001fee7f = t427;
    *(uint8_t*)0x7fff001fee7e = t428;
    *(uint8_t*)0x7fff001fee7d = t429;
    *(uint8_t*)0x7fff001fee7c = t430;
    *(uint8_t*)0x7fff001fee7b = t431;
    *(uint8_t*)0x7fff001fee7a = t432;
    *(uint8_t*)0x7fff001fee79 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t455;
    *(uint8_t*)0x7fff001feee6 = t456;
    *(uint8_t*)0x7fff001feee5 = t457;
    *(uint8_t*)0x7fff001feee4 = t458;
    *(uint8_t*)0x7fff001feee3 = t459;
    *(uint8_t*)0x7fff001feee2 = t460;
    *(uint8_t*)0x7fff001feee1 = t461;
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
    *(uint8_t*)0x7fff001feeff = t462;
    *(uint8_t*)0x7fff001feefe = t463;
    *(uint8_t*)0x7fff001feefd = t464;
    *(uint8_t*)0x7fff001feefc = t465;
    *(uint8_t*)0x7fff001feefb = t466;
    *(uint8_t*)0x7fff001feefa = t467;
    *(uint8_t*)0x7fff001feef9 = t468;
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
    *(uint8_t*)0x7fff001fef0f = t469;
    *(uint8_t*)0x7fff001fef0e = t470;
    *(uint8_t*)0x7fff001fef0d = t471;
    *(uint8_t*)0x7fff001fef0c = t472;
    *(uint8_t*)0x7fff001fef0b = t473;
    *(uint8_t*)0x7fff001fef0a = t474;
    *(uint8_t*)0x7fff001fef09 = t475;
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
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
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
    *(uint8_t*)0x7fff001fef7f = t490;
    *(uint8_t*)0x7fff001fef7e = t491;
    *(uint8_t*)0x7fff001fef7d = t492;
    *(uint8_t*)0x7fff001fef7c = t493;
    *(uint8_t*)0x7fff001fef7b = t494;
    *(uint8_t*)0x7fff001fef7a = t495;
    *(uint8_t*)0x7fff001fef79 = t496;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803ade47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f298ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f298b9: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xd6d9e77a3659348f64859ed3976e5b53;

    // 0x180f298cf: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1806241dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806241ef: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t504;
    *(uint8_t*)0x7fff001fedd6 = t505;
    *(uint8_t*)0x7fff001fedd5 = t506;
    *(uint8_t*)0x7fff001fedd4 = t507;
    *(uint8_t*)0x7fff001fedd3 = t508;
    *(uint8_t*)0x7fff001fedd2 = t509;
    *(uint8_t*)0x7fff001fedd1 = t510;
    *(uint64_t*)0x7fff001fedd0 = v2815;

    // 0x1806241fd: mov esi, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1806241ff: and esi, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x180624213: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t513;

    // 0x180624217: and r10d, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x180624220: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t515;
    *(uint8_t*)0x7fff001fecee = t516;
    *(uint8_t*)0x7fff001feced = t517;
    *(uint8_t*)0x7fff001fecec = t518;
    *(uint8_t*)0x7fff001feceb = t519;
    *(uint8_t*)0x7fff001fecea = t520;
    *(uint8_t*)0x7fff001fece9 = t521;
    *(uint64_t*)0x7fff001fece8 = v2828;

    // 0x18062422b: mov edx, edi
    *(bytes<0>*)<sym> = t522;

    // 0x18062422d: and edx, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x180624232: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x18062423c: cmp esi, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x180624242: add ecx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x180624244: add edi, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x180624248: and esi, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x18062425f: add r8d, edi
    *(bytes<0>*)<sym> = t535;

    // 0x180624264: cmp edx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x18062426c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t537;

    // 0x180624275: and edx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x180624277: or edx, edi
    *(bytes<0>*)<sym> = t539;

    // 0x180624279: add edx, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x180624290: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t541;
    *(uint8_t*)0x7fff001fedee = t542;
    *(uint8_t*)0x7fff001feded = t543;
    *(uint8_t*)0x7fff001fedec = t544;
    *(uint8_t*)0x7fff001fedeb = t545;
    *(uint8_t*)0x7fff001fedea = t546;
    *(uint8_t*)0x7fff001fede9 = t547;
    *(uint64_t*)0x7fff001fede8 = v3075;

    // 0x1806242a8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x626bfb02842cb3d7;

    // 0x1806242ae: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3112;

    // 0x1806242c1: cmp r13, rax
    *(bytes<0>*)<sym> = 0x626bfb02842cb3d8;

    // 0x1806242c9: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x1806242d8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa91bc424e116d744;

    // 0x1806242de: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1806242ed: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa91bc424e116d743;

    // 0x1806242f3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3196;

    // 0x18062430e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t548;
    *(uint8_t*)0x7fff001fedf6 = t549;
    *(uint8_t*)0x7fff001fedf5 = t550;
    *(uint8_t*)0x7fff001fedf4 = t551;
    *(uint8_t*)0x7fff001fedf3 = t552;
    *(uint8_t*)0x7fff001fedf2 = t553;
    *(uint8_t*)0x7fff001fedf1 = t554;
    *(uint64_t*)0x7fff001fedf0 = v3228;

    // 0x18062431f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2970918b0a67bc6;

    // 0x18062432e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x18062439f: cmp r9, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x1806243a5: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t556;
    *(uint32_t*)0x7fff001fedac = t557;

    // 0x1806243e4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x1806243ea: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = t559;
    *(uint8_t*)0x7fff001fee27 = t559;

    // 0x180624419: mov edx, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x18062442c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t561;

    // 0x180624432: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t562;
    *(uint32_t*)0x7fff001fedb0 = t563;

    // 0x180624499: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t564;
    *(uint8_t*)0x7fff001fee1e = t565;
    *(uint8_t*)0x7fff001fee1d = t566;
    *(uint8_t*)0x7fff001fee1c = t567;
    *(uint8_t*)0x7fff001fee1b = t568;
    *(uint8_t*)0x7fff001fee1a = t569;
    *(uint8_t*)0x7fff001fee19 = t570;
    *(uint64_t*)0x7fff001fee18 = v3635;

    // 0x1806244ec: movzx ecx, dl
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x1806244ef: and ecx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1806244f1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t574;
    *(uint8_t*)0x7fff001fed66 = t575;
    *(uint8_t*)0x7fff001fed65 = t576;
    *(uint8_t*)0x7fff001fed64 = t577;
    *(uint8_t*)0x7fff001fed63 = t578;
    *(uint8_t*)0x7fff001fed62 = t579;
    *(uint8_t*)0x7fff001fed61 = t580;
    *(uint64_t*)0x7fff001fed60 = v3802;

    // 0x1806244fb: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0xda;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0x85;
    *(uint8_t*)0x7fff001fedc3 = 0x47;
    *(uint8_t*)0x7fff001fedc2 = 0xa1;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v3093;

    // 0x180624507: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t581;
    *(uint8_t*)0x7fff001fedde = t582;
    *(uint8_t*)0x7fff001feddd = t583;
    *(uint8_t*)0x7fff001feddc = t584;
    *(uint8_t*)0x7fff001feddb = t585;
    *(uint8_t*)0x7fff001fedda = t586;
    *(uint8_t*)0x7fff001fedd9 = t587;
    *(uint64_t*)0x7fff001fedd8 = v3731;

    // 0x180624526: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t588;
    *(uint32_t*)0x7fff001fee04 = t589;

    // 0x180624538: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t590;
    *(uint8_t*)0x7fff001fee16 = t591;
    *(uint8_t*)0x7fff001fee15 = t592;
    *(uint8_t*)0x7fff001fee14 = t593;
    *(uint8_t*)0x7fff001fee13 = t594;
    *(uint8_t*)0x7fff001fee12 = t595;
    *(uint8_t*)0x7fff001fee11 = t596;
    *(uint64_t*)0x7fff001fee10 = v3912;

    // 0x18062453f: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = t597;
    *(uint32_t*)0x7fff001fee08 = t598;

    // 0x18062454f: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t599;
    *(uint8_t*)0x7fff001fee2f = t599;

    // 0x1806245c4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6caf062a94721901;

    // 0x1806245fe: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x8c;
    *(uint8_t*)0x7fff001fed46 = 0xd3;
    *(uint8_t*)0x7fff001fed45 = 0x22;
    *(uint8_t*)0x7fff001fed44 = 0xbc;
    *(uint8_t*)0x7fff001fed43 = 0x72;
    *(uint8_t*)0x7fff001fed42 = 0xac;
    *(uint8_t*)0x7fff001fed41 = 0xbe;
    *(uint64_t*)0x7fff001fed40 = v4052;

    // 0x180624611: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1abde360c09aeed6;

    // 0x180624617: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180624627: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3952;

    // 0x18062464d: mov eax, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x180624652: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x180624668: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa76932dde9ea935f;

    // 0x18062466e: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180624679: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4311;

    // 0x180624684: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4329;

    // 0x180624691: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4342;

    // 0x1806246b1: movzx eax, cl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x1806246eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xec;
    *(uint64_t*)0x7fff001fecf8 = v4446;

    // 0x180624725: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t603;
    *(uint8_t*)0x7fff001fecde = t604;
    *(uint8_t*)0x7fff001fecdd = t605;
    *(uint8_t*)0x7fff001fecdc = t606;
    *(uint8_t*)0x7fff001fecdb = t607;
    *(uint8_t*)0x7fff001fecda = t608;
    *(uint8_t*)0x7fff001fecd9 = t609;
    *(uint64_t*)0x7fff001fecd8 = v4512;

    // 0x18062479f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4640;

    // 0x1806247bc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t610;
    *(uint8_t*)0x7fff001fece6 = t611;
    *(uint8_t*)0x7fff001fece5 = t612;
    *(uint8_t*)0x7fff001fece4 = t613;
    *(uint8_t*)0x7fff001fece3 = t614;
    *(uint8_t*)0x7fff001fece2 = t615;
    *(uint8_t*)0x7fff001fece1 = t616;
    *(uint64_t*)0x7fff001fece0 = v4663;

    // 0x1806247db: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4694;

    // 0x180624803: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t617;
    *(uint8_t*)0x7fff001fed16 = t618;
    *(uint8_t*)0x7fff001fed15 = t619;
    *(uint8_t*)0x7fff001fed14 = t620;
    *(uint8_t*)0x7fff001fed13 = t621;
    *(uint8_t*)0x7fff001fed12 = t622;
    *(uint8_t*)0x7fff001fed11 = t623;
    *(uint64_t*)0x7fff001fed10 = v4737;

    // 0x18062480e: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = t624;
    *(uint8_t*)0x7fff001fee2a = t624;

    // 0x18062481c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t625;
    *(uint8_t*)0x7fff001fed26 = t626;
    *(uint8_t*)0x7fff001fed25 = t627;
    *(uint8_t*)0x7fff001fed24 = t628;
    *(uint8_t*)0x7fff001fed23 = t629;
    *(uint8_t*)0x7fff001fed22 = t630;
    *(uint8_t*)0x7fff001fed21 = t631;
    *(uint64_t*)0x7fff001fed20 = v4589;

    // 0x180624855: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t632;
    *(uint8_t*)0x7fff001fed1e = t633;
    *(uint8_t*)0x7fff001fed1d = t634;
    *(uint8_t*)0x7fff001fed1c = t635;
    *(uint8_t*)0x7fff001fed1b = t636;
    *(uint8_t*)0x7fff001fed1a = t637;
    *(uint8_t*)0x7fff001fed19 = t638;
    *(uint64_t*)0x7fff001fed18 = v4832;

    // 0x180624860: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = t639;
    *(uint8_t*)0x7fff001fee29 = t639;

    // 0x1806248a3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t640;
    *(uint8_t*)0x7fff001fed2e = t641;
    *(uint8_t*)0x7fff001fed2d = t642;
    *(uint8_t*)0x7fff001fed2c = t643;
    *(uint8_t*)0x7fff001fed2b = t644;
    *(uint8_t*)0x7fff001fed2a = t645;
    *(uint8_t*)0x7fff001fed29 = t646;
    *(uint64_t*)0x7fff001fed28 = v4923;

    // 0x1806248ad: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = t647;
    *(uint8_t*)0x7fff001fee2b = t647;

    // 0x18062491f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t648;
    *(uint8_t*)0x7fff001fed36 = t649;
    *(uint8_t*)0x7fff001fed35 = t650;
    *(uint8_t*)0x7fff001fed34 = t651;
    *(uint8_t*)0x7fff001fed33 = t652;
    *(uint8_t*)0x7fff001fed32 = t653;
    *(uint8_t*)0x7fff001fed31 = t654;
    *(uint64_t*)0x7fff001fed30 = v5067;

    // 0x18062492a: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t655;
    *(uint8_t*)0x7fff001fee2c = t655;

    // 0x18062496a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t656;
    *(uint8_t*)0x7fff001fed3e = t657;
    *(uint8_t*)0x7fff001fed3d = t658;
    *(uint8_t*)0x7fff001fed3c = t659;
    *(uint8_t*)0x7fff001fed3b = t660;
    *(uint8_t*)0x7fff001fed3a = t661;
    *(uint8_t*)0x7fff001fed39 = t662;
    *(uint64_t*)0x7fff001fed38 = v5151;

    // 0x180624974: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t663;
    *(uint8_t*)0x7fff001fee2d = t663;

    // 0x1806249a2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xfe;
    *(uint8_t*)0x7fff001fee16 = 0x8;
    *(uint8_t*)0x7fff001fee15 = 0x32;
    *(uint8_t*)0x7fff001fee14 = 0x46;
    *(uint8_t*)0x7fff001fee13 = 0x9f;
    *(uint8_t*)0x7fff001fee12 = 0xa4;
    *(uint8_t*)0x7fff001fee11 = 0xdd;
    *(uint64_t*)0x7fff001fee10 = v5217;

    // 0x1806249aa: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v5230;

    // 0x1806249b8: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t664;
    *(uint8_t*)0x7fff001feda6 = t665;
    *(uint8_t*)0x7fff001feda5 = t666;
    *(uint8_t*)0x7fff001feda4 = t667;
    *(uint8_t*)0x7fff001feda3 = t668;
    *(uint8_t*)0x7fff001feda2 = t669;
    *(uint8_t*)0x7fff001feda1 = t670;
    *(uint64_t*)0x7fff001feda0 = v5243;

    // 0x1806249cd: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5258;

    // 0x1806249db: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x64;
    *(uint8_t*)0x7fff001fed76 = 0x85;
    *(uint8_t*)0x7fff001fed75 = 0x9e;
    *(uint8_t*)0x7fff001fed74 = 0xd3;
    *(uint8_t*)0x7fff001fed73 = 0x97;
    *(uint8_t*)0x7fff001fed72 = 0x6e;
    *(uint8_t*)0x7fff001fed71 = 0x5b;
    *(uint64_t*)0x7fff001fed70 = v5271;

    // 0x1806249e9: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5284;

    // 0x1806249fc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5301;

    // 0x180624a07: mov eax, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x180624a1c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t672;
    *(uint8_t*)0x7fff001fed4e = t673;
    *(uint8_t*)0x7fff001fed4d = t674;
    *(uint8_t*)0x7fff001fed4c = t675;
    *(uint8_t*)0x7fff001fed4b = t676;
    *(uint8_t*)0x7fff001fed4a = t677;
    *(uint8_t*)0x7fff001fed49 = t678;
    *(uint64_t*)0x7fff001fed48 = v5344;

    // 0x180624a26: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t679;
    *(uint8_t*)0x7fff001fee2e = t679;

    // 0x180624a58: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t680;
    *(uint8_t*)0x7fff001fed0e = t681;
    *(uint8_t*)0x7fff001fed0d = t682;
    *(uint8_t*)0x7fff001fed0c = t683;
    *(uint8_t*)0x7fff001fed0b = t684;
    *(uint8_t*)0x7fff001fed0a = t685;
    *(uint8_t*)0x7fff001fed09 = t686;
    *(uint64_t*)0x7fff001fed08 = v5419;

    // 0x180624a7a: movzx eax, al
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x180624a7d: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t689;

    // 0x180624a87: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t690;
    *(uint8_t*)0x7fff001fedee = t691;
    *(uint8_t*)0x7fff001feded = t692;
    *(uint8_t*)0x7fff001fedec = t693;
    *(uint8_t*)0x7fff001fedeb = t694;
    *(uint8_t*)0x7fff001fedea = t695;
    *(uint8_t*)0x7fff001fede9 = t696;
    *(uint64_t*)0x7fff001fede8 = v5484;

    // 0x180624abf: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t697;
    *(uint8_t*)0x7fff001fedde = t698;
    *(uint8_t*)0x7fff001feddd = t699;
    *(uint8_t*)0x7fff001feddc = t700;
    *(uint8_t*)0x7fff001feddb = t701;
    *(uint8_t*)0x7fff001fedda = t702;
    *(uint8_t*)0x7fff001fedd9 = t703;
    *(uint64_t*)0x7fff001fedd8 = v5567;

    // 0x180624b33: movzx edx, dl
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x180624b36: and edx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t706;

    // 0x180624bd9: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5610;

    // 0x180624beb: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t707;
    *(uint8_t*)0x7fff001fee1e = t708;
    *(uint8_t*)0x7fff001fee1d = t709;
    *(uint8_t*)0x7fff001fee1c = t710;
    *(uint8_t*)0x7fff001fee1b = t711;
    *(uint8_t*)0x7fff001fee1a = t712;
    *(uint8_t*)0x7fff001fee19 = t713;
    *(uint64_t*)0x7fff001fee18 = v5732;

    // 0x180624c02: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t714;
    *(uint8_t*)0x7fff001fedd6 = t715;
    *(uint8_t*)0x7fff001fedd5 = t716;
    *(uint8_t*)0x7fff001fedd4 = t717;
    *(uint8_t*)0x7fff001fedd3 = t718;
    *(uint8_t*)0x7fff001fedd2 = t719;
    *(uint8_t*)0x7fff001fedd1 = t720;
    *(uint64_t*)0x7fff001fedd0 = v5963;

    // 0x180624c65: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t721;

    // 0x180624c85: and r13d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x180624c88: and ecx, esi
    *(bytes<0>*)<sym> = t722;

    // 0x180624c94: cmp eax, r13d
    *(bytes<0>*)<sym> = t723;

    // 0x180624c9b: add r14d, r12d
    *(bytes<0>*)<sym> = t724;

    // 0x180624ca1: and eax, esi
    *(bytes<0>*)<sym> = t725;

    // 0x180624ca3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180624caa: and esi, r14d
    *(bytes<0>*)<sym> = t726;

    // 0x180624cbb: test eax, eax
    *(bytes<0>*)<sym> = v6165;

    // 0x180624cc1: and r14d, r12d
    *(bytes<0>*)<sym> = t727;

    // 0x180624cc4: add r14d, edx
    *(bytes<0>*)<sym> = t728;

    // 0x180624cc7: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180624cce: movzx eax, r14w
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x180624cf4: imul eax, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x180624cfb: imul r10d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x180624cff: add r10d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x180624e0f: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t734;
    *(uint8_t*)0x7fff001fede6 = t735;
    *(uint8_t*)0x7fff001fede5 = t736;
    *(uint8_t*)0x7fff001fede4 = t737;
    *(uint8_t*)0x7fff001fede3 = t738;
    *(uint8_t*)0x7fff001fede2 = t739;
    *(uint8_t*)0x7fff001fede1 = t740;
    *(uint64_t*)0x7fff001fede0 = v6594;

    // 0x180624e1a: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t734;
    *(uint8_t*)0x7fff001fee46 = t735;
    *(uint8_t*)0x7fff001fee45 = t736;
    *(uint8_t*)0x7fff001fee44 = t737;
    *(uint8_t*)0x7fff001fee43 = t738;
    *(uint8_t*)0x7fff001fee42 = t739;
    *(uint8_t*)0x7fff001fee41 = t740;
    *(uint64_t*)0x7fff001fee40 = v6594;

    // 0x180624e21: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t741;
    *(uint8_t*)0x7fff001fee7e = t742;
    *(uint8_t*)0x7fff001fee7d = t743;
    *(uint8_t*)0x7fff001fee7c = t744;
    *(uint8_t*)0x7fff001fee7b = t745;
    *(uint8_t*)0x7fff001fee7a = t746;
    *(uint8_t*)0x7fff001fee79 = t747;
    *(uint64_t*)0x7fff001fee78 = v6620;

    // 0x180624e25: mov qword ptr [r9 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t748;
    *(uint8_t*)0x7fff001feebe = t749;
    *(uint8_t*)0x7fff001feebd = t750;
    *(uint8_t*)0x7fff001feebc = t751;
    *(uint8_t*)0x7fff001feebb = t752;
    *(uint8_t*)0x7fff001feeba = t753;
    *(uint8_t*)0x7fff001feeb9 = t754;
    *(uint64_t*)0x7fff001feeb8 = v6046;

    // 0x180624e29: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t755;
    *(uint8_t*)0x7fff001feec6 = t756;
    *(uint8_t*)0x7fff001feec5 = t757;
    *(uint8_t*)0x7fff001feec4 = t758;
    *(uint8_t*)0x7fff001feec3 = t759;
    *(uint8_t*)0x7fff001feec2 = t760;
    *(uint8_t*)0x7fff001feec1 = t761;
    *(uint64_t*)0x7fff001feec0 = v6501;

    // 0x180624e37: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6655;

    // 0x180624e45: and esi, edx
    *(bytes<0>*)<sym> = t762;

    // 0x180624e68: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t763;
    *(uint8_t*)0x7fff001fef0e = t764;
    *(uint8_t*)0x7fff001fef0d = t765;
    *(uint8_t*)0x7fff001fef0c = t766;
    *(uint8_t*)0x7fff001fef0b = t767;
    *(uint8_t*)0x7fff001fef0a = t768;
    *(uint8_t*)0x7fff001fef09 = t769;
    *(uint64_t*)0x7fff001fef08 = v6716;

    // 0x180624ed2: mov eax, esi
    *(bytes<0>*)<sym> = t770;

    // 0x180624ede: movzx eax, al
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x180624ee5: and eax, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x180624f02: mov edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t563;

    // 0x180624f09: movzx r9d, dil
    *(bytes<0>*)<sym> = t774;
    *(bytes<0>*)<sym> = t775;

    // 0x180624f0d: mov edi, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t557;

    // 0x180624f13: and edi, r9d
    *(bytes<0>*)<sym> = t776;

    // 0x180624f16: or edi, esi
    *(bytes<0>*)<sym> = t777;

    // 0x180624f2d: mov r9d, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t589;

    // 0x180624f3b: movzx esi, sil
    *(bytes<0>*)<sym> = t778;
    *(bytes<0>*)<sym> = t779;

    // 0x180624f3f: mov r9d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t598;

    // 0x180624f43: and r9d, esi
    *(bytes<0>*)<sym> = t780;

    // 0x180624f46: or r9d, edi
    *(bytes<0>*)<sym> = t781;

    // 0x180624f4c: or eax, r9d
    *(bytes<0>*)<sym> = t782;

    // 0x180624f66: mov qword ptr [r8 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6772;

    // 0x180624f6d: mov qword ptr [r8 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t783;
    *(uint8_t*)0x7fff001fefce = t784;
    *(uint8_t*)0x7fff001fefcd = t785;
    *(uint8_t*)0x7fff001fefcc = t786;
    *(uint8_t*)0x7fff001fefcb = t787;
    *(uint8_t*)0x7fff001fefca = t788;
    *(uint8_t*)0x7fff001fefc9 = t789;
    *(uint64_t*)0x7fff001fefc8 = v7070;

    // 0x180624f74: mov qword ptr [r8 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t790;
    *(uint8_t*)0x7fff001fefc6 = t791;
    *(uint8_t*)0x7fff001fefc5 = t792;
    *(uint8_t*)0x7fff001fefc4 = t793;
    *(uint8_t*)0x7fff001fefc3 = t794;
    *(uint8_t*)0x7fff001fefc2 = t795;
    *(uint8_t*)0x7fff001fefc1 = t796;
    *(uint64_t*)0x7fff001fefc0 = v7062;

    // 0x180625044: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t797;
    *(uint8_t*)0x7fff001fefde = t798;
    *(uint8_t*)0x7fff001fefdd = t799;
    *(uint8_t*)0x7fff001fefdc = t800;
    *(uint8_t*)0x7fff001fefdb = t801;
    *(uint8_t*)0x7fff001fefda = t802;
    *(uint8_t*)0x7fff001fefd9 = t803;
    *(uint64_t*)0x7fff001fefd8 = v7348;

    // 0x1806250c1: mov qword ptr [r15 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t804;
    *(uint8_t*)0x7fff001fefe6 = t805;
    *(uint8_t*)0x7fff001fefe5 = t806;
    *(uint8_t*)0x7fff001fefe4 = t807;
    *(uint8_t*)0x7fff001fefe3 = t808;
    *(uint8_t*)0x7fff001fefe2 = t809;
    *(uint8_t*)0x7fff001fefe1 = t810;
    *(uint64_t*)0x7fff001fefe0 = v7480;

    // 0x180625124: mov qword ptr [r15 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t811;
    *(uint8_t*)0x7fff001fefee = t812;
    *(uint8_t*)0x7fff001fefed = t813;
    *(uint8_t*)0x7fff001fefec = t814;
    *(uint8_t*)0x7fff001fefeb = t815;
    *(uint8_t*)0x7fff001fefea = t816;
    *(uint8_t*)0x7fff001fefe9 = t817;
    *(uint64_t*)0x7fff001fefe8 = v7589;

    // 0x1803e8654: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t818;
```

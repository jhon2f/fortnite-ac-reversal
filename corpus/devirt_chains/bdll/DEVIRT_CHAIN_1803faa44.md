# Devirtualized pseudocode — chain bdll_1803faa44

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803faa44` |
| seed | `0x8460516e7b47db6a` |
| insns_emulated | `4000` |
| expected_insns | `1454` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8ceabfeffe5495fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1400 |
| raw mem_writes | 6597 |
| stmts after lifting | 3241 |
| constant-only writes before fold | 1335 |
| constant-only writes after fold  | 1335 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 818 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x26a85bc3b4c74160
   rdx = 0x7ebd3a1e30a1edd0
   r12 = 0xa6f6c877f95ddd03
   r13 = 0x0
   rsp = 0x7fff001fef28
   rip = 0x8ceabfeffe5495fc
```

## CSE common sub-expressions

```
    t1 = (v3112 + v3198)
    t2 = (v3114 + v3198)
    t3 = (v3384 ^ v3380)
    t4 = (v3386 * v3380)
    t5 = (v3397 >> 0x3c)
    t6 = (v3406 >> 0x20)
    t7 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
    t8 = (v3415 ^ v3393)
    t9 = (v3434 * v3380)
   t10 = (v3447 ^ v3445)
   t11 = (v3451 * v3445)
   t12 = (v3462 >> 0x3c)
   t13 = (v3471 >> 0x20)
   t14 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t15 = (v3480 ^ v3458)
   t16 = (v3496 ^ v3494)
   t17 = (v3498 * v3494)
   t18 = (v3509 >> 0x3c)
   t19 = (v3518 >> 0x20)
   t20 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t21 = (v3487 * v3445)
   t22 = (v3527 ^ v3505)
   t23 = (v3538 * v3494)
   t24 = (v3545 ^ v3534)
   t25 = (v3558 ^ v3556)
   t26 = (v3560 * v3556)
   t27 = (v3571 >> 0x3c)
   t28 = (v3580 >> 0x20)
   t29 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t30 = (v3596 ^ v3549)
   t31 = (v3589 ^ v3567)
   t32 = (v3605 * v3556)
   t33 = (v3612 ^ v3534)
   t34 = (v3623 ^ v3616)
   t35 = (v3441 ^ v3534)
   t36 = (v3706 + v3688)
   t37 = (v3625 | v3598)
   t38 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t39 = (v3734 ^ v3732)
   t40 = (v3738 * v3732)
   t41 = (v3749 >> 0x3c)
   t42 = (v3758 >> 0x20)
   t43 = (v3760 >> (zext<64>(extract<7:0>(v3751)) & 0x3f))
   t44 = (v3767 ^ v3745)
   t45 = (v3774 * v3732)
   t46 = (v3781 ^ v3534)
   t47 = concat(0x0, ((v3800 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3806)
   t49 = (v3708 * v3807)
   t50 = (v3970 - v3940)
   t51 = (v3980 + v3940)
   t52 = (v4318 - v4310)
   t53 = (v4328 + v4320)
   t54 = (v4344 ^ v4342)
   t55 = (v4346 * v4342)
   t56 = (v4357 >> 0x3c)
   t57 = (v4366 >> 0x20)
   t58 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t59 = (v4375 ^ v4353)
   t60 = (v4390 * v4342)
   t61 = (v4403 ^ v4401)
   t62 = (v4405 * v4401)
   t63 = (v4416 >> 0x3c)
   t64 = (v4425 >> 0x20)
   t65 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t66 = (v4434 ^ v4412)
   t67 = (v4441 * v4401)
   t68 = (v4397 ^ v4448)
   t69 = (v4459 ^ v4452)
   t70 = (v4470 ^ v4468)
   t71 = (v4472 * v4468)
   t72 = (v4483 >> 0x3c)
   t73 = (v4492 >> 0x20)
   t74 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t75 = (v4501 ^ v4479)
   t76 = (v4508 * v4468)
   t77 = (v4515 ^ v4448)
   t78 = (v4528 ^ v4526)
   t79 = (v4532 * v4526)
   t80 = (v4543 >> 0x3c)
   t81 = (v4552 >> 0x20)
   t82 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t83 = (v4568 ^ v4519)
   t84 = (v4570 | v4461)
   t85 = (v4561 ^ v4539)
   t86 = (v4584 * v4526)
   t87 = (v4591 ^ v4448)
   t88 = (v4602 ^ v4595)
   t89 = (v4624 - v4382)
   t90 = (v4604 | v4577)
   t91 = concat(0x0, ((v4663 == 1) ? 0x1 : 0x0))
   t92 = (v4669 ^ v4667)
   t93 = (v4671 * v4667)
   t94 = (v4682 >> 0x3c)
   t95 = (v4691 >> 0x20)
   t96 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t97 = zext<?>(v4707)
   t98 = (v4700 ^ v4678)
   t99 = (v4726 * v4667)
  t100 = (v4733 ^ v4448)
  t101 = (v4761 - v4382)
  t102 = (v4763 - v4647)
  t103 = (v4783 ^ v4779)
  t104 = (v4785 * v4779)
  t105 = (v4796 >> 0x3c)
  t106 = (v4805 >> 0x20)
  t107 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
  t108 = (v4821 + v4771)
  t109 = (v4814 ^ v4792)
  t110 = (v4831 * v4779)
  t111 = (v4844 ^ v4842)
  t112 = (v4846 * v4842)
  t113 = (v4857 >> 0x3c)
  t114 = (v4866 >> 0x20)
  t115 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
  t116 = (v4875 ^ v4853)
  t117 = (v4882 * v4842)
  t118 = (v4838 ^ v4889)
  t119 = (v4902 ^ v4900)
  t120 = (v4906 * v4900)
  t121 = (v4917 >> 0x3c)
  t122 = (v4926 >> 0x20)
  t123 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
  t124 = (v4942 ^ v4893)
  t125 = (v4935 ^ v4913)
  t126 = (v4951 * v4900)
  t127 = (v4958 ^ v4889)
  t128 = (v4969 ^ v4962)
  t129 = (v4823 * v4708)
  t130 = (v4647 + v4978)
  t131 = (v5006 + v4382)
  t132 = (v5016 - v5008)
  t133 = (v4971 | v4944)
  t134 = concat(extract<63:8>(v5043), ((v5048 == 1) ? 0x1 : 0x0))
  t135 = concat(extract<63:8>(v5043), 0x0)
  t136 = (v5061 ^ v5059)
  t137 = (v5076 * v5059)
  t138 = (v5087 >> 0x3c)
  t139 = (v5096 >> 0x20)
  t140 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
  t141 = (v5105 ^ v5083)
  t142 = (v5112 * v5059)
  t143 = (v5119 ^ v4889)
  t144 = concat(0x0, ((v5145 == 1) ? 0x1 : 0x0))
  t145 = (v5151 ^ v5149)
  t146 = (v5153 * v5149)
  t147 = (v5164 >> 0x3c)
  t148 = (v5173 >> 0x20)
  t149 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
  t150 = (v5182 ^ v5160)
  t151 = (v5209 * v5149)
  t152 = (v5216 ^ v4889)
  t153 = (v5220 - v4382)
  t154 = (v5227 - v4647)
  t155 = (v5235 - v4978)
  t156 = (v5259 + v5251)
  t157 = (v5008 + v5269)
  t158 = (v5287 + v5279)
  t159 = (v5341 * v3034)
  t160 = (v5347 + v5343)
  t161 = (v5359 + v3688)
  t162 = (v5361 * v5369)
  t163 = (v4303 - v5371)
  t164 = (v5394 + v5386)
  t165 = (v5421 + v5269)
  t166 = (v5448 - v5440)
  t167 = (v5460 | v5462)
  t168 = (v5501 * v5369)
  t169 = (v5507 + v5503)
  t170 = (v5503 - v5519)
  t171 = (v5542 + v5534)
  t172 = (v5575 + v5567)
  t173 = (v5609 | v5458)
  t174 = (v5613 | v5620)
  t175 = (v5622 | v5629)
  t176 = (v5658 * v5660)
  t177 = (v5688 * v5686)
  t178 = (v5690 + v5662)
  t179 = (v5682 * v5656)
  t180 = (v5339 + v5738)
  t181 = (v5730 ^ v5759)
  t182 = (v5761 + v5738)
  t183 = (v5787 ^ v5759)
  t184 = (v5818 * v5811)
  t185 = (v5811 - v5824)
  t186 = (v5840 * v5369)
  t187 = (v5369 | v5834)
  t188 = (v5894 + v5836)
  t189 = (v5820 - v5896)
  t190 = -(v5927)
  t191 = (v5943 * v5464)
  t192 = (v5994 | v5992)
  t193 = (v5567 - v5585)
  t194 = (v6025 + v6017)
  t195 = (v6027 * v4708)
  t196 = (v6017 - v6035)
  t197 = (v6058 + v6050)
  t198 = (v6091 + v6083)
  t199 = concat(extract<63:8>(v6083), 0xb0)
  t200 = concat(extract<63:8>(v6083), 0xb1)
  t201 = (v5887 * v6121)
  t202 = (v5768 - v6123)
  t203 = (v6121 - v6123)
  t204 = (v6172 - v5896)
  t205 = (v6182 - v6190)
  t206 = (v5935 - v6190)
  t207 = (v5985 * v6235)
  t208 = (v6241 - v6237)
  t209 = (v6235 - v6237)
  t210 = (v6355 * v6357)
  t211 = (v6357 * v6363)
  t212 = (v6359 + v5713)
  t213 = (v6365 + v5713)
  t214 = (v6369 * v4708)
  t215 = (v6389 + v6385)
  t216 = (v6377 - v6385)
  t217 = (v6123 + v6447)
  t218 = (v6492 + v5945)
  t219 = (v6237 + v6447)
  t220 = (v6570 | v4215)
  t221 = (v6586 * v6579)
  t222 = (v6592 + v6588)
  t223 = (v6594 * v3008)
  t224 = (v6299 * v6621)
  t225 = (v6652 * v6654)
  t226 = (v6656 - v6660)
  t227 = (v6670 + v6662)
  t228 = (v6672 * v6680)
  t229 = (v6682 + v6660)
  t230 = (v6654 + v6686)
  t231 = -(v6686)
  t232 = (v6733 * v6579)
  t233 = (v6739 + v6735)
  t234 = (v6741 * v3047)
  t235 = (v6764 - v6766)
  t236 = (v6776 + v6766)
  t237 = (v6799 * v6579)
  t238 = (v6805 + v6801)
  t239 = (v6807 * v3073)
  t240 = (v6830 * v6322)
  t241 = (v6836 + v6832)
  t242 = (v6861 * v6579)
  t243 = (v6867 + v6863)
  t244 = (v6869 * v3099)
  t245 = (v6892 - v5421)
  t246 = (v6894 - v6902)
  t247 = (v6914 + v6912)
  t248 = (v6916 * v6680)
  t249 = (v6930 + v6928)
  t250 = (v6940 + v6902)
  t251 = (v6958 + v6956)
  t252 = (v6960 + v6924)
  t253 = (v5842 + v2982)
  t254 = (v7008 + v5519)
  t255 = (v7024 + v5585)
  t256 = (v7032 + v6035)
  t257 = (v7064 + v7056)
  t258 = (v7066 + v5301)
  t259 = (v7136 * v7121)
  t260 = (v7144 & v7142)
  t261 = (0x48 + v7138)
  t262 = (v7155 >> 0x22)
  t263 = (v7153 & v7142)
  t264 = zext<?>(v7190)
  t265 = zext<?>(v7193)
  t266 = (v7194 << 0x22)
  t267 = (v7202 | v7175)
  t268 = (v7216 - v7209)
  t269 = -(v7239)
  t270 = (v7241 & v7142)
  t271 = (v7138 - v7134)
  t272 = (v7134 >> 0x22)
  t273 = (v7256 & v7142)
  t274 = zext<?>(v7286)
  t275 = zext<?>(v7303)
  t276 = zext<?>(v7312)
  t277 = (v7313 << 0x22)
  t278 = (v7321 | v7271)
  t279 = (v7337 ^ v7335)
  t280 = (v7339 * v7335)
  t281 = (v7350 >> 0x3c)
  t282 = (v7359 >> 0x20)
  t283 = (v7361 >> (zext<64>(extract<7:0>(v7352)) & 0x3f))
  t284 = (v7368 ^ v7346)
  t285 = (v7375 * v7335)
  t286 = (v7388 ^ v7386)
  t287 = (v7390 * v7386)
  t288 = (v7401 >> 0x3c)
  t289 = (v7410 >> 0x20)
  t290 = (v7412 >> (zext<64>(extract<7:0>(v7403)) & 0x3f))
  t291 = (v7419 ^ v7397)
  t292 = (v7426 * v7386)
  t293 = (v7382 ^ v7433)
  t294 = (v7444 ^ v7437)
  t295 = (v7455 ^ v7453)
  t296 = (v7457 * v7453)
  t297 = (v7468 >> 0x3c)
  t298 = (v7477 >> 0x20)
  t299 = (v7479 >> (zext<64>(extract<7:0>(v7470)) & 0x3f))
  t300 = (v7486 ^ v7464)
  t301 = (v7493 * v7453)
  t302 = (v7500 ^ v7433)
  t303 = (v7511 ^ v7504)
  t304 = (v7513 | v7446)
  t305 = concat(0x0, ((v7532 == 1) ? 0x1 : 0x0))
  t306 = (v7538 ^ v7536)
  t307 = (v7540 * v7536)
  t308 = (v7551 >> 0x3c)
  t309 = (v7560 >> 0x20)
  t310 = (v7562 >> (zext<64>(extract<7:0>(v7553)) & 0x3f))
  t311 = (v7569 ^ v7547)
  t312 = (v7578 * v7536)
  t313 = (v7585 ^ v7433)
  t314 = concat(0x0, ((v7604 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v7610)
  t316 = (v7237 * v7611)
  t317 = (v7328 ^ v7665)
  t318 = (v7667 * v7665)
  t319 = (v7678 >> 0x3c)
  t320 = (v7687 >> 0x20)
  t321 = (v7689 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t322 = (v7698 ^ v7674)
  t323 = (v7716 ^ v7714)
  t324 = (v7718 * v7714)
  t325 = (v7729 >> 0x3c)
  t326 = (v7738 >> 0x20)
  t327 = (v7740 >> (zext<64>(extract<7:0>(v7731)) & 0x3f))
  t328 = (v7712 * v7665)
  t329 = (v7754 ^ v7433)
  t330 = (v7747 ^ v7725)
  t331 = (v7776 * v7714)
  t332 = (v7789 ^ v7787)
  t333 = (v7791 * v7787)
  t334 = (v7802 >> 0x3c)
  t335 = (v7811 >> 0x20)
  t336 = (v7813 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
  t337 = (v7820 ^ v7798)
  t338 = (v7827 * v7787)
  t339 = (v7783 ^ v7834)
  t340 = (v7847 ^ v7845)
  t341 = (v7849 * v7845)
  t342 = (v7860 >> 0x3c)
  t343 = (v7869 >> 0x20)
  t344 = (v7871 >> (zext<64>(extract<7:0>(v7862)) & 0x3f))
  t345 = (v7885 ^ v7838)
  t346 = (v7878 ^ v7856)
  t347 = (v7894 * v7845)
  t348 = (v7901 ^ v7834)
  t349 = (v7912 ^ v7905)
  t350 = (v7914 | v7887)
  t351 = (v7930 ^ v7928)
  t352 = (v7943 * v7928)
  t353 = (v7954 >> 0x3c)
  t354 = (v7963 >> 0x20)
  t355 = (v7965 >> (zext<64>(extract<7:0>(v7956)) & 0x3f))
  t356 = (v7972 ^ v7950)
  t357 = (v7979 * v7928)
  t358 = (v7986 ^ v7834)
  t359 = (v7997 ^ v7990)
  t360 = (v8006 - v7209)
  t361 = (v8008 - v7618)
  t362 = (v8026 * v8024)
  t363 = (v8028 + v6471)
  t364 = (v8066 + v7758)
  t365 = (v8068 * v7633)
  t366 = (v8100 - v8076)
  t367 = (v7999 | v7921)
  t368 = concat(0x0, ((v8126 == 1) ? 0x1 : 0x0))
  t369 = (v7696 ^ v8130)
  t370 = (v8132 * v8130)
  t371 = (v8143 >> 0x3c)
  t372 = (v8152 >> 0x20)
  t373 = (v8154 >> (zext<64>(extract<7:0>(v8145)) & 0x3f))
  t374 = (v8161 ^ v8139)
  t375 = (v8188 * v8130)
  t376 = (v8195 ^ v7834)
  t377 = (v8199 - v8206)
  t378 = (v8222 + v8214)
  t379 = (v8496 - v8262)
  t380 = (v8730 - v8262)
  t381 = (v8761 + v8740)
  t382 = (v8806 ^ v8804)
  t383 = (v8808 * v8804)
  t384 = (v8819 >> 0x3c)
  t385 = (v8828 >> 0x20)
  t386 = (v8830 >> (zext<64>(extract<7:0>(v8821)) & 0x3f))
  t387 = (v8837 ^ v8815)
  t388 = (v8844 * v8804)
  t389 = (v8857 ^ v8855)
  t390 = (v8859 * v8855)
  t391 = (v8870 >> 0x3c)
  t392 = (v8879 >> 0x20)
  t393 = (v8881 >> (zext<64>(extract<7:0>(v8872)) & 0x3f))
  t394 = (v8888 ^ v8866)
  t395 = (v8895 * v8855)
  t396 = (v8902 ^ v8851)
  t397 = (v8915 ^ v8913)
  t398 = (v8917 * v8913)
  t399 = (v8928 >> 0x3c)
  t400 = (v8937 >> 0x20)
  t401 = (v8939 >> (zext<64>(extract<7:0>(v8930)) & 0x3f))
  t402 = (v8953 ^ v8906)
  t403 = (v8946 ^ v8924)
  t404 = (v8962 * v8913)
  t405 = (v8969 ^ v8851)
  t406 = (v8980 ^ v8973)
  t407 = (v9008 - v9000)
  t408 = (v8982 | v8955)
  t409 = concat(0x992016, ((v9040 == 1) ? 0x1 : 0x0))
  t410 = (v9046 ^ v9044)
  t411 = (v9048 * v9044)
  t412 = (v9059 >> 0x3c)
  t413 = (v9068 >> 0x20)
  t414 = (v9070 >> (zext<64>(extract<7:0>(v9061)) & 0x3f))
  t415 = (v9084 + v9086)
  t416 = (v9077 ^ v9055)
  t417 = (v9209 * v9044)
  t418 = (v9216 ^ v8851)
  t419 = concat(0x0, ((v9249 == 1) ? 0x1 : 0x0))
  t420 = (v8802 ^ v9262)
  t421 = (v9264 * v9262)
  t422 = (v9275 >> 0x3c)
  t423 = (v9284 >> 0x20)
  t424 = (v9286 >> (zext<64>(extract<7:0>(v9277)) & 0x3f))
  t425 = (v9293 ^ v9271)
  t426 = (v9300 * v9262)
  t427 = (v9307 ^ v8851)
  t428 = (v9311 - v8262)
  t429 = (v9350 + v9342)
  t430 = (v9000 + v9098)
  t431 = (v9376 + v9368)
  t432 = concat(extract<63:8>(v9368), 0x1)
  t433 = (v9538 - v9540)
  t434 = (v9563 * v9542)
  t435 = (v9571 - v9540)
  t436 = (v9578 - v9565)
  t437 = (v9594 + v9586)
  t438 = (v9604 * v9561)
  t439 = (v9606 + v9610)
  t440 = (v9639 + v9631)
  t441 = (v9704 * v9561)
  t442 = (v9710 * v8032)
  t443 = (v9717 + v7138)
  t444 = (v9706 + v9748)
  t445 = (v9748 - v7758)
  t446 = (v9766 + v9758)
  t447 = (v9758 + v8712)
  t448 = (v9796 + v9788)
  t449 = (v9818 + v9810)
  t450 = (v9610 + v9834)
  t451 = (v9863 + v9740)
  t452 = (v9873 - v9740)
  t453 = -(v9740)
  t454 = (v9945 ^ v8802)
  t455 = (v9962 - v9960)
  t456 = (v9697 * v9964)
  t457 = (v9953 - v9960)
  t458 = (v9976 - v9972)
  t459 = (v9964 - v9972)
  t460 = (v9960 + v9972)
  t461 = (v10045 - v9960)
  t462 = (v10080 * v7121)
  t463 = (v10114 + v9098)
  t464 = (v10132 + v10124)
  t465 = (v10169 + v10161)
  t466 = (v10223 + v10215)
  t467 = (v10225 + v9390)
  t468 = (v10285 * v10455)
  t469 = (v10461 >> 0x20)
  t470 = (v10470 >> 0x3c)
  t471 = (v10463 >> (zext<64>(extract<7:0>(v10472)) & 0x3f))
  t472 = (v10479 ^ v10457)
  t473 = (v10488 * v10455)
  t474 = (v10495 ^ v10451)
  t475 = (v10527 * v10499)
  t476 = (v10533 ^ v10529)
  t477 = extract<63:0>(bvsdiv(0x0, sext<?>(v10535)))
  t478 = extract<63:0>(bvsmod(0x0, sext<?>(v10535)))
  t479 = (v10550 * v10499)
  t480 = (v10556 ^ v10552)
  t481 = (v10565 >> (zext<64>(extract<7:0>(v10558)) & 0x3f))
  t482 = (v10547 + v10558)
  t483 = (v10576 * v10499)
  t484 = (v10582 ^ v10578)
  t485 = (v10591 - v10567)
  t486 = (v10567 + v10547)
  t487 = (((v10611 | v10615) == 1) ? v10574 : v10601)
  t488 = (((~(v10632) & ~(v10636)) == 1) ? v10584 : v10628)
  t489 = (v10642 * v10499)
  t490 = (v10648 ^ v10451)
  t491 = (v10650 ^ v10644)
  t492 = (v10664 * v10499)
  t493 = (v10670 - v10666)
  t494 = (v10535 * v10638)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2050)
  t503 = extract<55:48>(v2050)
  t504 = extract<47:40>(v2050)
  t505 = extract<39:32>(v2050)
  t506 = extract<31:24>(v2050)
  t507 = extract<23:16>(v2050)
  t508 = extract<15:8>(v2050)
  t509 = extract<63:56>(v2056)
  t510 = extract<55:48>(v2056)
  t511 = extract<47:40>(v2056)
  t512 = extract<39:32>(v2056)
  t513 = extract<31:24>(v2056)
  t514 = extract<23:16>(v2056)
  t515 = extract<15:8>(v2056)
  t516 = extract<63:56>(v2048)
  t517 = extract<55:48>(v2048)
  t518 = extract<47:40>(v2048)
  t519 = extract<39:32>(v2048)
  t520 = extract<31:24>(v2048)
  t521 = extract<23:16>(v2048)
  t522 = extract<15:8>(v2048)
  t523 = extract<63:56>(v2049)
  t524 = extract<55:48>(v2049)
  t525 = extract<47:40>(v2049)
  t526 = extract<39:32>(v2049)
  t527 = extract<31:24>(v2049)
  t528 = extract<23:16>(v2049)
  t529 = extract<15:8>(v2049)
  t530 = extract<63:56>(v2055)
  t531 = extract<55:48>(v2055)
  t532 = extract<47:40>(v2055)
  t533 = extract<39:32>(v2055)
  t534 = extract<31:24>(v2055)
  t535 = extract<23:16>(v2055)
  t536 = extract<15:8>(v2055)
  t537 = extract<63:56>(v2054)
  t538 = extract<55:48>(v2054)
  t539 = extract<47:40>(v2054)
  t540 = extract<39:32>(v2054)
  t541 = extract<31:24>(v2054)
  t542 = extract<23:16>(v2054)
  t543 = extract<15:8>(v2054)
  t544 = extract<63:56>(v2051)
  t545 = extract<55:48>(v2051)
  t546 = extract<47:40>(v2051)
  t547 = extract<39:32>(v2051)
  t548 = extract<31:24>(v2051)
  t549 = extract<23:16>(v2051)
  t550 = extract<15:8>(v2051)
  t551 = extract<63:56>(v2247)
  t552 = extract<55:48>(v2247)
  t553 = extract<47:40>(v2247)
  t554 = extract<39:32>(v2247)
  t555 = extract<31:24>(v2247)
  t556 = extract<23:16>(v2247)
  t557 = extract<15:8>(v2247)
  t558 = extract<63:56>(v2058)
  t559 = extract<55:48>(v2058)
  t560 = extract<47:40>(v2058)
  t561 = extract<39:32>(v2058)
  t562 = extract<31:24>(v2058)
  t563 = extract<23:16>(v2058)
  t564 = extract<15:8>(v2058)
  t565 = extract<63:56>(v2053)
  t566 = extract<55:48>(v2053)
  t567 = extract<47:40>(v2053)
  t568 = extract<39:32>(v2053)
  t569 = extract<31:24>(v2053)
  t570 = extract<23:16>(v2053)
  t571 = extract<15:8>(v2053)
  t572 = extract<63:56>(v2057)
  t573 = extract<55:48>(v2057)
  t574 = extract<47:40>(v2057)
  t575 = extract<39:32>(v2057)
  t576 = extract<31:24>(v2057)
  t577 = extract<23:16>(v2057)
  t578 = extract<15:8>(v2057)
  t579 = extract<63:56>(v2805)
  t580 = extract<55:48>(v2805)
  t581 = extract<47:40>(v2805)
  t582 = extract<39:32>(v2805)
  t583 = extract<31:24>(v2805)
  t584 = extract<23:16>(v2805)
  t585 = extract<15:8>(v2805)
  t586 = extract<63:56>(v2995)
  t587 = extract<55:48>(v2995)
  t588 = extract<47:40>(v2995)
  t589 = extract<39:32>(v2995)
  t590 = extract<31:24>(v2995)
  t591 = extract<23:16>(v2995)
  t592 = extract<15:8>(v2995)
  t593 = extract<63:56>(v3008)
  t594 = extract<55:48>(v3008)
  t595 = extract<47:40>(v3008)
  t596 = extract<39:32>(v3008)
  t597 = extract<31:24>(v3008)
  t598 = extract<23:16>(v3008)
  t599 = extract<15:8>(v3008)
  t600 = extract<63:56>(v3021)
  t601 = extract<55:48>(v3021)
  t602 = extract<47:40>(v3021)
  t603 = extract<39:32>(v3021)
  t604 = extract<31:24>(v3021)
  t605 = extract<23:16>(v3021)
  t606 = extract<15:8>(v3021)
  t607 = extract<63:56>(v3034)
  t608 = extract<55:48>(v3034)
  t609 = extract<47:40>(v3034)
  t610 = extract<39:32>(v3034)
  t611 = extract<31:24>(v3034)
  t612 = extract<23:16>(v3034)
  t613 = extract<15:8>(v3034)
  t614 = extract<63:56>(v3060)
  t615 = extract<55:48>(v3060)
  t616 = extract<47:40>(v3060)
  t617 = extract<39:32>(v3060)
  t618 = extract<31:24>(v3060)
  t619 = extract<23:16>(v3060)
  t620 = extract<15:8>(v3060)
  t621 = extract<63:56>(v3073)
  t622 = extract<55:48>(v3073)
  t623 = extract<47:40>(v3073)
  t624 = extract<39:32>(v3073)
  t625 = extract<31:24>(v3073)
  t626 = extract<23:16>(v3073)
  t627 = extract<15:8>(v3073)
  t628 = extract<63:56>(v3099)
  t629 = extract<55:48>(v3099)
  t630 = extract<47:40>(v3099)
  t631 = extract<39:32>(v3099)
  t632 = extract<31:24>(v3099)
  t633 = extract<23:16>(v3099)
  t634 = extract<15:8>(v3099)
  t635 = extract<63:56>(v3217)
  t636 = extract<55:48>(v3217)
  t637 = extract<47:40>(v3217)
  t638 = extract<39:32>(v3217)
  t639 = extract<31:24>(v3217)
  t640 = extract<23:16>(v3217)
  t641 = extract<15:8>(v3217)
  t642 = extract<63:56>(v3236)
  t643 = extract<55:48>(v3236)
  t644 = extract<47:40>(v3236)
  t645 = extract<39:32>(v3236)
  t646 = extract<31:24>(v3236)
  t647 = extract<23:16>(v3236)
  t648 = extract<15:8>(v3236)
  t649 = extract<63:56>(v3688)
  t650 = extract<55:48>(v3688)
  t651 = extract<47:40>(v3688)
  t652 = extract<39:32>(v3688)
  t653 = extract<31:24>(v3688)
  t654 = extract<23:16>(v3688)
  t655 = extract<15:8>(v3688)
  t656 = (v3785 - v3792)
  t657 = (extract<31:0>(v3804) & extract<31:0>(v3730))
  t658 = extract<63:56>(v3807)
  t659 = extract<55:48>(v3807)
  t660 = extract<47:40>(v3807)
  t661 = extract<39:32>(v3807)
  t662 = extract<31:24>(v3806)
  t663 = extract<23:16>(v3806)
  t664 = extract<15:8>(v3806)
  t665 = extract<63:56>(v4062)
  t666 = extract<55:48>(v4062)
  t667 = extract<47:40>(v4062)
  t668 = extract<39:32>(v4062)
  t669 = extract<31:24>(v4062)
  t670 = extract<23:16>(v4062)
  t671 = extract<15:8>(v4062)
  t672 = (0x1 & extract<31:0>(v4665))
  t673 = extract<63:56>(v4708)
  t674 = extract<55:48>(v4708)
  t675 = extract<47:40>(v4708)
  t676 = extract<39:32>(v4708)
  t677 = extract<31:24>(v4707)
  t678 = extract<23:16>(v4707)
  t679 = extract<15:8>(v4707)
  t680 = extract<63:56>(v4737)
  t681 = extract<55:48>(v4737)
  t682 = extract<47:40>(v4737)
  t683 = extract<39:32>(v4737)
  t684 = extract<31:24>(v4737)
  t685 = extract<23:16>(v4737)
  t686 = extract<15:8>(v4737)
  t687 = extract<63:56>(v4904)
  t688 = extract<55:48>(v4904)
  t689 = extract<47:40>(v4904)
  t690 = extract<39:32>(v4904)
  t691 = extract<31:24>(v4904)
  t692 = extract<23:16>(v4904)
  t693 = extract<15:8>(v4904)
  t694 = (v5123 - v5130)
  t695 = extract<63:56>(v5301)
  t696 = extract<55:48>(v5301)
  t697 = extract<47:40>(v5301)
  t698 = extract<39:32>(v5301)
  t699 = extract<31:24>(v5301)
  t700 = extract<23:16>(v5301)
  t701 = extract<15:8>(v5301)
  t702 = extract<63:56>(v5324)
  t703 = extract<55:48>(v5324)
  t704 = extract<47:40>(v5324)
  t705 = extract<39:32>(v5324)
  t706 = extract<31:24>(v5324)
  t707 = extract<23:16>(v5324)
  t708 = extract<15:8>(v5324)
  t709 = extract<63:56>(v5371)
  t710 = extract<55:48>(v5371)
  t711 = extract<47:40>(v5371)
  t712 = extract<39:32>(v5371)
  t713 = extract<31:24>(v5371)
  t714 = extract<23:16>(v5371)
  t715 = extract<15:8>(v5371)
  t716 = extract<63:56>(v5421)
  t717 = extract<55:48>(v5421)
  t718 = extract<47:40>(v5421)
  t719 = extract<39:32>(v5421)
  t720 = extract<31:24>(v5421)
  t721 = extract<23:16>(v5421)
  t722 = extract<15:8>(v5421)
  t723 = extract<63:56>(v5471)
  t724 = extract<55:48>(v5471)
  t725 = extract<47:40>(v5471)
  t726 = extract<39:32>(v5471)
  t727 = extract<31:24>(v5471)
  t728 = extract<23:16>(v5471)
  t729 = extract<15:8>(v5471)
  t730 = extract<63:56>(v5486)
  t731 = extract<55:48>(v5486)
  t732 = extract<47:40>(v5486)
  t733 = extract<39:32>(v5486)
  t734 = extract<31:24>(v5486)
  t735 = extract<23:16>(v5486)
  t736 = extract<15:8>(v5486)
  t737 = extract<63:56>(v5519)
  t738 = extract<55:48>(v5519)
  t739 = extract<47:40>(v5519)
  t740 = extract<39:32>(v5519)
  t741 = extract<31:24>(v5519)
  t742 = extract<23:16>(v5519)
  t743 = extract<15:8>(v5519)
  t744 = extract<63:56>(v5585)
  t745 = extract<55:48>(v5585)
  t746 = extract<47:40>(v5585)
  t747 = extract<39:32>(v5585)
  t748 = extract<31:24>(v5585)
  t749 = extract<23:16>(v5585)
  t750 = extract<15:8>(v5585)
  t751 = extract<63:56>(v5631)
  t752 = extract<55:48>(v5631)
  t753 = extract<47:40>(v5631)
  t754 = extract<39:32>(v5631)
  t755 = extract<31:24>(v5631)
  t756 = extract<23:16>(v5631)
  t757 = extract<15:8>(v5631)
  t758 = extract<63:56>(v5694)
  t759 = extract<55:48>(v5694)
  t760 = extract<47:40>(v5694)
  t761 = extract<39:32>(v5694)
  t762 = extract<31:24>(v5694)
  t763 = extract<23:16>(v5694)
  t764 = extract<15:8>(v5694)
  t765 = extract<63:56>(v5740)
  t766 = extract<55:48>(v5740)
  t767 = extract<47:40>(v5740)
  t768 = extract<39:32>(v5740)
  t769 = extract<31:24>(v5740)
  t770 = extract<23:16>(v5740)
  t771 = extract<15:8>(v5740)
  t772 = extract<63:56>(v5896)
  t773 = extract<55:48>(v5896)
  t774 = extract<47:40>(v5896)
  t775 = extract<39:32>(v5896)
  t776 = extract<31:24>(v5896)
  t777 = extract<23:16>(v5896)
  t778 = extract<15:8>(v5896)
  t779 = extract<63:56>(v5945)
  t780 = extract<55:48>(v5945)
  t781 = extract<47:40>(v5945)
  t782 = extract<39:32>(v5945)
  t783 = extract<31:24>(v5945)
  t784 = extract<23:16>(v5945)
  t785 = extract<15:8>(v5945)
  t786 = extract<63:56>(v6035)
  t787 = extract<55:48>(v6035)
  t788 = extract<47:40>(v6035)
  t789 = extract<39:32>(v6035)
  t790 = extract<31:24>(v6035)
  t791 = extract<23:16>(v6035)
  t792 = extract<15:8>(v6035)
  t793 = extract<63:56>(v6093)
  t794 = extract<55:48>(v6093)
  t795 = extract<47:40>(v6093)
  t796 = extract<39:32>(v6093)
  t797 = extract<31:24>(v6093)
  t798 = extract<23:16>(v6093)
  t799 = extract<15:8>(v6093)
  t800 = extract<63:56>(v6421)
  t801 = extract<55:48>(v6421)
  t802 = extract<47:40>(v6421)
  t803 = extract<39:32>(v6421)
  t804 = extract<31:24>(v6421)
  t805 = extract<23:16>(v6421)
  t806 = extract<15:8>(v6421)
  t807 = extract<63:56>(v6411)
  t808 = extract<55:48>(v6411)
  t809 = extract<47:40>(v6411)
  t810 = extract<39:32>(v6411)
  t811 = extract<31:24>(v6411)
  t812 = extract<23:16>(v6411)
  t813 = extract<15:8>(v6411)
  t814 = extract<63:56>(v6471)
  t815 = extract<55:48>(v6471)
  t816 = extract<47:40>(v6471)
  t817 = extract<39:32>(v6471)
  t818 = extract<31:24>(v6471)
  t819 = extract<23:16>(v6471)
  t820 = extract<15:8>(v6471)
  t821 = extract<63:56>(v6516)
  t822 = extract<55:48>(v6516)
  t823 = extract<47:40>(v6516)
  t824 = extract<39:32>(v6516)
  t825 = extract<31:24>(v6516)
  t826 = extract<23:16>(v6516)
  t827 = extract<15:8>(v6516)
  t828 = extract<63:56>(v6551)
  t829 = extract<55:48>(v6551)
  t830 = extract<47:40>(v6551)
  t831 = extract<39:32>(v6551)
  t832 = extract<31:24>(v6551)
  t833 = extract<23:16>(v6551)
  t834 = extract<15:8>(v6551)
  t835 = extract<63:56>(v6602)
  t836 = extract<55:48>(v6602)
  t837 = extract<47:40>(v6602)
  t838 = extract<39:32>(v6602)
  t839 = extract<31:24>(v6602)
  t840 = extract<23:16>(v6602)
  t841 = extract<15:8>(v6602)
  t842 = extract<63:56>(v6633)
  t843 = extract<55:48>(v6633)
  t844 = extract<47:40>(v6633)
  t845 = extract<39:32>(v6633)
  t846 = extract<31:24>(v6633)
  t847 = extract<23:16>(v6633)
  t848 = extract<15:8>(v6633)
  t849 = extract<63:56>(v6714)
  t850 = extract<55:48>(v6714)
  t851 = extract<47:40>(v6714)
  t852 = extract<39:32>(v6714)
  t853 = extract<31:24>(v6714)
  t854 = extract<23:16>(v6714)
  t855 = extract<15:8>(v6714)
  t856 = extract<63:56>(v6749)
  t857 = extract<55:48>(v6749)
  t858 = extract<47:40>(v6749)
  t859 = extract<39:32>(v6749)
  t860 = extract<31:24>(v6749)
  t861 = extract<23:16>(v6749)
  t862 = extract<15:8>(v6749)
  t863 = extract<63:56>(v6780)
  t864 = extract<55:48>(v6780)
  t865 = extract<47:40>(v6780)
  t866 = extract<39:32>(v6780)
  t867 = extract<31:24>(v6780)
  t868 = extract<23:16>(v6780)
  t869 = extract<15:8>(v6780)
  t870 = extract<63:56>(v6815)
  t871 = extract<55:48>(v6815)
  t872 = extract<47:40>(v6815)
  t873 = extract<39:32>(v6815)
  t874 = extract<31:24>(v6815)
  t875 = extract<23:16>(v6815)
  t876 = extract<15:8>(v6815)
  t877 = extract<63:56>(v6877)
  t878 = extract<55:48>(v6877)
  t879 = extract<47:40>(v6877)
  t880 = extract<39:32>(v6877)
  t881 = extract<31:24>(v6877)
  t882 = extract<23:16>(v6877)
  t883 = extract<15:8>(v6877)
  t884 = extract<63:56>(v6968)
  t885 = extract<55:48>(v6968)
  t886 = extract<47:40>(v6968)
  t887 = extract<39:32>(v6968)
  t888 = extract<31:24>(v6968)
  t889 = extract<23:16>(v6968)
  t890 = extract<15:8>(v6968)
  t891 = extract<63:56>(v7092)
  t892 = extract<55:48>(v7092)
  t893 = extract<47:40>(v7092)
  t894 = extract<39:32>(v7092)
  t895 = extract<31:24>(v7092)
  t896 = extract<23:16>(v7092)
  t897 = extract<15:8>(v7092)
  t898 = extract<63:56>(v7121)
  t899 = extract<55:48>(v7121)
  t900 = extract<47:40>(v7121)
  t901 = extract<39:32>(v7121)
  t902 = extract<31:24>(v7121)
  t903 = extract<23:16>(v7121)
  t904 = extract<15:8>(v7121)
  t905 = extract<63:56>(v7138)
  t906 = extract<55:48>(v7138)
  t907 = extract<47:40>(v7138)
  t908 = extract<39:32>(v7138)
  t909 = extract<31:24>(v7138)
  t910 = extract<23:16>(v7138)
  t911 = extract<15:8>(v7138)
  t912 = (v7175 - 0x48)
  t913 = extract<31:0>(v7168)
  t914 = (v7190 + zext<?>(v7184))
  t915 = extract<63:56>(v7209)
  t916 = extract<55:48>(v7209)
  t917 = extract<47:40>(v7209)
  t918 = extract<39:32>(v7209)
  t919 = extract<31:24>(v7209)
  t920 = extract<23:16>(v7209)
  t921 = extract<15:8>(v7209)
  t922 = (v7271 - v7146)
  t923 = (extract<31:0>(v7168) + zext<?>(v7280))
  t924 = (v7249 - 0x1)
  t925 = ((v7286 + 0xffffffff) + zext<?>(v7297))
  t926 = (v7303 - extract<31:0>(v7264))
  t927 = (v7589 - v7596)
  t928 = (extract<31:0>(v7608) & extract<31:0>(v7534))
  t929 = extract<63:56>(v7618)
  t930 = extract<55:48>(v7618)
  t931 = extract<47:40>(v7618)
  t932 = extract<39:32>(v7618)
  t933 = extract<31:24>(v7618)
  t934 = extract<23:16>(v7618)
  t935 = extract<15:8>(v7618)
  t936 = extract<63:56>(v7611)
  t937 = extract<55:48>(v7611)
  t938 = extract<47:40>(v7611)
  t939 = extract<39:32>(v7611)
  t940 = extract<31:24>(v7610)
  t941 = extract<23:16>(v7610)
  t942 = extract<15:8>(v7610)
  t943 = extract<63:56>(v7758)
  t944 = extract<55:48>(v7758)
  t945 = extract<47:40>(v7758)
  t946 = extract<39:32>(v7758)
  t947 = extract<31:24>(v7758)
  t948 = extract<23:16>(v7758)
  t949 = extract<15:8>(v7758)
  t950 = extract<63:56>(v7696)
  t951 = extract<55:48>(v7696)
  t952 = extract<47:40>(v7696)
  t953 = extract<39:32>(v7696)
  t954 = extract<31:24>(v7696)
  t955 = extract<23:16>(v7696)
  t956 = extract<15:8>(v7696)
  t957 = extract<63:56>(v8032)
  t958 = extract<55:48>(v8032)
  t959 = extract<47:40>(v8032)
  t960 = extract<39:32>(v8032)
  t961 = extract<31:24>(v8032)
  t962 = extract<23:16>(v8032)
  t963 = extract<15:8>(v8032)
  t964 = extract<63:56>(v9098)
  t965 = extract<55:48>(v9098)
  t966 = extract<47:40>(v9098)
  t967 = extract<39:32>(v9098)
  t968 = extract<31:24>(v9098)
  t969 = extract<23:16>(v9098)
  t970 = extract<15:8>(v9098)
  t971 = extract<63:56>(v9124)
  t972 = extract<55:48>(v9124)
  t973 = extract<47:40>(v9124)
  t974 = extract<39:32>(v9124)
  t975 = extract<31:24>(v9124)
  t976 = extract<23:16>(v9124)
  t977 = extract<15:8>(v9124)
  t978 = extract<63:56>(v9137)
  t979 = extract<55:48>(v9137)
  t980 = extract<47:40>(v9137)
  t981 = extract<39:32>(v9137)
  t982 = extract<31:24>(v9137)
  t983 = extract<23:16>(v9137)
  t984 = extract<15:8>(v9137)
  t985 = extract<63:56>(v9150)
  t986 = extract<55:48>(v9150)
  t987 = extract<47:40>(v9150)
  t988 = extract<39:32>(v9150)
  t989 = extract<31:24>(v9150)
  t990 = extract<23:16>(v9150)
  t991 = extract<15:8>(v9150)
  t992 = extract<63:56>(v9163)
  t993 = extract<55:48>(v9163)
  t994 = extract<47:40>(v9163)
  t995 = extract<39:32>(v9163)
  t996 = extract<31:24>(v9163)
  t997 = extract<23:16>(v9163)
  t998 = extract<15:8>(v9163)
  t999 = extract<63:56>(v9176)
  t1000 = extract<55:48>(v9176)
  t1001 = extract<47:40>(v9176)
  t1002 = extract<39:32>(v9176)
  t1003 = extract<31:24>(v9176)
  t1004 = extract<23:16>(v9176)
  t1005 = extract<15:8>(v9176)
  t1006 = extract<63:56>(v8802)
  t1007 = extract<55:48>(v8802)
  t1008 = extract<47:40>(v8802)
  t1009 = extract<39:32>(v8802)
  t1010 = extract<31:24>(v8802)
  t1011 = extract<23:16>(v8802)
  t1012 = extract<15:8>(v8802)
  t1013 = extract<7:0>(v8802)
  t1014 = extract<31:0>(v8802)
  t1015 = (v9227 - v9234)
  t1016 = extract<63:56>(v9390)
  t1017 = extract<55:48>(v9390)
  t1018 = extract<47:40>(v9390)
  t1019 = extract<39:32>(v9390)
  t1020 = extract<31:24>(v9390)
  t1021 = extract<23:16>(v9390)
  t1022 = extract<15:8>(v9390)
  t1023 = extract<63:56>(v9398)
  t1024 = extract<55:48>(v9398)
  t1025 = extract<47:40>(v9398)
  t1026 = extract<39:32>(v9398)
  t1027 = extract<31:24>(v9398)
  t1028 = extract<23:16>(v9398)
  t1029 = extract<15:8>(v9398)
  t1030 = extract<63:56>(v9494)
  t1031 = extract<55:48>(v9494)
  t1032 = extract<47:40>(v9494)
  t1033 = extract<39:32>(v9494)
  t1034 = extract<31:24>(v9494)
  t1035 = extract<23:16>(v9494)
  t1036 = extract<15:8>(v9494)
  t1037 = extract<63:56>(v9542)
  t1038 = extract<55:48>(v9542)
  t1039 = extract<47:40>(v9542)
  t1040 = extract<39:32>(v9542)
  t1041 = extract<31:24>(v9542)
  t1042 = extract<23:16>(v9542)
  t1043 = extract<15:8>(v9542)
  t1044 = extract<63:56>(v9721)
  t1045 = extract<55:48>(v9721)
  t1046 = extract<47:40>(v9721)
  t1047 = extract<39:32>(v9721)
  t1048 = extract<31:24>(v9721)
  t1049 = extract<23:16>(v9721)
  t1050 = extract<15:8>(v9721)
  t1051 = extract<63:56>(v9915)
  t1052 = extract<55:48>(v9915)
  t1053 = extract<47:40>(v9915)
  t1054 = extract<39:32>(v9915)
  t1055 = extract<31:24>(v9915)
  t1056 = extract<23:16>(v9915)
  t1057 = extract<15:8>(v9915)
  t1058 = extract<63:56>(v10026)
  t1059 = extract<55:48>(v10026)
  t1060 = extract<47:40>(v10026)
  t1061 = extract<39:32>(v10026)
  t1062 = extract<31:24>(v10026)
  t1063 = extract<23:16>(v10026)
  t1064 = extract<15:8>(v10026)
  t1065 = extract<63:56>(v10059)
  t1066 = extract<55:48>(v10059)
  t1067 = extract<47:40>(v10059)
  t1068 = extract<39:32>(v10059)
  t1069 = extract<31:24>(v10059)
  t1070 = extract<23:16>(v10059)
  t1071 = extract<15:8>(v10059)
  t1072 = extract<63:56>(v10095)
  t1073 = extract<55:48>(v10095)
  t1074 = extract<47:40>(v10095)
  t1075 = extract<39:32>(v10095)
  t1076 = extract<31:24>(v10095)
  t1077 = extract<23:16>(v10095)
  t1078 = extract<15:8>(v10095)
  t1079 = extract<63:56>(v10142)
  t1080 = extract<55:48>(v10142)
  t1081 = extract<47:40>(v10142)
  t1082 = extract<39:32>(v10142)
  t1083 = extract<31:24>(v10142)
  t1084 = extract<23:16>(v10142)
  t1085 = extract<15:8>(v10142)
  t1086 = extract<63:56>(v10291)
  t1087 = extract<55:48>(v10291)
  t1088 = extract<47:40>(v10291)
  t1089 = extract<39:32>(v10291)
  t1090 = extract<31:24>(v10291)
  t1091 = extract<23:16>(v10291)
  t1092 = extract<15:8>(v10291)
  t1093 = extract<63:56>(v10295)
  t1094 = extract<55:48>(v10295)
  t1095 = extract<47:40>(v10295)
  t1096 = extract<39:32>(v10295)
  t1097 = extract<31:24>(v10295)
  t1098 = extract<23:16>(v10295)
  t1099 = extract<15:8>(v10295)
  t1100 = extract<63:56>(v10315)
  t1101 = extract<55:48>(v10315)
  t1102 = extract<47:40>(v10315)
  t1103 = extract<39:32>(v10315)
  t1104 = extract<31:24>(v10315)
  t1105 = extract<23:16>(v10315)
  t1106 = extract<15:8>(v10315)
  t1107 = extract<63:56>(v10305)
  t1108 = extract<55:48>(v10305)
  t1109 = extract<47:40>(v10305)
  t1110 = extract<39:32>(v10305)
  t1111 = extract<31:24>(v10305)
  t1112 = extract<23:16>(v10305)
  t1113 = extract<15:8>(v10305)
  t1114 = extract<63:56>(v10311)
  t1115 = extract<55:48>(v10311)
  t1116 = extract<47:40>(v10311)
  t1117 = extract<39:32>(v10311)
  t1118 = extract<31:24>(v10311)
  t1119 = extract<23:16>(v10311)
  t1120 = extract<15:8>(v10311)
  t1121 = extract<63:56>(v10269)
  t1122 = extract<55:48>(v10269)
  t1123 = extract<47:40>(v10269)
  t1124 = extract<39:32>(v10269)
  t1125 = extract<31:24>(v10269)
  t1126 = extract<23:16>(v10269)
  t1127 = extract<15:8>(v10269)
  t1128 = extract<63:56>(v10325)
  t1129 = extract<55:48>(v10325)
  t1130 = extract<47:40>(v10325)
  t1131 = extract<39:32>(v10325)
  t1132 = extract<31:24>(v10325)
  t1133 = extract<23:16>(v10325)
  t1134 = extract<15:8>(v10325)
  t1135 = extract<63:56>(v10303)
  t1136 = extract<55:48>(v10303)
  t1137 = extract<47:40>(v10303)
  t1138 = extract<39:32>(v10303)
  t1139 = extract<31:24>(v10303)
  t1140 = extract<23:16>(v10303)
  t1141 = extract<15:8>(v10303)
  t1142 = (v10601 - v10574)
  t1143 = extract<63:56>(v10574)
  t1144 = extract<55:48>(v10574)
  t1145 = extract<47:40>(v10574)
  t1146 = extract<39:32>(v10574)
  t1147 = extract<31:24>(v10574)
  t1148 = extract<23:16>(v10574)
  t1149 = extract<15:8>(v10574)
  t1150 = (v10547 - v10593)
  t1151 = extract<7:0>(v10666)
  t1152 = (0x2 * extract<7:0>(v10666))
  t1153 = (0x3 * extract<7:0>(v10666))
  t1154 = (0x4 * extract<7:0>(v10666))
  t1155 = (0x5 * extract<7:0>(v10666))
  t1156 = (0x6 * extract<7:0>(v10666))
  t1157 = (0x7 * extract<7:0>(v10666))
  t1158 = (0x8 * extract<7:0>(v10666))
  t1159 = (0x9 * extract<7:0>(v10666))
  t1160 = (0xa * extract<7:0>(v10666))
  t1161 = (0xb * extract<7:0>(v10666))
  t1162 = (0xc * extract<7:0>(v10666))
  t1163 = (0xd * extract<7:0>(v10666))
  t1164 = (0xe * extract<7:0>(v10666))
  t1165 = (0xf * extract<7:0>(v10666))
  t1166 = (0x10 * extract<7:0>(v10666))
  t1167 = (0x11 * extract<7:0>(v10666))
  t1168 = (0x12 * extract<7:0>(v10666))
  t1169 = (0x13 * extract<7:0>(v10666))
  t1170 = (0x14 * extract<7:0>(v10666))
  t1171 = (0x15 * extract<7:0>(v10666))
  t1172 = (0x16 * extract<7:0>(v10666))
  t1173 = (0x17 * extract<7:0>(v10666))
  t1174 = (0x18 * extract<7:0>(v10666))
  t1175 = (0x19 * extract<7:0>(v10666))
  t1176 = (0x1a * extract<7:0>(v10666))
  t1177 = (0x1b * extract<7:0>(v10666))
  t1178 = (0x1c * extract<7:0>(v10666))
  t1179 = (0x1d * extract<7:0>(v10666))
  t1180 = (0x1e * extract<7:0>(v10666))
  t1181 = (0x1f * extract<7:0>(v10666))
  t1182 = (0x20 * extract<7:0>(v10666))
  t1183 = (0x21 * extract<7:0>(v10666))
  t1184 = (0x22 * extract<7:0>(v10666))
  t1185 = (0x23 * extract<7:0>(v10666))
  t1186 = (0x24 * extract<7:0>(v10666))
  t1187 = (0x25 * extract<7:0>(v10666))
  t1188 = (0x26 * extract<7:0>(v10666))
  t1189 = (0x27 * extract<7:0>(v10666))
  t1190 = (0x28 * extract<7:0>(v10666))
  t1191 = (0x29 * extract<7:0>(v10666))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180221a54: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d61732: mov rbp, rsp
    rbp = v2770;

    // 0x180d6173c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d61747: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d61753: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d6175b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d617bb: mov rdx, rdi
    rdx = v2917;

    // 0x180d617be: mov r14, rdi
    r14 = v2917;

    // 0x180d617c4: mov rdi, rdx
    rdi = v2923;

    // 0x180d617e1: imul r9, r8
    r9 = v2943;

    // 0x180d617eb: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180d617f7: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180d61800: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x180d6180f: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180d6181e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180d6183c: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180d6184b: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180d6185a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180d61869: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180d61878: mov rbx, qword ptr [r12 + 0x38]
    rbx = v2050;

    // 0x180d6187d: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x180d618b0: imul rcx, r8
    rcx = v3148;

    // 0x180d618df: add rbx, rcx
    rbx = t1;

    // 0x180d618e9: add r11, rcx
    r11 = t2;

    // 0x180d6191b: mov rcx, r9
    rcx = v2982;

    // 0x180d61975: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2805;

    // 0x180d6197c: mov r11, rbx
    r11 = v3382;

    // 0x180d6197f: xor r11, r10
    r11 = t3;

    // 0x180d61982: imul r11, r10
    r11 = t4;

    // 0x180d61986: mov rcx, r11
    rcx = v3393;

    // 0x180d61989: shr rcx, 0x3c
    rcx = t5;

    // 0x180d6198d: mov r9, r11
    r9 = v3393;

    // 0x180d61990: shr r9, 0x20
    r9 = t6;

    // 0x180d61994: shr r9, cl
    r9 = t7;

    // 0x180d619a4: mov rdx, rcx
    rdx = v3424;

    // 0x180d619a7: xor r9, r11
    r9 = t8;

    // 0x180d619aa: imul r9, r10
    r9 = t9;

    // 0x180d619b8: mov r11, rbx
    r11 = v3382;

    // 0x180d619bb: mov r15, rbx
    r15 = v3382;

    // 0x180d619be: xor r11, r8
    r11 = t10;

    // 0x180d619c1: imul r11, r8
    r11 = t11;

    // 0x180d619c5: mov rcx, r11
    rcx = v3458;

    // 0x180d619c8: shr rcx, 0x3c
    rcx = t12;

    // 0x180d619cc: mov r10, r11
    r10 = v3458;

    // 0x180d619cf: shr r10, 0x20
    r10 = t13;

    // 0x180d619d3: shr r10, cl
    r10 = t14;

    // 0x180d619d6: xor r10, r11
    r10 = t15;

    // 0x180d619e3: mov r14, r15
    r14 = v3449;

    // 0x180d619e6: xor r14, rbx
    r14 = t16;

    // 0x180d619e9: imul r14, rbx
    r14 = t17;

    // 0x180d619ed: mov rcx, r14
    rcx = v3505;

    // 0x180d619f0: shr rcx, 0x3c
    rcx = t18;

    // 0x180d619f4: mov r11, r14
    r11 = v3505;

    // 0x180d619f7: shr r11, 0x20
    r11 = t19;

    // 0x180d619fb: shr r11, cl
    r11 = t20;

    // 0x180d619fe: imul r10, r8
    r10 = t21;

    // 0x180d61a02: xor r11, r14
    r11 = t22;

    // 0x180d61a05: imul r11, rbx
    r11 = t23;

    // 0x180d61a09: xor r11, r10
    r11 = t24;

    // 0x180d61a16: mov rbx, r15
    rbx = v3449;

    // 0x180d61a19: xor rbx, r8
    rbx = t25;

    // 0x180d61a1c: imul rbx, r8
    rbx = t26;

    // 0x180d61a20: mov rcx, rbx
    rcx = v3567;

    // 0x180d61a23: shr rcx, 0x3c
    rcx = t27;

    // 0x180d61a27: mov r14, rbx
    r14 = v3567;

    // 0x180d61a2a: shr r14, 0x20
    r14 = t28;

    // 0x180d61a2e: shr r14, cl
    r14 = t29;

    // 0x180d61a3b: xor rcx, r11
    rcx = t30;

    // 0x180d61a3e: xor r14, rbx
    r14 = t31;

    // 0x180d61a41: imul r14, r8
    r14 = t32;

    // 0x180d61a45: xor r14, r10
    r14 = t33;

    // 0x180d61a52: xor r11, r14
    r11 = t34;

    // 0x180d61a71: xor r9, r10
    r9 = t35;

    // 0x180d61a82: add r8, r9
    r8 = t36;

    // 0x180d61a87: or r11, rcx
    r11 = t37;

    // 0x180d61a8a: sete bl
    rbx = t38;

    // 0x180d61a97: mov r14, r15
    r14 = v3449;

    // 0x180d61a9a: mov r13, r15
    r13 = v3449;

    // 0x180d61a9d: xor r14, r11
    r14 = t39;

    // 0x180d61aa0: imul r14, r11
    r14 = t40;

    // 0x180d61aa4: mov rcx, r14
    rcx = v3745;

    // 0x180d61aa7: shr rcx, 0x3c
    rcx = t41;

    // 0x180d61aab: mov r15, r14
    r15 = v3745;

    // 0x180d61aae: shr r15, 0x20
    r15 = t42;

    // 0x180d61ab2: shr r15, cl
    r15 = t43;

    // 0x180d61ab5: xor r15, r14
    r15 = t44;

    // 0x180d61ab8: imul r15, r11
    r15 = t45;

    // 0x180d61abc: xor r15, r10
    r15 = t46;

    // 0x180d61ad1: sete al
    rax = t47;

    // 0x180d61ad4: and eax, ebx
    rax = t48;

    // 0x180d61ae7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3086;

    // 0x180d61aee: mov r14, rdx
    r14 = v3827;

    // 0x180d61af1: xor r14, r10
    r14 = v3825;

    // 0x180d61af8: mov rcx, r14
    rcx = v3838;

    // 0x180d61aff: mov rbx, r14
    rbx = v3838;

    // 0x180d61b1a: mov r12, rdx
    r12 = v3827;

    // 0x180d61b1d: xor r12, r15
    r12 = v3867;

    // 0x180d61b24: mov rcx, r12
    rcx = v3889;

    // 0x180d61b2b: mov r11, r12
    r11 = v3889;

    // 0x180d61b43: imul r8, rax
    r8 = t49;

    // 0x180d61b47: mov rax, qword ptr [rbp - 0x10]
    rax = v2820;

    // 0x180d61b66: sub r10, r8
    r10 = t50;

    // 0x180d61b69: imul r10, rax
    r10 = v3972;

    // 0x180d61b90: mov r15, rdx
    r15 = v3827;

    // 0x180d61b93: xor r15, rbx
    r15 = v4020;

    // 0x180d61b9a: mov rcx, r15
    rcx = v4031;

    // 0x180d61ba1: mov r12, r15
    r12 = v4031;

    // 0x180d61bb5: mov rax, qword ptr [rbp - 0x90]
    rax = v3034;

    // 0x180d61bf0: mov rax, rdx
    rax = v3827;

    // 0x180d61bf3: mov r14, rdx
    r14 = v3827;

    // 0x180d61bf6: xor r14, rdi
    r14 = v4131;

    // 0x180d61bfd: mov rcx, r14
    rcx = v4144;

    // 0x180d61c04: mov r15, r14
    r15 = v4144;

    // 0x180d61c4d: mov rbx, rax
    rbx = v4133;

    // 0x180d61c50: xor rbx, rsi
    rbx = v4252;

    // 0x180d61c57: mov rcx, rbx
    rcx = v4263;

    // 0x180d61c5e: mov r9, rbx
    r9 = v4263;

    // 0x180d61c72: add r10, r8
    r10 = t51;

    // 0x180d61c75: mov rcx, r9
    rcx = v4303;

    // 0x180d61c78: sub rcx, r10
    rcx = t52;

    // 0x180d61c85: add r8, rcx
    r8 = t53;

    // 0x180d61c96: mov rbx, r13
    rbx = v3736;

    // 0x180d61c99: xor rbx, rsi
    rbx = t54;

    // 0x180d61c9c: imul rbx, rsi
    rbx = t55;

    // 0x180d61ca0: mov rcx, rbx
    rcx = v4353;

    // 0x180d61ca3: shr rcx, 0x3c
    rcx = t56;

    // 0x180d61ca7: mov r11, rbx
    r11 = v4353;

    // 0x180d61caa: shr r11, 0x20
    r11 = t57;

    // 0x180d61cae: shr r11, cl
    r11 = t58;

    // 0x180d61cb1: add r8, r10
    r8 = v4310;

    // 0x180d61cb4: xor r11, rbx
    r11 = t59;

    // 0x180d61cb7: imul r11, rsi
    r11 = t60;

    // 0x180d61cc5: mov rbx, r13
    rbx = v3736;

    // 0x180d61cc8: xor rbx, rsi
    rbx = t61;

    // 0x180d61ccb: imul rbx, rsi
    rbx = t62;

    // 0x180d61ccf: mov rcx, rbx
    rcx = v4412;

    // 0x180d61cd2: shr rcx, 0x3c
    rcx = t63;

    // 0x180d61cd6: mov r10, rbx
    r10 = v4412;

    // 0x180d61cd9: shr r10, 0x20
    r10 = t64;

    // 0x180d61cdd: shr r10, cl
    r10 = t65;

    // 0x180d61ce0: xor r10, rbx
    r10 = t66;

    // 0x180d61ce3: imul r10, rsi
    r10 = t67;

    // 0x180d61ce7: xor r11, r10
    r11 = t68;

    // 0x180d61cf4: xor rsi, r11
    rsi = t69;

    // 0x180d61d01: mov r14, r13
    r14 = v3736;

    // 0x180d61d04: xor r14, rbx
    r14 = t70;

    // 0x180d61d07: imul r14, rbx
    r14 = t71;

    // 0x180d61d0b: mov rcx, r14
    rcx = v4479;

    // 0x180d61d0e: shr rcx, 0x3c
    rcx = t72;

    // 0x180d61d12: mov r11, r14
    r11 = v4479;

    // 0x180d61d15: shr r11, 0x20
    r11 = t73;

    // 0x180d61d19: shr r11, cl
    r11 = t74;

    // 0x180d61d1c: xor r11, r14
    r11 = t75;

    // 0x180d61d1f: imul r11, rbx
    r11 = t76;

    // 0x180d61d23: xor r11, r10
    r11 = t77;

    // 0x180d61d30: mov r14, r13
    r14 = v3736;

    // 0x180d61d33: mov rax, r13
    rax = v3736;

    // 0x180d61d36: xor r14, rbx
    r14 = t78;

    // 0x180d61d39: imul r14, rbx
    r14 = t79;

    // 0x180d61d3d: mov rcx, r14
    rcx = v4539;

    // 0x180d61d40: shr rcx, 0x3c
    rcx = t80;

    // 0x180d61d44: mov r15, r14
    r15 = v4539;

    // 0x180d61d47: shr r15, 0x20
    r15 = t81;

    // 0x180d61d4b: shr r15, cl
    r15 = t82;

    // 0x180d61d58: xor rcx, r11
    rcx = t83;

    // 0x180d61d5b: or rcx, rsi
    rcx = t84;

    // 0x180d61d5e: xor r15, r14
    r15 = t85;

    // 0x180d61d61: imul r15, rbx
    r15 = t86;

    // 0x180d61d65: xor r15, r10
    r15 = t87;

    // 0x180d61d72: xor r11, r15
    r11 = t88;

    // 0x180d61d75: mov r13, qword ptr [rbp - 0x18]
    r13 = v2848;

    // 0x180d61d7c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x180d61d8d: sub rdi, r8
    rdi = t89;

    // 0x180d61d97: imul rdi, rdx
    rdi = v4626;

    // 0x180d61d9d: or r11, rcx
    r11 = t90;

    // 0x180d61da0: sete bl
    rbx = t91;

    // 0x180d61dad: mov r14, rax
    r14 = v4530;

    // 0x180d61db0: xor r14, r11
    r14 = t92;

    // 0x180d61db3: imul r14, r11
    r14 = t93;

    // 0x180d61db7: mov rcx, r14
    rcx = v4678;

    // 0x180d61dba: shr rcx, 0x3c
    rcx = t94;

    // 0x180d61dbe: mov rax, r14
    rax = v4678;

    // 0x180d61dc1: shr rax, 0x20
    rax = t95;

    // 0x180d61dc5: shr rax, cl
    rax = t96;

    // 0x180d61dc8: and r13d, ebx
    r13 = t97;

    // 0x180d61dcf: xor rax, r14
    rax = t98;

    // 0x180d61dd2: imul rax, r11
    rax = t99;

    // 0x180d61dd6: xor rax, r10
    rax = t100;

    // 0x180d61de7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3643;

    // 0x180d61deb: mov rcx, qword ptr [rdx + rcx]
    rcx = v4062;

    // 0x180d61def: mov r10, rax
    r10 = v4737;

    // 0x180d61df2: sub r10, r8
    r10 = t101;

    // 0x180d61df5: sub r10, rdi
    r10 = t102;

    // 0x180d61e02: mov rax, rcx
    rax = v4759;

    // 0x180d61e05: mov r14, rcx
    r14 = v4759;

    // 0x180d61e08: xor r14, rbx
    r14 = t103;

    // 0x180d61e0b: imul r14, rbx
    r14 = t104;

    // 0x180d61e0f: mov rcx, r14
    rcx = v4792;

    // 0x180d61e12: shr rcx, 0x3c
    rcx = t105;

    // 0x180d61e16: mov r11, r14
    r11 = v4792;

    // 0x180d61e19: shr r11, 0x20
    r11 = t106;

    // 0x180d61e1d: shr r11, cl
    r11 = t107;

    // 0x180d61e2a: add rdx, r10
    rdx = t108;

    // 0x180d61e2d: xor r11, r14
    r11 = t109;

    // 0x180d61e30: imul r11, rbx
    r11 = t110;

    // 0x180d61e3e: mov r14, rax
    r14 = v4781;

    // 0x180d61e41: xor r14, rbx
    r14 = t111;

    // 0x180d61e44: imul r14, rbx
    r14 = t112;

    // 0x180d61e48: mov rcx, r14
    rcx = v4853;

    // 0x180d61e4b: shr rcx, 0x3c
    rcx = t113;

    // 0x180d61e4f: mov r10, r14
    r10 = v4853;

    // 0x180d61e52: shr r10, 0x20
    r10 = t114;

    // 0x180d61e56: shr r10, cl
    r10 = t115;

    // 0x180d61e59: xor r10, r14
    r10 = t116;

    // 0x180d61e5c: imul r10, rbx
    r10 = t117;

    // 0x180d61e60: xor r11, r10
    r11 = t118;

    // 0x180d61e6d: mov r14, rax
    r14 = v4781;

    // 0x180d61e70: mov r12, rax
    r12 = v4781;

    // 0x180d61e73: xor r14, rbx
    r14 = t119;

    // 0x180d61e76: imul r14, rbx
    r14 = t120;

    // 0x180d61e7a: mov rcx, r14
    rcx = v4913;

    // 0x180d61e7d: shr rcx, 0x3c
    rcx = t121;

    // 0x180d61e81: mov r15, r14
    r15 = v4913;

    // 0x180d61e84: shr r15, 0x20
    r15 = t122;

    // 0x180d61e88: shr r15, cl
    r15 = t123;

    // 0x180d61e95: xor rcx, r11
    rcx = t124;

    // 0x180d61e98: xor r15, r14
    r15 = t125;

    // 0x180d61e9b: imul r15, rbx
    r15 = t126;

    // 0x180d61e9f: xor r15, r10
    r15 = t127;

    // 0x180d61eac: xor r14, r15
    r14 = t128;

    // 0x180d61eaf: imul rdx, r13
    rdx = t129;

    // 0x180d61ebd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3297;

    // 0x180d61ec4: lea r11, [rdi + rdx]
    r11 = t130;

    // 0x180d61ec8: add r11, r8
    r11 = t131;

    // 0x180d61ed5: sub rbx, r11
    rbx = t132;

    // 0x180d61ee7: or r14, rcx
    r14 = t133;

    // 0x180d61eea: sete r14b
    r14 = t134;

    // 0x180d61eee: and r14b, sil
    r14 = t135;

    // 0x180d61efb: mov r15, r12
    r15 = v4904;

    // 0x180d61efe: mov r13, r12
    r13 = v4904;

    // 0x180d61f05: xor r15, rax
    r15 = t136;

    // 0x180d61f08: imul r15, rax
    r15 = t137;

    // 0x180d61f0c: mov rcx, r15
    rcx = v5083;

    // 0x180d61f0f: shr rcx, 0x3c
    rcx = t138;

    // 0x180d61f13: mov r12, r15
    r12 = v5083;

    // 0x180d61f16: shr r12, 0x20
    r12 = t139;

    // 0x180d61f1a: shr r12, cl
    r12 = t140;

    // 0x180d61f1d: xor r12, r15
    r12 = t141;

    // 0x180d61f20: imul r12, rax
    r12 = t142;

    // 0x180d61f24: xor r12, r10
    r12 = t143;

    // 0x180d61f36: sete sil
    rsi = t144;

    // 0x180d61f44: mov r15, r13
    r15 = v5063;

    // 0x180d61f47: xor r15, rax
    r15 = t145;

    // 0x180d61f4a: imul r15, rax
    r15 = t146;

    // 0x180d61f4e: mov rcx, r15
    rcx = v5160;

    // 0x180d61f51: shr rcx, 0x3c
    rcx = t147;

    // 0x180d61f55: mov r12, r15
    r12 = v5160;

    // 0x180d61f58: shr r12, 0x20
    r12 = t148;

    // 0x180d61f5c: shr r12, cl
    r12 = t149;

    // 0x180d61f6c: xor r12, r15
    r12 = t150;

    // 0x180d61f6f: imul r12, rax
    r12 = t151;

    // 0x180d61f73: xor r12, r10
    r12 = t152;

    // 0x180d61f76: sub r12, r8
    r12 = t153;

    // 0x180d61f79: sub r12, rdi
    r12 = t154;

    // 0x180d61f7c: sub r12, rdx
    r12 = t155;

    // 0x180d61f7f: sub r12, rbx
    r12 = v5243;

    // 0x180d61f8c: add rax, r12
    rax = t156;

    // 0x180d61f8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x180d61f96: add r11, rdi
    r11 = t157;

    // 0x180d61f99: add r11, rbx
    r11 = v5271;

    // 0x180d61fa6: add rcx, r11
    rcx = t158;

    // 0x180d61fad: add rcx, rax
    rcx = v5289;

    // 0x180d61fbb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3658;

    // 0x180d61fbf: mov rcx, qword ptr [rcx + rax]
    rcx = v4062;

    // 0x180d61fc7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3673;

    // 0x180d61fcb: mov r11, qword ptr [rcx + rax]
    r11 = v4062;

    // 0x180d61fd9: imul rax, qword ptr [rbp - 0x90]
    rax = t159;

    // 0x180d61feb: add rcx, rax
    rcx = t160;

    // 0x180d61fee: mov rsi, rcx
    rsi = v5349;

    // 0x180d61ffb: add rax, qword ptr [rbp - 0x38]
    rax = t161;

    // 0x180d61fff: mov r12, qword ptr [rbp - 0x108]
    r12 = v3807;

    // 0x180d62006: imul rax, r12
    rax = t162;

    // 0x180d62011: sub r9, rax
    r9 = t163;

    // 0x180d6201e: add rdx, r9
    rdx = t164;

    // 0x180d62021: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4234;

    // 0x180d6202d: add rax, rdx
    rax = v5371;

    // 0x180d62037: add rax, rdi
    rax = t165;

    // 0x180d62044: sub rdi, rax
    rdi = t166;

    // 0x180d62047: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4708;

    // 0x180d6204b: mov r14, rdx
    r14 = v5458;

    // 0x180d6204e: mov rax, qword ptr [rbp - 0x68]
    rax = v4634;

    // 0x180d62052: or r14, rax
    r14 = t167;

    // 0x180d62055: imul rsi, rax
    rsi = v5357;

    // 0x180d62060: imul rdi, rax
    rdi = v5450;

    // 0x180d62075: imul rbx, r12
    rbx = t168;

    // 0x180d62083: add rsi, rbx
    rsi = t169;

    // 0x180d62086: mov r10, qword ptr [rbp - 0x118]
    r10 = v3957;

    // 0x180d6208d: imul rsi, r10
    rsi = v5509;

    // 0x180d62098: sub rbx, rsi
    rbx = t170;

    // 0x180d620a5: add rsi, rbx
    rsi = t171;

    // 0x180d620b3: sub rbx, rsi
    rbx = v5534;

    // 0x180d620c0: add rcx, rbx
    rcx = t172;

    // 0x180d620c3: imul rcx, rax
    rcx = v5577;

    // 0x180d620cb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2904;

    // 0x180d620d5: mov r13, rsi
    r13 = v5609;

    // 0x180d620d8: or rsi, rdx
    rsi = t173;

    // 0x180d620db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4109;

    // 0x180d620df: or rsi, rcx
    rsi = t174;

    // 0x180d620e2: mov rax, qword ptr [rbp - 0x20]
    rax = v4007;

    // 0x180d620e6: or rsi, rax
    rsi = t175;

    // 0x180d620ed: or rax, rcx
    rax = v5629;

    // 0x180d620fe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x180d62105: imul rsi, rdx
    rsi = t176;

    // 0x180d62109: mov r8, qword ptr [rbp - 0x50]
    r8 = v4215;

    // 0x180d6210d: or r13, r8
    r13 = v5611;

    // 0x180d62110: or r13, rax
    r13 = v5668;

    // 0x180d62113: imul r13, rdx
    r13 = v5660;

    // 0x180d62121: mov rdx, r13
    rdx = v5682;

    // 0x180d62124: imul rdx, r9
    rdx = t177;

    // 0x180d62128: add rdx, rsi
    rdx = t178;

    // 0x180d6212f: imul r13, rcx
    r13 = t179;

    // 0x180d6213d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2820;

    // 0x180d62151: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3198;

    // 0x180d62155: add r11, rcx
    r11 = t180;

    // 0x180d6215c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3073;

    // 0x180d62163: xor r9, rdx
    r9 = t181;

    // 0x180d62166: add r9, rcx
    r9 = t182;

    // 0x180d6218b: xor rsi, rdx
    rsi = t183;

    // 0x180d62198: imul r15, rsi
    r15 = t184;

    // 0x180d6219c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2995;

    // 0x180d621a0: sub rsi, rcx
    rsi = t185;

    // 0x180d621a3: mov rax, r10
    rax = v5517;

    // 0x180d621a6: imul rsi, r10
    rsi = v5826;

    // 0x180d621b4: imul r10, r12
    r10 = t186;

    // 0x180d621b8: or r12, rax
    r12 = t187;

    // 0x180d621ca: mov r8, qword ptr [rbp - 0x48]
    r8 = v4234;

    // 0x180d621ce: or rdx, r8
    rdx = v5878;

    // 0x180d621d1: or rdx, r14
    rdx = v5464;

    // 0x180d621d4: mov rax, rcx
    rax = v5824;

    // 0x180d621d7: add rax, rsi
    rax = t188;

    // 0x180d621de: sub r15, rax
    r15 = t189;

    // 0x180d621e5: add rsi, r15
    rsi = v5836;

    // 0x180d621e8: neg rsi
    rsi = t190;

    // 0x180d621eb: mov rax, rsi
    rax = v5935;

    // 0x180d621ee: imul rax, r14
    rax = t191;

    // 0x180d621f9: mov r11, r14
    r11 = v5464;

    // 0x180d621fc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5026;

    // 0x180d62203: or r11, rcx
    r11 = v5967;

    // 0x180d62206: or r11, rdi
    r11 = v5971;

    // 0x180d62209: or rdi, r14
    rdi = v5464;

    // 0x180d6220c: mov rax, r14
    rax = v5464;

    // 0x180d6220f: or r12, rcx
    r12 = v5846;

    // 0x180d62212: mov r14, rcx
    r14 = v5969;

    // 0x180d62215: or r12, rax
    r12 = t192;

    // 0x180d62218: or r12, r8
    r12 = v6003;

    // 0x180d6221b: sub rbx, qword ptr [rbp - 0x38]
    rbx = t193;

    // 0x180d62229: add rax, rbx
    rax = t194;

    // 0x180d6222c: imul rax, qword ptr [rbp - 0x18]
    rax = t195;

    // 0x180d62235: sub rbx, rax
    rbx = t196;

    // 0x180d62242: add rax, rbx
    rax = t197;

    // 0x180d6224d: sub rbx, rax
    rbx = v6050;

    // 0x180d6225a: add rax, rbx
    rax = t198;

    // 0x180d62261: mov bl, byte ptr [rbp - 1]
    rbx = t199;

    // 0x180d62264: or bl, byte ptr [rbp - 2]
    rbx = t200;

    // 0x180d62267: mov rax, qword ptr [rbp - 0x98]
    rax = v3217;

    // 0x180d6226e: imul rdx, rax
    rdx = t201;

    // 0x180d62272: sub r9, rdx
    r9 = t202;

    // 0x180d62279: sub rax, rdx
    rax = t203;

    // 0x180d6227c: sub rax, r9
    rax = v6139;

    // 0x180d6227f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5191;

    // 0x180d62291: mov rax, qword ptr [rbp - 0x28]
    rax = v4904;

    // 0x180d62295: sub rax, qword ptr [rbp - 0x58]
    rax = t204;

    // 0x180d62299: sub rax, r15
    rax = v6174;

    // 0x180d6229c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5945;

    // 0x180d622a0: sub rax, rcx
    rax = t205;

    // 0x180d622ab: sub rsi, rcx
    rsi = t206;

    // 0x180d622ae: sub rsi, rax
    rsi = v6215;

    // 0x180d622b5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3236;

    // 0x180d622bc: imul rdi, rax
    rdi = t207;

    // 0x180d622c0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5740;

    // 0x180d622c4: sub rcx, rdi
    rcx = t208;

    // 0x180d622cf: sub rax, rdi
    rax = t209;

    // 0x180d622d2: sub rax, rcx
    rax = v6266;

    // 0x180d622e0: mov rax, r8
    rax = v6155;

    // 0x180d622e3: or r11, r8
    r11 = v5978;

    // 0x180d622ee: or r8, rax
    r8 = v6308;

    // 0x180d622f1: or r12, rax
    r12 = v6010;

    // 0x180d622f4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6093;

    // 0x180d62300: mov rbx, rax
    rbx = v6297;

    // 0x180d62303: or rbx, r14
    rbx = v6001;

    // 0x180d62310: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x180d62317: imul rcx, rax
    rcx = t210;

    // 0x180d62325: imul rax, r14
    rax = t211;

    // 0x180d62329: add rcx, r13
    rcx = t212;

    // 0x180d6232c: add rax, r13
    rax = t213;

    // 0x180d6232f: imul rcx, qword ptr [rbp - 0x18]
    rcx = t214;

    // 0x180d62334: mov r14, qword ptr [rbp - 0x78]
    r14 = v5694;

    // 0x180d62338: add r14, rcx
    r14 = t215;

    // 0x180d6233b: sub rax, rcx
    rax = t216;

    // 0x180d62342: add rax, r14
    rax = v6391;

    // 0x180d62345: mov r13, qword ptr [rbp - 0x120]
    r13 = v2673;

    // 0x180d6234c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5301;

    // 0x180d62369: add rdx, rax
    rdx = t217;

    // 0x180d6236c: add rdx, r9
    rdx = v6455;

    // 0x180d6236f: add rdx, qword ptr [rbp - 0x98]
    rdx = v6463;

    // 0x180d6237a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5896;

    // 0x180d6237e: add rcx, r15
    rcx = v6490;

    // 0x180d62381: add rcx, qword ptr [rbp - 0x30]
    rcx = t218;

    // 0x180d62385: add rcx, qword ptr [rbp - 0x28]
    rcx = v6500;

    // 0x180d62389: add rsi, rcx
    rsi = v6508;

    // 0x180d62390: add rdi, rax
    rdi = t219;

    // 0x180d62393: add rdi, qword ptr [rbp - 0x20]
    rdi = v6535;

    // 0x180d62397: add rdi, qword ptr [rbp - 0xa0]
    rdi = v6543;

    // 0x180d623a5: mov r14, qword ptr [rbp - 0x68]
    r14 = v5631;

    // 0x180d623a9: or r14, qword ptr [rbp - 0x50]
    r14 = t220;

    // 0x180d623ad: or r14, rbx
    r14 = v6572;

    // 0x180d623ba: imul rax, r14
    rax = t221;

    // 0x180d623c8: add rcx, rax
    rcx = t222;

    // 0x180d623cb: imul rcx, qword ptr [rbp - 0x130]
    rcx = t223;

    // 0x180d623da: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3086;

    // 0x180d623e1: mov rax, qword ptr [rbp - 0x138]
    rax = v3021;

    // 0x180d623e8: sub rax, rsi
    rax = v6619;

    // 0x180d623eb: imul r11, rax
    r11 = t224;

    // 0x180d623ef: add r11, rsi
    r11 = v6629;

    // 0x180d62403: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3034;

    // 0x180d6240a: imul rax, rdx
    rax = t225;

    // 0x180d6240e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5471;

    // 0x180d62415: sub rax, r11
    rax = t226;

    // 0x180d62422: add rcx, rax
    rcx = t227;

    // 0x180d62425: mov r9, qword ptr [rbp - 0x18]
    r9 = v4708;

    // 0x180d62429: imul rcx, r9
    rcx = t228;

    // 0x180d6242d: add rcx, r11
    rcx = t229;

    // 0x180d62430: add rdx, rcx
    rdx = t230;

    // 0x180d62433: neg rcx
    rcx = t231;

    // 0x180d6243a: add rcx, rdx
    rcx = v6694;

    // 0x180d6244e: imul rax, r14
    rax = t232;

    // 0x180d6245c: add rcx, rax
    rcx = t233;

    // 0x180d6245f: imul rcx, qword ptr [rbp - 0x150]
    rcx = t234;

    // 0x180d6246e: mov rax, qword ptr [rbp - 0x140]
    rax = v3060;

    // 0x180d62475: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5324;

    // 0x180d62479: sub rax, rcx
    rax = t235;

    // 0x180d6247c: imul r8, rax
    r8 = v6768;

    // 0x180d62480: add r8, rcx
    r8 = t236;

    // 0x180d62494: imul rax, r14
    rax = t237;

    // 0x180d624a2: add rcx, rax
    rcx = t238;

    // 0x180d624a5: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t239;

    // 0x180d624be: imul rax, r12
    rax = t240;

    // 0x180d624cc: add rcx, rax
    rcx = t241;

    // 0x180d624e4: imul rax, r14
    rax = t242;

    // 0x180d624f2: add rcx, rax
    rcx = t243;

    // 0x180d624f5: imul rcx, qword ptr [rbp - 0x158]
    rcx = t244;

    // 0x180d62504: mov rax, qword ptr [rbp - 0x110]
    rax = v4737;

    // 0x180d6250b: sub rax, qword ptr [rbp - 0xe8]
    rax = t245;

    // 0x180d62512: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5486;

    // 0x180d62519: sub rax, rsi
    rax = t246;

    // 0x180d6251c: mov rcx, rax
    rcx = v6904;

    // 0x180d62529: add rax, rcx
    rax = t247;

    // 0x180d6252c: imul rax, r9
    rax = t248;

    // 0x180d62530: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x180d62537: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5371;

    // 0x180d6253e: add rcx, rdx
    rcx = t249;

    // 0x180d62541: add rcx, qword ptr [rbp - 0x60]
    rcx = v6932;

    // 0x180d62545: add rcx, rsi
    rcx = t250;

    // 0x180d62548: mov rsi, rcx
    rsi = v6948;

    // 0x180d62555: add rcx, rsi
    rcx = t251;

    // 0x180d62558: add rcx, rax
    rcx = t252;

    // 0x180d62576: add r10, qword ptr [rbp - 0x148]
    r10 = t253;

    // 0x180d6257d: add r10, qword ptr [rbp - 0xd8]
    r10 = t254;

    // 0x180d62584: add r10, qword ptr [rbp - 0xd0]
    r10 = v7016;

    // 0x180d6258b: add r10, qword ptr [rbp - 0x38]
    r10 = t255;

    // 0x180d6258f: add r10, qword ptr [rbp - 0x48]
    r10 = t256;

    // 0x180d62593: add r10, qword ptr [rbp - 0x80]
    r10 = v7040;

    // 0x180d62597: add r10, qword ptr [rbp - 0x10]
    r10 = v7048;

    // 0x180d625a5: add rax, r10
    rax = t257;

    // 0x180d625a8: add rax, qword ptr [rbp - 0x40]
    rax = t258;

    // 0x180d625ac: mov r12, r13
    r12 = v6419;

    // 0x180d625b6: pop rbp
    rbp = v2057;

    // 0x18123704d: mov rbp, rsp
    rbp = v7097;

    // 0x181237057: mov r13, r12
    r13 = v7082;

    // 0x18123705a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6714;

    // 0x181237066: mov rax, qword ptr [r12 + 0x178]
    rax = v6877;

    // 0x181237078: imul r8, rcx
    r8 = t259;

    // 0x181237086: mov rdx, r8
    rdx = v7138;

    // 0x181237089: and rdx, rcx
    rdx = t260;

    // 0x18123708c: lea rdi, [r8 + 0x48]
    rdi = t261;

    // 0x181237090: mov rsi, r8
    rsi = v7138;

    // 0x181237097: shr rsi, 0x22
    rsi = t262;

    // 0x18123709b: and rdi, rcx
    rdi = t263;

    // 0x1812370a2: mov r11d, esi
    r11 = t264;

    // 0x1812370a5: adc r11d, 0
    r11 = t265;

    // 0x1812370a9: shl r11, 0x22
    r11 = t266;

    // 0x1812370ad: or r11, rdi
    r11 = t267;

    // 0x1812370b7: sub rdi, r11
    rdi = t268;

    // 0x1812370be: mov r9, rdi
    r9 = v7218;

    // 0x1812370c1: mov rdi, rax
    rdi = v7134;

    // 0x1812370c4: neg rdi
    rdi = t269;

    // 0x1812370c7: and rdi, rcx
    rdi = t270;

    // 0x1812370ca: sub r8, rax
    r8 = t271;

    // 0x1812370cd: shr rax, 0x22
    rax = t272;

    // 0x1812370d1: and r8, rcx
    r8 = t273;

    // 0x1812370d7: adc esi, 0
    rsi = t274;

    // 0x1812370de: adc esi, -1
    rsi = t275;

    // 0x1812370e1: sub esi, eax
    rsi = t276;

    // 0x1812370e3: shl rsi, 0x22
    rsi = t277;

    // 0x1812370e7: or rsi, r8
    rsi = t278;

    // 0x1812370f4: mov rdi, rsi
    rdi = v7328;

    // 0x1812370f7: xor rdi, rdx
    rdi = t279;

    // 0x1812370fa: imul rdi, rdx
    rdi = t280;

    // 0x1812370fe: mov rcx, rdi
    rcx = v7346;

    // 0x181237101: shr rcx, 0x3c
    rcx = t281;

    // 0x181237105: mov rax, rdi
    rax = v7346;

    // 0x181237108: shr rax, 0x20
    rax = t282;

    // 0x18123710c: shr rax, cl
    rax = t283;

    // 0x18123710f: xor rax, rdi
    rax = t284;

    // 0x181237112: imul rax, rdx
    rax = t285;

    // 0x181237120: mov r8, rsi
    r8 = v7328;

    // 0x181237123: xor r8, rdx
    r8 = t286;

    // 0x181237126: imul r8, rdx
    r8 = t287;

    // 0x18123712a: mov rcx, r8
    rcx = v7397;

    // 0x18123712d: shr rcx, 0x3c
    rcx = t288;

    // 0x181237131: mov rdi, r8
    rdi = v7397;

    // 0x181237134: shr rdi, 0x20
    rdi = t289;

    // 0x181237138: shr rdi, cl
    rdi = t290;

    // 0x18123713b: xor rdi, r8
    rdi = t291;

    // 0x18123713e: imul rdi, rdx
    rdi = t292;

    // 0x181237142: xor rax, rdi
    rax = t293;

    // 0x18123714f: xor rdx, rax
    rdx = t294;

    // 0x18123715c: mov r8, rsi
    r8 = v7328;

    // 0x18123715f: xor r8, rax
    r8 = t295;

    // 0x181237162: imul r8, rax
    r8 = t296;

    // 0x181237166: mov rcx, r8
    rcx = v7464;

    // 0x181237169: shr rcx, 0x3c
    rcx = t297;

    // 0x18123716d: mov r10, r8
    r10 = v7464;

    // 0x181237170: shr r10, 0x20
    r10 = t298;

    // 0x181237174: shr r10, cl
    r10 = t299;

    // 0x181237177: xor r10, r8
    r10 = t300;

    // 0x18123717a: imul r10, rax
    r10 = t301;

    // 0x18123717e: xor r10, rdi
    r10 = t302;

    // 0x18123718b: xor rcx, r10
    rcx = t303;

    // 0x181237190: or rcx, rdx
    rcx = t304;

    // 0x181237193: sete al
    rax = t305;

    // 0x1812371a0: mov r8, rsi
    r8 = v7328;

    // 0x1812371a3: xor r8, rdx
    r8 = t306;

    // 0x1812371a6: imul r8, rdx
    r8 = t307;

    // 0x1812371aa: mov rcx, r8
    rcx = v7547;

    // 0x1812371ad: shr rcx, 0x3c
    rcx = t308;

    // 0x1812371b1: mov r10, r8
    r10 = v7547;

    // 0x1812371b4: shr r10, 0x20
    r10 = t309;

    // 0x1812371b8: shr r10, cl
    r10 = t310;

    // 0x1812371bb: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6989;

    // 0x1812371c3: xor r10, r8
    r10 = t311;

    // 0x1812371c6: imul r10, rdx
    r10 = t312;

    // 0x1812371ca: xor r10, rdi
    r10 = t313;

    // 0x1812371df: sete cl
    rcx = t314;

    // 0x1812371e2: and ecx, eax
    rcx = t315;

    // 0x1812371e4: imul r9, rcx
    r9 = t316;

    // 0x1812371ec: mov r12, rcx
    r12 = v7611;

    // 0x181237212: xor rsi, rax
    rsi = t317;

    // 0x181237215: imul rsi, rax
    rsi = t318;

    // 0x181237219: mov rcx, rsi
    rcx = v7674;

    // 0x18123721c: shr rcx, 0x3c
    rcx = t319;

    // 0x181237220: mov r8, rsi
    r8 = v7674;

    // 0x181237223: shr r8, 0x20
    r8 = t320;

    // 0x181237227: mov r15, qword ptr [r13 + 8]
    r15 = v6411;

    // 0x18123722b: shr r8, cl
    r8 = t321;

    // 0x18123722e: xor r8, rsi
    r8 = t322;

    // 0x181237231: mov r14, r8
    r14 = v7705;

    // 0x18123723e: mov r10, r15
    r10 = v7696;

    // 0x181237241: xor r10, r8
    r10 = t323;

    // 0x181237244: imul r10, r8
    r10 = t324;

    // 0x181237248: mov rcx, r10
    rcx = v7725;

    // 0x18123724b: shr rcx, 0x3c
    rcx = t325;

    // 0x18123724f: mov rsi, r10
    rsi = v7725;

    // 0x181237252: shr rsi, 0x20
    rsi = t326;

    // 0x181237256: shr rsi, cl
    rsi = t327;

    // 0x181237259: imul r14, rax
    r14 = t328;

    // 0x18123725d: xor r14, rdi
    r14 = t329;

    // 0x181237264: xor rsi, r10
    rsi = t330;

    // 0x181237267: imul rsi, r8
    rsi = t331;

    // 0x181237275: mov r8, r15
    r8 = v7696;

    // 0x181237278: xor r8, rdi
    r8 = t332;

    // 0x18123727b: imul r8, rdi
    r8 = t333;

    // 0x18123727f: mov rcx, r8
    rcx = v7798;

    // 0x181237282: shr rcx, 0x3c
    rcx = t334;

    // 0x181237286: mov rax, r8
    rax = v7798;

    // 0x181237289: shr rax, 0x20
    rax = t335;

    // 0x18123728d: shr rax, cl
    rax = t336;

    // 0x181237290: xor rax, r8
    rax = t337;

    // 0x181237293: imul rax, rdi
    rax = t338;

    // 0x181237297: xor rsi, rax
    rsi = t339;

    // 0x1812372a4: mov r8, r15
    r8 = v7696;

    // 0x1812372a7: xor r8, rdi
    r8 = t340;

    // 0x1812372aa: imul r8, rdi
    r8 = t341;

    // 0x1812372ae: mov rcx, r8
    rcx = v7856;

    // 0x1812372b1: shr rcx, 0x3c
    rcx = t342;

    // 0x1812372b5: mov r10, r8
    r10 = v7856;

    // 0x1812372b8: shr r10, 0x20
    r10 = t343;

    // 0x1812372bc: shr r10, cl
    r10 = t344;

    // 0x1812372c9: xor rcx, rsi
    rcx = t345;

    // 0x1812372cc: xor r10, r8
    r10 = t346;

    // 0x1812372cf: imul r10, rdi
    r10 = t347;

    // 0x1812372d3: xor r10, rax
    r10 = t348;

    // 0x1812372e0: xor rdi, r10
    rdi = t349;

    // 0x1812372e3: or rdi, rcx
    rdi = t350;

    // 0x1812372f0: mov r8, r15
    r8 = v7696;

    // 0x1812372f7: xor r8, rsi
    r8 = t351;

    // 0x1812372fa: imul r8, rsi
    r8 = t352;

    // 0x1812372fe: mov rcx, r8
    rcx = v7950;

    // 0x181237301: shr rcx, 0x3c
    rcx = t353;

    // 0x181237305: mov r10, r8
    r10 = v7950;

    // 0x181237308: shr r10, 0x20
    r10 = t354;

    // 0x18123730c: shr r10, cl
    r10 = t355;

    // 0x18123730f: xor r10, r8
    r10 = t356;

    // 0x181237312: imul r10, rsi
    r10 = t357;

    // 0x181237316: xor r10, rax
    r10 = t358;

    // 0x181237323: xor rcx, r10
    rcx = t359;

    // 0x18123732d: sub r8, r11
    r8 = t360;

    // 0x181237330: sub r8, r9
    r8 = t361;

    // 0x18123733d: mov r11, qword ptr [rbp - 0x50]
    r11 = v7121;

    // 0x181237341: imul r11, rsi
    r11 = t362;

    // 0x181237345: add r11, qword ptr [r13 + 0x38]
    r11 = t363;

    // 0x181237362: add r8, r14
    r8 = t364;

    // 0x181237365: imul r8, r12
    r8 = t365;

    // 0x181237380: sub rsi, r8
    rsi = t366;

    // 0x18123738a: or rcx, rdi
    rcx = t367;

    // 0x18123738d: sete r10b
    r10 = t368;

    // 0x18123739b: xor r15, rdi
    r15 = t369;

    // 0x18123739e: imul r15, rdi
    r15 = t370;

    // 0x1812373a2: mov rcx, r15
    rcx = v8139;

    // 0x1812373a5: shr rcx, 0x3c
    rcx = t371;

    // 0x1812373a9: mov r11, r15
    r11 = v8139;

    // 0x1812373ac: shr r11, 0x20
    r11 = t372;

    // 0x1812373b0: shr r11, cl
    r11 = t373;

    // 0x1812373b3: mov rcx, r10
    rcx = v8128;

    // 0x1812373bf: xor r11, r15
    r11 = t374;

    // 0x1812373c2: imul r11, rdi
    r11 = t375;

    // 0x1812373c6: xor r11, rax
    r11 = t376;

    // 0x1812373c9: add rsi, r8
    rsi = v8076;

    // 0x1812373cc: sub r11, rsi
    r11 = t377;

    // 0x1812373d9: add r12, r11
    r12 = t378;

    // 0x181237401: add r12, rsi
    r12 = v8206;

    // 0x181237404: mov rcx, qword ptr [r13 + 0x170]
    rcx = v6846;

    // 0x181237415: mov rdx, rcx
    rdx = v8270;

    // 0x181237418: mov r8, rcx
    r8 = v8270;

    // 0x18123741b: xor rdx, rdi
    rdx = v8272;

    // 0x181237422: mov rcx, rdx
    rcx = v8285;

    // 0x181237429: mov rsi, rdx
    rsi = v8285;

    // 0x181237436: mov r10, r8
    r10 = v8276;

    // 0x181237443: xor r10, r11
    r10 = v8323;

    // 0x18123744a: mov rcx, r10
    rcx = v8332;

    // 0x181237451: mov rdx, r10
    rdx = v8332;

    // 0x181237469: mov rdi, r8
    rdi = v8276;

    // 0x181237476: xor rdi, r10
    rdi = v8385;

    // 0x18123747d: mov rcx, rdi
    rcx = v8394;

    // 0x181237484: mov r11, rdi
    r11 = v8394;

    // 0x18123749b: mov rsi, rcx
    rsi = v8425;

    // 0x1812374bf: mov r9, rbx
    r9 = v7576;

    // 0x1812374c4: mov r14, r13
    r14 = v7119;

    // 0x1812374d1: sub r10, r12
    r10 = t379;

    // 0x1812374df: mov rcx, rsi
    rcx = v8432;

    // 0x1812374ec: mov rsi, r8
    rsi = v8276;

    // 0x1812374f9: xor rsi, rdi
    rsi = v8547;

    // 0x181237500: mov rcx, rsi
    rcx = v8556;

    // 0x181237507: mov r11, rsi
    r11 = v8556;

    // 0x181237533: mov rdi, rax
    rdi = v8637;

    // 0x181237536: mov rax, r8
    rax = v8276;

    // 0x181237543: xor rax, rsi
    rax = v8643;

    // 0x18123754a: mov rcx, rax
    rcx = v8652;

    // 0x181237551: mov r8, rax
    r8 = v8652;

    // 0x181237578: mov rax, r8
    rax = v8712;

    // 0x18123757b: sub rax, r12
    rax = t380;

    // 0x18123757e: sub rax, r10
    rax = v8732;

    // 0x181237581: mov r15, r10
    r15 = v8519;

    // 0x181237592: add r10, rax
    r10 = t381;

    // 0x1812375b0: mov r8, qword ptr [r13 + 0x138]
    r8 = v6815;

    // 0x1812375c1: mov rdi, r8
    rdi = v8802;

    // 0x1812375c4: xor rdi, rdx
    rdi = t382;

    // 0x1812375c7: imul rdi, rdx
    rdi = t383;

    // 0x1812375cb: mov rcx, rdi
    rcx = v8815;

    // 0x1812375ce: shr rcx, 0x3c
    rcx = t384;

    // 0x1812375d2: mov rsi, rdi
    rsi = v8815;

    // 0x1812375d5: shr rsi, 0x20
    rsi = t385;

    // 0x1812375d9: shr rsi, cl
    rsi = t386;

    // 0x1812375dc: xor rsi, rdi
    rsi = t387;

    // 0x1812375df: imul rsi, rdx
    rsi = t388;

    // 0x1812375ed: mov r11, r8
    r11 = v8802;

    // 0x1812375f0: xor r11, rdi
    r11 = t389;

    // 0x1812375f3: imul r11, rdi
    r11 = t390;

    // 0x1812375f7: mov rcx, r11
    rcx = v8866;

    // 0x1812375fa: shr rcx, 0x3c
    rcx = t391;

    // 0x1812375fe: mov rdx, r11
    rdx = v8866;

    // 0x181237601: shr rdx, 0x20
    rdx = t392;

    // 0x181237605: shr rdx, cl
    rdx = t393;

    // 0x181237608: xor rdx, r11
    rdx = t394;

    // 0x18123760b: imul rdx, rdi
    rdx = t395;

    // 0x18123760f: xor rdx, rsi
    rdx = t396;

    // 0x18123761c: mov r11, r8
    r11 = v8802;

    // 0x18123761f: xor r11, rdi
    r11 = t397;

    // 0x181237622: imul r11, rdi
    r11 = t398;

    // 0x181237626: mov rcx, r11
    rcx = v8924;

    // 0x181237629: shr rcx, 0x3c
    rcx = t399;

    // 0x18123762d: mov rbx, r11
    rbx = v8924;

    // 0x181237630: shr rbx, 0x20
    rbx = t400;

    // 0x181237634: shr rbx, cl
    rbx = t401;

    // 0x181237641: xor rcx, rdx
    rcx = t402;

    // 0x181237644: xor rbx, r11
    rbx = t403;

    // 0x181237647: imul rbx, rdi
    rbx = t404;

    // 0x18123764b: xor rbx, rsi
    rbx = t405;

    // 0x181237658: xor rdx, rbx
    rdx = t406;

    // 0x181237665: add rbx, r12
    rbx = v8262;

    // 0x181237672: sub r13, rbx
    r13 = t407;

    // 0x181237681: or rdx, rcx
    rdx = t408;

    // 0x181237684: sete dil
    rdi = t409;

    // 0x181237692: mov rdx, r8
    rdx = v8802;

    // 0x181237695: xor rdx, r9
    rdx = t410;

    // 0x181237698: imul rdx, r9
    rdx = t411;

    // 0x18123769c: mov rcx, rdx
    rcx = v9055;

    // 0x18123769f: shr rcx, 0x3c
    rcx = t412;

    // 0x1812376a3: mov rax, rdx
    rax = v9055;

    // 0x1812376a6: shr rax, 0x20
    rax = t413;

    // 0x1812376aa: shr rax, cl
    rax = t414;

    // 0x1812376ad: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7209;

    // 0x1812376b1: mov r11, qword ptr [rbp - 0x18]
    r11 = v7618;

    // 0x1812376b5: add rcx, r11
    rcx = t415;

    // 0x1812376b8: mov r11, r14
    r11 = v8494;

    // 0x1812376bb: mov r14, qword ptr [r14]
    r14 = v6421;

    // 0x1812376c5: mov r15, qword ptr [r11 + 0x50]
    r15 = v2234;

    // 0x1812376d0: mov r15, qword ptr [r11 + 0x78]
    r15 = v6516;

    // 0x1812376d8: mov r15, qword ptr [r11 + 0x80]
    r15 = v6551;

    // 0x1812376e6: mov r15, qword ptr [r11 + 0xa0]
    r15 = v6602;

    // 0x1812376f4: mov r15, qword ptr [r11 + 0x120]
    r15 = v6780;

    // 0x1812376ff: mov r15, qword ptr [r11 + 0x198]
    r15 = v6968;

    // 0x181237714: mov r15, qword ptr [rbp - 0x20]
    r15 = v8051;

    // 0x18123771c: xor rax, rdx
    rax = t416;

    // 0x18123771f: imul rax, r9
    rax = t417;

    // 0x181237727: xor rax, rsi
    rax = t418;

    // 0x18123773a: sete r15b
    r15 = t419;

    // 0x18123774f: xor r8, rax
    r8 = t420;

    // 0x181237752: imul r8, rax
    r8 = t421;

    // 0x181237756: mov rcx, r8
    rcx = v9271;

    // 0x181237759: shr rcx, 0x3c
    rcx = t422;

    // 0x18123775d: mov rdi, r8
    rdi = v9271;

    // 0x181237760: shr rdi, 0x20
    rdi = t423;

    // 0x181237764: shr rdi, cl
    rdi = t424;

    // 0x181237767: xor rdi, r8
    rdi = t425;

    // 0x18123776a: imul rdi, rax
    rdi = t426;

    // 0x18123776e: xor rdi, rsi
    rdi = t427;

    // 0x181237771: sub rdi, r12
    rdi = t428;

    // 0x181237774: sub rdi, qword ptr [rbp - 0x60]
    rdi = v9318;

    // 0x181237778: sub rdi, r10
    rdi = v9326;

    // 0x18123777b: sub rdi, r13
    rdi = v9334;

    // 0x181237788: add rax, rdi
    rax = t429;

    // 0x18123778b: add rbx, r14
    rbx = t430;

    // 0x18123778e: add rbx, r13
    rbx = v9360;

    // 0x18123779b: add rcx, rbx
    rcx = t431;

    // 0x1812377a2: add rcx, rax
    rcx = v9378;

    // 0x1812377a5: mov r8, rcx
    r8 = v9390;

    // 0x1812377ac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8619;

    // 0x1812377b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7696;

    // 0x1812377bb: sub rsi, rax
    rsi = v9422;

    // 0x1812377be: mov r10, r15
    r10 = v9255;

    // 0x1812377c1: mov r9, qword ptr [rbp - 0x30]
    r9 = v9018;

    // 0x1812377c5: or r10, r9
    r10 = v9434;

    // 0x1812377c8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8485;

    // 0x1812377d0: mov bl, byte ptr [rbp - 2]
    rbx = t432;

    // 0x1812377e3: or rcx, r10
    rcx = v9481;

    // 0x1812377e6: imul rcx, rsi
    rcx = v9424;

    // 0x1812377ea: add rcx, rax
    rcx = v9490;

    // 0x1812377f4: or r9, qword ptr [rbp - 0x40]
    r9 = v8506;

    // 0x1812377f8: or r9, r15
    r9 = v9255;

    // 0x1812377fb: mov rax, qword ptr [rbp - 0x10]
    rax = v9124;

    // 0x1812377ff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9163;

    // 0x181237803: sub rax, rdx
    rax = t433;

    // 0x18123780a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7611;

    // 0x181237811: mov rsi, rcx
    rsi = v9561;

    // 0x181237814: imul rsi, rax
    rsi = t434;

    // 0x181237825: sub rax, rdx
    rax = t435;

    // 0x181237828: sub rax, rsi
    rax = t436;

    // 0x181237835: add r8, rax
    r8 = t437;

    // 0x181237842: imul r14, rcx
    r14 = t438;

    // 0x181237850: lea rax, [r14 + rbx]
    rax = t439;

    // 0x181237854: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8082;

    // 0x181237863: sub r14, rax
    r14 = v9606;

    // 0x181237870: add r15, r14
    r15 = t440;

    // 0x181237873: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8170;

    // 0x18123787e: or r13, rdi
    r13 = v9614;

    // 0x181237881: mov rax, r9
    rax = v9531;

    // 0x181237884: or rax, r13
    rax = v9655;

    // 0x181237887: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8683;

    // 0x18123788e: or rax, r9
    rax = v9671;

    // 0x181237891: mov rdx, rax
    rdx = v9673;

    // 0x18123789c: or r13, rcx
    r13 = v9561;

    // 0x1812378a9: imul rax, rcx
    rax = t441;

    // 0x1812378ad: or rcx, rdx
    rcx = v9561;

    // 0x1812378b0: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t442;

    // 0x1812378b8: add rcx, qword ptr [rbp - 0x58]
    rcx = t443;

    // 0x1812378c0: add r8, rsi
    r8 = v9565;

    // 0x1812378c3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9111;

    // 0x1812378ca: add rax, rsi
    rax = t444;

    // 0x1812378cd: sub rsi, qword ptr [rbp - 0x48]
    rsi = t445;

    // 0x1812378db: add rdx, rsi
    rdx = t446;

    // 0x1812378e2: add rsi, qword ptr [rbp - 0xc0]
    rsi = t447;

    // 0x1812378e9: sub rsi, rdx
    rsi = v9780;

    // 0x1812378f6: add r12, rsi
    r12 = t448;

    // 0x1812378fd: sub r14, r15
    r14 = v9631;

    // 0x18123790a: add rsi, r14
    rsi = t449;

    // 0x18123790d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8506;

    // 0x181237915: sub r14, rsi
    r14 = v9810;

    // 0x181237918: add rbx, r14
    rbx = t450;

    // 0x18123791f: mov rdi, r9
    rdi = v9671;

    // 0x181237922: or rdi, rcx
    rdi = v9828;

    // 0x181237925: mov r9, qword ptr [rbp - 0x18]
    r9 = v9163;

    // 0x181237929: add r9, r8
    r9 = t451;

    // 0x18123792c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9542;

    // 0x181237930: sub rcx, r8
    rcx = t452;

    // 0x181237933: neg r8
    r8 = t453;

    // 0x18123793a: add r9, r8
    r9 = v9865;

    // 0x18123793d: sub rcx, r8
    rcx = v9875;

    // 0x181237944: add rcx, r9
    rcx = v9895;

    // 0x181237966: xor r9, qword ptr [rbp - 0x98]
    r9 = t454;

    // 0x18123796d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9150;

    // 0x181237974: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9137;

    // 0x18123797b: sub r8, rcx
    r8 = t455;

    // 0x18123797e: imul r13, r8
    r13 = t456;

    // 0x181237982: sub r9, rcx
    r9 = t457;

    // 0x181237985: sub r9, r13
    r9 = t458;

    // 0x18123798c: sub r8, r13
    r8 = t459;

    // 0x18123798f: lea rdi, [rcx + r13]
    rdi = t460;

    // 0x181237993: add rdi, r9
    rdi = v10004;

    // 0x181237996: sub r8, r9
    r8 = v9996;

    // 0x18123799d: add r8, rdi
    r8 = v10006;

    // 0x1812379a7: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9176;

    // 0x1812379ae: sub rdi, rcx
    rdi = t461;

    // 0x1812379b5: add rdi, rcx
    rdi = v9960;

    // 0x1812379cc: imul rdi, qword ptr [rbp - 0x50]
    rdi = t462;

    // 0x1812379d6: add rdi, qword ptr [rbp - 0x58]
    rdi = v7138;

    // 0x1812379e1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7758;

    // 0x1812379e5: add rdi, qword ptr [rbp - 0x88]
    rdi = t463;

    // 0x1812379ec: add rdi, rdx
    rdi = v10116;

    // 0x1812379f9: add rcx, rdi
    rcx = t464;

    // 0x1812379fc: add rcx, r12
    rcx = v10134;

    // 0x181237a06: sub r14, rbx
    r14 = v9834;

    // 0x181237a13: add rcx, r14
    rcx = t465;

    // 0x181237a1a: add rax, qword ptr [rbp - 0x28]
    rax = v9750;

    // 0x181237a1e: add rax, r15
    rax = v10183;

    // 0x181237a21: add rax, rsi
    rax = v10191;

    // 0x181237a24: add rax, rbx
    rax = v10199;

    // 0x181237a27: add rax, rcx
    rax = v10207;

    // 0x181237a34: add rcx, rax
    rcx = t466;

    // 0x181237a37: add rcx, qword ptr [rbp - 0x20]
    rcx = t467;

    // 0x181237a3b: mov r12, r11
    r12 = v9096;

    // 0x181237a45: pop rbp
    rbp = v7092;

    // 0x1803faa2f: mov rsp, r12
    rsp = v10241;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9494;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9721;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9915;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10026;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10059;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6633;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10095;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6749;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6780;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6815;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6846;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6877;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800362d1: mov r13, rdx
    r13 = v10285;

    // 0x1800362d4: mov rsi, rcx
    rsi = v10283;

    // 0x1800362e1: imul rdx, rax
    rdx = t468;

    // 0x1800362e5: mov r14, rdx
    r14 = v10457;

    // 0x1800362e8: shr r14, 0x20
    r14 = t469;

    // 0x1800362ec: mov rcx, rdx
    rcx = v10457;

    // 0x1800362ef: shr rcx, 0x3c
    rcx = t470;

    // 0x1800362f3: shr r14, cl
    r14 = t471;

    // 0x1800362f6: mov rbp, r8
    rbp = v10275;

    // 0x1800362f9: xor r14, rdx
    r14 = t472;

    // 0x1800362fc: imul r14, rax
    r14 = t473;

    // 0x180036300: xor r14, r13
    r14 = t474;

    // 0x180036303: mov rbx, qword ptr [rsi + 8]
    rbx = 0x0;

    // 0x180036387: mov r15, rbx
    r15 = v10506;

    // 0x18003638a: sub r15, qword ptr [rsi]
    r15 = v10517;

    // 0x180036397: imul rax, r14
    rax = t475;

    // 0x1800363a5: xor r8, rax
    r8 = t476;

    // 0x1800363a8: mov rax, r15
    rax = v10519;

    // 0x1800363ad: idiv r8
    rax = t477;
    rdx = t478;

    // 0x1800363ba: imul rdx, r14
    rdx = t479;

    // 0x1800363c8: xor rcx, rdx
    rcx = t480;

    // 0x1800363cb: mov rdi, rax
    rdi = v10547;

    // 0x1800363ce: shr rdi, cl
    rdi = t481;

    // 0x1800363d1: lea r9, [rax + rcx]
    r9 = t482;

    // 0x1800363df: imul rcx, r14
    rcx = t483;

    // 0x1800363ed: xor rdx, rcx
    rdx = t484;

    // 0x1800363f0: mov rcx, rdx
    rcx = v10584;

    // 0x1800363f3: sub rcx, rdi
    rcx = t485;

    // 0x1800363f6: add rdi, rax
    rdi = t486;

    // 0x180036401: cmovbe rdi, r9
    rdi = t487;

    // 0x180036408: cmova rdi, rdx
    rdi = t488;

    // 0x18003640c: movabs r12, 0xa6f6c877f95ddd03
    r12 = 0xa6f6c877f95ddd03;

    // 0x180036420: imul rax, r14
    rax = t489;

    // 0x18003642e: xor rcx, r13
    rcx = t490;

    // 0x180036431: xor rcx, rax
    rcx = t491;

    // 0x18003643e: imul rax, r14
    rax = t492;

    // 0x180036449: sub r9, rax
    r9 = t493;

    // 0x18003644c: imul r8, rdi
    r8 = t494;

    // 0x180036450: mov rdx, r8
    rdx = v10680;

    // 0x180036453: call r9
    rsp = 0x7fff001fef28;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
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
    *(uint8_t*)0x7fff001fee7f = t502;
    *(uint8_t*)0x7fff001fee7e = t503;
    *(uint8_t*)0x7fff001fee7d = t504;
    *(uint8_t*)0x7fff001fee7c = t505;
    *(uint8_t*)0x7fff001fee7b = t506;
    *(uint8_t*)0x7fff001fee7a = t507;
    *(uint8_t*)0x7fff001fee79 = t508;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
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
    *(uint8_t*)0x7fff001feebf = t516;
    *(uint8_t*)0x7fff001feebe = t517;
    *(uint8_t*)0x7fff001feebd = t518;
    *(uint8_t*)0x7fff001feebc = t519;
    *(uint8_t*)0x7fff001feebb = t520;
    *(uint8_t*)0x7fff001feeba = t521;
    *(uint8_t*)0x7fff001feeb9 = t522;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t523;
    *(uint8_t*)0x7fff001feec6 = t524;
    *(uint8_t*)0x7fff001feec5 = t525;
    *(uint8_t*)0x7fff001feec4 = t526;
    *(uint8_t*)0x7fff001feec3 = t527;
    *(uint8_t*)0x7fff001feec2 = t528;
    *(uint8_t*)0x7fff001feec1 = t529;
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
    *(uint8_t*)0x7fff001feee7 = t530;
    *(uint8_t*)0x7fff001feee6 = t531;
    *(uint8_t*)0x7fff001feee5 = t532;
    *(uint8_t*)0x7fff001feee4 = t533;
    *(uint8_t*)0x7fff001feee3 = t534;
    *(uint8_t*)0x7fff001feee2 = t535;
    *(uint8_t*)0x7fff001feee1 = t536;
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
    *(uint8_t*)0x7fff001feeff = t537;
    *(uint8_t*)0x7fff001feefe = t538;
    *(uint8_t*)0x7fff001feefd = t539;
    *(uint8_t*)0x7fff001feefc = t540;
    *(uint8_t*)0x7fff001feefb = t541;
    *(uint8_t*)0x7fff001feefa = t542;
    *(uint8_t*)0x7fff001feef9 = t543;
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
    *(uint8_t*)0x7fff001fef0f = t544;
    *(uint8_t*)0x7fff001fef0e = t545;
    *(uint8_t*)0x7fff001fef0d = t546;
    *(uint8_t*)0x7fff001fef0c = t547;
    *(uint8_t*)0x7fff001fef0b = t548;
    *(uint8_t*)0x7fff001fef0a = t549;
    *(uint8_t*)0x7fff001fef09 = t550;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t551;
    *(uint8_t*)0x7fff001fef36 = t552;
    *(uint8_t*)0x7fff001fef35 = t553;
    *(uint8_t*)0x7fff001fef34 = t554;
    *(uint8_t*)0x7fff001fef33 = t555;
    *(uint8_t*)0x7fff001fef32 = t556;
    *(uint8_t*)0x7fff001fef31 = t557;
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
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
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
    *(uint8_t*)0x7fff001fef7f = t565;
    *(uint8_t*)0x7fff001fef7e = t566;
    *(uint8_t*)0x7fff001fef7d = t567;
    *(uint8_t*)0x7fff001fef7c = t568;
    *(uint8_t*)0x7fff001fef7b = t569;
    *(uint8_t*)0x7fff001fef7a = t570;
    *(uint8_t*)0x7fff001fef79 = t571;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t572;
    *(uint8_t*)0x7fff001fefbe = t573;
    *(uint8_t*)0x7fff001fefbd = t574;
    *(uint8_t*)0x7fff001fefbc = t575;
    *(uint8_t*)0x7fff001fefbb = t576;
    *(uint8_t*)0x7fff001fefba = t577;
    *(uint8_t*)0x7fff001fefb9 = t578;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803faa5b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180221a65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180221a76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d61731: push rbp
    *(uint8_t*)0x7fff001fee37 = t572;
    *(uint8_t*)0x7fff001fee36 = t573;
    *(uint8_t*)0x7fff001fee35 = t574;
    *(uint8_t*)0x7fff001fee34 = t575;
    *(uint8_t*)0x7fff001fee33 = t576;
    *(uint8_t*)0x7fff001fee32 = t577;
    *(uint8_t*)0x7fff001fee31 = t578;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d61740: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180d6174c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t579;
    *(uint8_t*)0x7fff001fedae = t580;
    *(uint8_t*)0x7fff001fedad = t581;
    *(uint8_t*)0x7fff001fedac = t582;
    *(uint8_t*)0x7fff001fedab = t583;
    *(uint8_t*)0x7fff001fedaa = t584;
    *(uint8_t*)0x7fff001feda9 = t585;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180d6177c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1216f2fc3d7c3b24;

    // 0x180d61783: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x180d61793: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x28e298ed974a0356;

    // 0x180d61799: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180d617a9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x28e298ed974a0355;

    // 0x180d617b0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x180d617f0: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v2982;

    // 0x180d617fc: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t586;
    *(uint8_t*)0x7fff001fedde = t587;
    *(uint8_t*)0x7fff001feddd = t588;
    *(uint8_t*)0x7fff001feddc = t589;
    *(uint8_t*)0x7fff001feddb = t590;
    *(uint8_t*)0x7fff001fedda = t591;
    *(uint8_t*)0x7fff001fedd9 = t592;
    *(uint64_t*)0x7fff001fedd8 = v2995;

    // 0x180d61808: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t593;
    *(uint8_t*)0x7fff001fed06 = t594;
    *(uint8_t*)0x7fff001fed05 = t595;
    *(uint8_t*)0x7fff001fed04 = t596;
    *(uint8_t*)0x7fff001fed03 = t597;
    *(uint8_t*)0x7fff001fed02 = t598;
    *(uint8_t*)0x7fff001fed01 = t599;
    *(uint64_t*)0x7fff001fed00 = v3008;

    // 0x180d61817: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t600;
    *(uint8_t*)0x7fff001fecfe = t601;
    *(uint8_t*)0x7fff001fecfd = t602;
    *(uint8_t*)0x7fff001fecfc = t603;
    *(uint8_t*)0x7fff001fecfb = t604;
    *(uint8_t*)0x7fff001fecfa = t605;
    *(uint8_t*)0x7fff001fecf9 = t606;
    *(uint64_t*)0x7fff001fecf8 = v3021;

    // 0x180d61826: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t607;
    *(uint8_t*)0x7fff001feda6 = t608;
    *(uint8_t*)0x7fff001feda5 = t609;
    *(uint8_t*)0x7fff001feda4 = t610;
    *(uint8_t*)0x7fff001feda3 = t611;
    *(uint8_t*)0x7fff001feda2 = t612;
    *(uint8_t*)0x7fff001feda1 = t613;
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x180d61835: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3047;

    // 0x180d61844: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t614;
    *(uint8_t*)0x7fff001fecf6 = t615;
    *(uint8_t*)0x7fff001fecf5 = t616;
    *(uint8_t*)0x7fff001fecf4 = t617;
    *(uint8_t*)0x7fff001fecf3 = t618;
    *(uint8_t*)0x7fff001fecf2 = t619;
    *(uint8_t*)0x7fff001fecf1 = t620;
    *(uint64_t*)0x7fff001fecf0 = v3060;

    // 0x180d61853: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t621;
    *(uint8_t*)0x7fff001fed7e = t622;
    *(uint8_t*)0x7fff001fed7d = t623;
    *(uint8_t*)0x7fff001fed7c = t624;
    *(uint8_t*)0x7fff001fed7b = t625;
    *(uint8_t*)0x7fff001fed7a = t626;
    *(uint8_t*)0x7fff001fed79 = t627;
    *(uint64_t*)0x7fff001fed78 = v3073;

    // 0x180d61862: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3086;

    // 0x180d61871: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t628;
    *(uint8_t*)0x7fff001fecde = t629;
    *(uint8_t*)0x7fff001fecdd = t630;
    *(uint8_t*)0x7fff001fecdc = t631;
    *(uint8_t*)0x7fff001fecdb = t632;
    *(uint8_t*)0x7fff001fecda = t633;
    *(uint8_t*)0x7fff001fecd9 = t634;
    *(uint64_t*)0x7fff001fecd8 = v3099;

    // 0x180d6188f: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001fed77 = t614;
    *(uint8_t*)0x7fff001fed76 = t615;
    *(uint8_t*)0x7fff001fed75 = t616;
    *(uint8_t*)0x7fff001fed74 = t617;
    *(uint8_t*)0x7fff001fed73 = t618;
    *(uint8_t*)0x7fff001fed72 = t619;
    *(uint8_t*)0x7fff001fed71 = t620;
    *(uint64_t*)0x7fff001fed70 = v3060;

    // 0x180d618c7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x5e;
    *(uint8_t*)0x7fff001fed0e = 0xbe;
    *(uint8_t*)0x7fff001fed0d = 0x59;
    *(uint8_t*)0x7fff001fed0c = 0xea;
    *(uint8_t*)0x7fff001fed0b = 0x61;
    *(uint8_t*)0x7fff001fed0a = 0xfa;
    *(uint8_t*)0x7fff001fed09 = 0x3e;
    *(uint64_t*)0x7fff001fed08 = v3178;

    // 0x180d618db: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3198;

    // 0x180d618e2: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t635;
    *(uint8_t*)0x7fff001fed9e = t636;
    *(uint8_t*)0x7fff001fed9d = t637;
    *(uint8_t*)0x7fff001fed9c = t638;
    *(uint8_t*)0x7fff001fed9b = t639;
    *(uint8_t*)0x7fff001fed9a = t640;
    *(uint8_t*)0x7fff001fed99 = t641;
    *(uint64_t*)0x7fff001fed98 = v3217;

    // 0x180d618ec: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t642;
    *(uint8_t*)0x7fff001fed96 = t643;
    *(uint8_t*)0x7fff001fed95 = t644;
    *(uint8_t*)0x7fff001fed94 = t645;
    *(uint8_t*)0x7fff001fed93 = t646;
    *(uint8_t*)0x7fff001fed92 = t647;
    *(uint8_t*)0x7fff001fed91 = t648;
    *(uint64_t*)0x7fff001fed90 = v3236;

    // 0x180d618fd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9e702849e8930f1;

    // 0x180d61910: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf9e702849e8930f2;

    // 0x180d61913: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x180d61a55: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3297;

    // 0x180d61a5d: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3643;

    // 0x180d61a65: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3658;

    // 0x180d61a6d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x180d61a74: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t649;
    *(uint8_t*)0x7fff001fedfe = t650;
    *(uint8_t*)0x7fff001fedfd = t651;
    *(uint8_t*)0x7fff001fedfc = t652;
    *(uint8_t*)0x7fff001fedfb = t653;
    *(uint8_t*)0x7fff001fedfa = t654;
    *(uint8_t*)0x7fff001fedf9 = t655;
    *(uint64_t*)0x7fff001fedf8 = v3688;

    // 0x180d61ac9: cmp r15, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x180d61ad4: and eax, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x180d61ad6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t658;
    *(uint8_t*)0x7fff001fed2e = t659;
    *(uint8_t*)0x7fff001fed2d = t660;
    *(uint8_t*)0x7fff001fed2c = t661;
    *(uint8_t*)0x7fff001fed2b = t662;
    *(uint8_t*)0x7fff001fed2a = t663;
    *(uint8_t*)0x7fff001fed29 = t664;
    *(uint64_t*)0x7fff001fed28 = v3807;

    // 0x180d61b13: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180d61b55: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3957;

    // 0x180d61b82: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4007;

    // 0x180d61bbc: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed77 = t665;
    *(uint8_t*)0x7fff001fed76 = t666;
    *(uint8_t*)0x7fff001fed75 = t667;
    *(uint8_t*)0x7fff001fed74 = t668;
    *(uint8_t*)0x7fff001fed73 = t669;
    *(uint8_t*)0x7fff001fed72 = t670;
    *(uint8_t*)0x7fff001fed71 = t671;
    *(uint64_t*)0x7fff001fed70 = v4062;

    // 0x180d61bdc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4109;

    // 0x180d61c27: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1a743c5579a34b07;

    // 0x180d61c2d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4215;

    // 0x180d61c3f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4234;

    // 0x180d61d93: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4634;

    // 0x180d61dc8: and r13d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x180d61dcb: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t673;
    *(uint8_t*)0x7fff001fee1e = t674;
    *(uint8_t*)0x7fff001fee1d = t675;
    *(uint8_t*)0x7fff001fee1c = t676;
    *(uint8_t*)0x7fff001fee1b = t677;
    *(uint8_t*)0x7fff001fee1a = t678;
    *(uint8_t*)0x7fff001fee19 = t679;
    *(uint64_t*)0x7fff001fee18 = v4708;

    // 0x180d61dd9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t680;
    *(uint8_t*)0x7fff001fed26 = t681;
    *(uint8_t*)0x7fff001fed25 = t682;
    *(uint8_t*)0x7fff001fed24 = t683;
    *(uint8_t*)0x7fff001fed23 = t684;
    *(uint8_t*)0x7fff001fed22 = t685;
    *(uint8_t*)0x7fff001fed21 = t686;
    *(uint64_t*)0x7fff001fed20 = v4737;

    // 0x180d61edc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5026;

    // 0x180d61f01: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t687;
    *(uint8_t*)0x7fff001fee0e = t688;
    *(uint8_t*)0x7fff001fee0d = t689;
    *(uint8_t*)0x7fff001fee0c = t690;
    *(uint8_t*)0x7fff001fee0b = t691;
    *(uint8_t*)0x7fff001fee0a = t692;
    *(uint8_t*)0x7fff001fee09 = t693;
    *(uint64_t*)0x7fff001fee08 = v4904;

    // 0x180d61f33: cmp r12, rax
    *(bytes<0>*)<sym> = t694;

    // 0x180d61f65: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5191;

    // 0x180d61fb0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t695;
    *(uint8_t*)0x7fff001fedf6 = t696;
    *(uint8_t*)0x7fff001fedf5 = t697;
    *(uint8_t*)0x7fff001fedf4 = t698;
    *(uint8_t*)0x7fff001fedf3 = t699;
    *(uint8_t*)0x7fff001fedf2 = t700;
    *(uint8_t*)0x7fff001fedf1 = t701;
    *(uint64_t*)0x7fff001fedf0 = v5301;

    // 0x180d61fc3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t702;
    *(uint8_t*)0x7fff001fedc6 = t703;
    *(uint8_t*)0x7fff001fedc5 = t704;
    *(uint8_t*)0x7fff001fedc4 = t705;
    *(uint8_t*)0x7fff001fedc3 = t706;
    *(uint8_t*)0x7fff001fedc2 = t707;
    *(uint8_t*)0x7fff001fedc1 = t708;
    *(uint64_t*)0x7fff001fedc0 = v5324;

    // 0x180d6200a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t709;
    *(uint8_t*)0x7fff001fed46 = t710;
    *(uint8_t*)0x7fff001fed45 = t711;
    *(uint8_t*)0x7fff001fed44 = t712;
    *(uint8_t*)0x7fff001fed43 = t713;
    *(uint8_t*)0x7fff001fed42 = t714;
    *(uint8_t*)0x7fff001fed41 = t715;
    *(uint64_t*)0x7fff001fed40 = v5371;

    // 0x180d62029: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5406;

    // 0x180d62030: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t716;
    *(uint8_t*)0x7fff001fed4e = t717;
    *(uint8_t*)0x7fff001fed4d = t718;
    *(uint8_t*)0x7fff001fed4c = t719;
    *(uint8_t*)0x7fff001fed4b = t720;
    *(uint8_t*)0x7fff001fed4a = t721;
    *(uint8_t*)0x7fff001fed49 = t722;
    *(uint64_t*)0x7fff001fed48 = v5421;

    // 0x180d62059: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t723;
    *(uint8_t*)0x7fff001fed6e = t724;
    *(uint8_t*)0x7fff001fed6d = t725;
    *(uint8_t*)0x7fff001fed6c = t726;
    *(uint8_t*)0x7fff001fed6b = t727;
    *(uint8_t*)0x7fff001fed6a = t728;
    *(uint8_t*)0x7fff001fed69 = t729;
    *(uint64_t*)0x7fff001fed68 = v5471;

    // 0x180d62064: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t730;
    *(uint8_t*)0x7fff001fed56 = t731;
    *(uint8_t*)0x7fff001fed55 = t732;
    *(uint8_t*)0x7fff001fed54 = t733;
    *(uint8_t*)0x7fff001fed53 = t734;
    *(uint8_t*)0x7fff001fed52 = t735;
    *(uint8_t*)0x7fff001fed51 = t736;
    *(uint64_t*)0x7fff001fed50 = v5486;

    // 0x180d62091: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t737;
    *(uint8_t*)0x7fff001fed5e = t738;
    *(uint8_t*)0x7fff001fed5d = t739;
    *(uint8_t*)0x7fff001fed5c = t740;
    *(uint8_t*)0x7fff001fed5b = t741;
    *(uint8_t*)0x7fff001fed5a = t742;
    *(uint8_t*)0x7fff001fed59 = t743;
    *(uint64_t*)0x7fff001fed58 = v5519;

    // 0x180d620ac: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5552;

    // 0x180d620c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t744;
    *(uint8_t*)0x7fff001fedfe = t745;
    *(uint8_t*)0x7fff001fedfd = t746;
    *(uint8_t*)0x7fff001fedfc = t747;
    *(uint8_t*)0x7fff001fedfb = t748;
    *(uint8_t*)0x7fff001fedfa = t749;
    *(uint8_t*)0x7fff001fedf9 = t750;
    *(uint64_t*)0x7fff001fedf8 = v5585;

    // 0x180d620e9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t751;
    *(uint8_t*)0x7fff001fedce = t752;
    *(uint8_t*)0x7fff001fedcd = t753;
    *(uint8_t*)0x7fff001fedcc = t754;
    *(uint8_t*)0x7fff001fedcb = t755;
    *(uint8_t*)0x7fff001fedca = t756;
    *(uint8_t*)0x7fff001fedc9 = t757;
    *(uint64_t*)0x7fff001fedc8 = v5631;

    // 0x180d6212b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t758;
    *(uint8_t*)0x7fff001fedbe = t759;
    *(uint8_t*)0x7fff001fedbd = t760;
    *(uint8_t*)0x7fff001fedbc = t761;
    *(uint8_t*)0x7fff001fedbb = t762;
    *(uint8_t*)0x7fff001fedba = t763;
    *(uint8_t*)0x7fff001fedb9 = t764;
    *(uint64_t*)0x7fff001fedb8 = v5694;

    // 0x180d62158: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t765;
    *(uint8_t*)0x7fff001fee16 = t766;
    *(uint8_t*)0x7fff001fee15 = t767;
    *(uint8_t*)0x7fff001fee14 = t768;
    *(uint8_t*)0x7fff001fee13 = t769;
    *(uint8_t*)0x7fff001fee12 = t770;
    *(uint8_t*)0x7fff001fee11 = t771;
    *(uint64_t*)0x7fff001fee10 = v5740;

    // 0x180d621da: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t772;
    *(uint8_t*)0x7fff001fedde = t773;
    *(uint8_t*)0x7fff001feddd = t774;
    *(uint8_t*)0x7fff001feddc = t775;
    *(uint8_t*)0x7fff001feddb = t776;
    *(uint8_t*)0x7fff001fedda = t777;
    *(uint8_t*)0x7fff001fedd9 = t778;
    *(uint64_t*)0x7fff001fedd8 = v5896;

    // 0x180d621f2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t779;
    *(uint8_t*)0x7fff001fee06 = t780;
    *(uint8_t*)0x7fff001fee05 = t781;
    *(uint8_t*)0x7fff001fee04 = t782;
    *(uint8_t*)0x7fff001fee03 = t783;
    *(uint8_t*)0x7fff001fee02 = t784;
    *(uint8_t*)0x7fff001fee01 = t785;
    *(uint64_t*)0x7fff001fee00 = v5945;

    // 0x180d62231: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t786;
    *(uint8_t*)0x7fff001fedee = t787;
    *(uint8_t*)0x7fff001feded = t788;
    *(uint8_t*)0x7fff001fedec = t789;
    *(uint8_t*)0x7fff001fedeb = t790;
    *(uint8_t*)0x7fff001fedea = t791;
    *(uint8_t*)0x7fff001fede9 = t792;
    *(uint64_t*)0x7fff001fede8 = v6035;

    // 0x180d62249: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6068;

    // 0x180d6225d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t793;
    *(uint8_t*)0x7fff001fee26 = t794;
    *(uint8_t*)0x7fff001fee25 = t795;
    *(uint8_t*)0x7fff001fee24 = t796;
    *(uint8_t*)0x7fff001fee23 = t797;
    *(uint8_t*)0x7fff001fee22 = t798;
    *(uint8_t*)0x7fff001fee21 = t799;
    *(uint64_t*)0x7fff001fee20 = v6093;

    // 0x180d6228a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6157;

    // 0x180d622a7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6200;

    // 0x180d622cb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6251;

    // 0x180d622d9: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6282;

    // 0x180d622fc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6331;

    // 0x180d62350: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t800;
    *(uint8_t*)0x7fff001fee46 = t801;
    *(uint8_t*)0x7fff001fee45 = t802;
    *(uint8_t*)0x7fff001fee44 = t803;
    *(uint8_t*)0x7fff001fee43 = t804;
    *(uint8_t*)0x7fff001fee42 = t805;
    *(uint8_t*)0x7fff001fee41 = t806;
    *(uint64_t*)0x7fff001fee40 = v6421;

    // 0x180d62354: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t807;
    *(uint8_t*)0x7fff001fee4e = t808;
    *(uint8_t*)0x7fff001fee4d = t809;
    *(uint8_t*)0x7fff001fee4c = t810;
    *(uint8_t*)0x7fff001fee4b = t811;
    *(uint8_t*)0x7fff001fee4a = t812;
    *(uint8_t*)0x7fff001fee49 = t813;
    *(uint64_t*)0x7fff001fee48 = v6411;

    // 0x180d62376: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t814;
    *(uint8_t*)0x7fff001fee7e = t815;
    *(uint8_t*)0x7fff001fee7d = t816;
    *(uint8_t*)0x7fff001fee7c = t817;
    *(uint8_t*)0x7fff001fee7b = t818;
    *(uint8_t*)0x7fff001fee7a = t819;
    *(uint8_t*)0x7fff001fee79 = t820;
    *(uint64_t*)0x7fff001fee78 = v6471;

    // 0x180d6238c: mov qword ptr [r13 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t821;
    *(uint8_t*)0x7fff001feebe = t822;
    *(uint8_t*)0x7fff001feebd = t823;
    *(uint8_t*)0x7fff001feebc = t824;
    *(uint8_t*)0x7fff001feebb = t825;
    *(uint8_t*)0x7fff001feeba = t826;
    *(uint8_t*)0x7fff001feeb9 = t827;
    *(uint64_t*)0x7fff001feeb8 = v6516;

    // 0x180d6239e: mov qword ptr [r13 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t828;
    *(uint8_t*)0x7fff001feec6 = t829;
    *(uint8_t*)0x7fff001feec5 = t830;
    *(uint8_t*)0x7fff001feec4 = t831;
    *(uint8_t*)0x7fff001feec3 = t832;
    *(uint8_t*)0x7fff001feec2 = t833;
    *(uint8_t*)0x7fff001feec1 = t834;
    *(uint64_t*)0x7fff001feec0 = v6551;

    // 0x180d623d3: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t835;
    *(uint8_t*)0x7fff001feee6 = t836;
    *(uint8_t*)0x7fff001feee5 = t837;
    *(uint8_t*)0x7fff001feee4 = t838;
    *(uint8_t*)0x7fff001feee3 = t839;
    *(uint8_t*)0x7fff001feee2 = t840;
    *(uint8_t*)0x7fff001feee1 = t841;
    *(uint64_t*)0x7fff001feee0 = v6602;

    // 0x180d623f2: mov qword ptr [r13 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t842;
    *(uint8_t*)0x7fff001fef0e = t843;
    *(uint8_t*)0x7fff001fef0d = t844;
    *(uint8_t*)0x7fff001fef0c = t845;
    *(uint8_t*)0x7fff001fef0b = t846;
    *(uint8_t*)0x7fff001fef0a = t847;
    *(uint8_t*)0x7fff001fef09 = t848;
    *(uint64_t*)0x7fff001fef08 = v6633;

    // 0x180d6243d: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t849;
    *(uint8_t*)0x7fff001fef36 = t850;
    *(uint8_t*)0x7fff001fef35 = t851;
    *(uint8_t*)0x7fff001fef34 = t852;
    *(uint8_t*)0x7fff001fef33 = t853;
    *(uint8_t*)0x7fff001fef32 = t854;
    *(uint8_t*)0x7fff001fef31 = t855;
    *(uint64_t*)0x7fff001fef30 = v6714;

    // 0x180d62467: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t856;
    *(uint8_t*)0x7fff001fef3e = t857;
    *(uint8_t*)0x7fff001fef3d = t858;
    *(uint8_t*)0x7fff001fef3c = t859;
    *(uint8_t*)0x7fff001fef3b = t860;
    *(uint8_t*)0x7fff001fef3a = t861;
    *(uint8_t*)0x7fff001fef39 = t862;
    *(uint64_t*)0x7fff001fef38 = v6749;

    // 0x180d62483: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t863;
    *(uint8_t*)0x7fff001fef66 = t864;
    *(uint8_t*)0x7fff001fef65 = t865;
    *(uint8_t*)0x7fff001fef64 = t866;
    *(uint8_t*)0x7fff001fef63 = t867;
    *(uint8_t*)0x7fff001fef62 = t868;
    *(uint8_t*)0x7fff001fef61 = t869;
    *(uint64_t*)0x7fff001fef60 = v6780;

    // 0x180d624ad: mov qword ptr [r13 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t870;
    *(uint8_t*)0x7fff001fef7e = t871;
    *(uint8_t*)0x7fff001fef7d = t872;
    *(uint8_t*)0x7fff001fef7c = t873;
    *(uint8_t*)0x7fff001fef7b = t874;
    *(uint8_t*)0x7fff001fef7a = t875;
    *(uint8_t*)0x7fff001fef79 = t876;
    *(uint64_t*)0x7fff001fef78 = v6815;

    // 0x180d624d3: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6846;

    // 0x180d624fd: mov qword ptr [r13 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t877;
    *(uint8_t*)0x7fff001fefbe = t878;
    *(uint8_t*)0x7fff001fefbd = t879;
    *(uint8_t*)0x7fff001fefbc = t880;
    *(uint8_t*)0x7fff001fefbb = t881;
    *(uint8_t*)0x7fff001fefba = t882;
    *(uint8_t*)0x7fff001fefb9 = t883;
    *(uint64_t*)0x7fff001fefb8 = v6877;

    // 0x180d6255b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t884;
    *(uint8_t*)0x7fff001fefde = t885;
    *(uint8_t*)0x7fff001fefdd = t886;
    *(uint8_t*)0x7fff001fefdc = t887;
    *(uint8_t*)0x7fff001fefdb = t888;
    *(uint8_t*)0x7fff001fefda = t889;
    *(uint8_t*)0x7fff001fefd9 = t890;
    *(uint64_t*)0x7fff001fefd8 = v6968;

    // 0x180d6256f: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6989;

    // 0x18123704c: push rbp
    *(uint8_t*)0x7fff001fee37 = t891;
    *(uint8_t*)0x7fff001fee36 = t892;
    *(uint8_t*)0x7fff001fee35 = t893;
    *(uint8_t*)0x7fff001fee34 = t894;
    *(uint8_t*)0x7fff001fee33 = t895;
    *(uint8_t*)0x7fff001fee32 = t896;
    *(uint8_t*)0x7fff001fee31 = t897;
    *(uint64_t*)0x7fff001fee30 = v7092;

    // 0x181237062: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t898;
    *(uint8_t*)0x7fff001fede6 = t899;
    *(uint8_t*)0x7fff001fede5 = t900;
    *(uint8_t*)0x7fff001fede4 = t901;
    *(uint8_t*)0x7fff001fede3 = t902;
    *(uint8_t*)0x7fff001fede2 = t903;
    *(uint8_t*)0x7fff001fede1 = t904;
    *(uint64_t*)0x7fff001fede0 = v7121;

    // 0x181237093: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t905;
    *(uint8_t*)0x7fff001fedde = t906;
    *(uint8_t*)0x7fff001feddd = t907;
    *(uint8_t*)0x7fff001feddc = t908;
    *(uint8_t*)0x7fff001feddb = t909;
    *(uint8_t*)0x7fff001fedda = t910;
    *(uint8_t*)0x7fff001fedd9 = t911;
    *(uint64_t*)0x7fff001fedd8 = v7138;

    // 0x18123709e: cmp rdi, 0x48
    *(bytes<0>*)<sym> = t912;

    // 0x1812370a2: mov r11d, esi
    *(bytes<0>*)<sym> = t913;

    // 0x1812370a5: adc r11d, 0
    *(bytes<0>*)<sym> = t914;

    // 0x1812370ba: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t915;
    *(uint8_t*)0x7fff001fee26 = t916;
    *(uint8_t*)0x7fff001fee25 = t917;
    *(uint8_t*)0x7fff001fee24 = t918;
    *(uint8_t*)0x7fff001fee23 = t919;
    *(uint8_t*)0x7fff001fee22 = t920;
    *(uint8_t*)0x7fff001fee21 = t921;
    *(uint64_t*)0x7fff001fee20 = v7209;

    // 0x1812370d4: cmp r8, rdx
    *(bytes<0>*)<sym> = t922;

    // 0x1812370d7: adc esi, 0
    *(bytes<0>*)<sym> = t923;

    // 0x1812370da: cmp rdi, 1
    *(bytes<0>*)<sym> = t924;

    // 0x1812370de: adc esi, -1
    *(bytes<0>*)<sym> = t925;

    // 0x1812370e1: sub esi, eax
    *(bytes<0>*)<sym> = t926;

    // 0x1812371d7: cmp r10, rcx
    *(bytes<0>*)<sym> = t927;

    // 0x1812371e2: and ecx, eax
    *(bytes<0>*)<sym> = t928;

    // 0x1812371e8: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t929;
    *(uint8_t*)0x7fff001fee1e = t930;
    *(uint8_t*)0x7fff001fee1d = t931;
    *(uint8_t*)0x7fff001fee1c = t932;
    *(uint8_t*)0x7fff001fee1b = t933;
    *(uint8_t*)0x7fff001fee1a = t934;
    *(uint8_t*)0x7fff001fee19 = t935;
    *(uint64_t*)0x7fff001fee18 = v7618;

    // 0x1812371ef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t936;
    *(uint8_t*)0x7fff001fed6e = t937;
    *(uint8_t*)0x7fff001fed6d = t938;
    *(uint8_t*)0x7fff001fed6c = t939;
    *(uint8_t*)0x7fff001fed6b = t940;
    *(uint8_t*)0x7fff001fed6a = t941;
    *(uint8_t*)0x7fff001fed69 = t942;
    *(uint64_t*)0x7fff001fed68 = v7611;

    // 0x181237202: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf65fc74f1cedddd4;

    // 0x181237260: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t943;
    *(uint8_t*)0x7fff001fedee = t944;
    *(uint8_t*)0x7fff001feded = t945;
    *(uint8_t*)0x7fff001fedec = t946;
    *(uint8_t*)0x7fff001fedeb = t947;
    *(uint8_t*)0x7fff001fedea = t948;
    *(uint8_t*)0x7fff001fede9 = t949;
    *(uint64_t*)0x7fff001fede8 = v7758;

    // 0x1812372f3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t950;
    *(uint8_t*)0x7fff001fee0e = t951;
    *(uint8_t*)0x7fff001fee0d = t952;
    *(uint8_t*)0x7fff001fee0c = t953;
    *(uint8_t*)0x7fff001fee0b = t954;
    *(uint8_t*)0x7fff001fee0a = t955;
    *(uint8_t*)0x7fff001fee09 = t956;
    *(uint64_t*)0x7fff001fee08 = v7696;

    // 0x181237349: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t957;
    *(uint8_t*)0x7fff001fed56 = t958;
    *(uint8_t*)0x7fff001fed55 = t959;
    *(uint8_t*)0x7fff001fed54 = t960;
    *(uint8_t*)0x7fff001fed53 = t961;
    *(uint8_t*)0x7fff001fed52 = t962;
    *(uint8_t*)0x7fff001fed51 = t963;
    *(uint64_t*)0x7fff001fed50 = v8032;

    // 0x181237354: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v8051;

    // 0x18123736f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8082;

    // 0x1812373b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8170;

    // 0x1812373ea: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xed37cd21c1d03cf5;

    // 0x1812373ed: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1812373fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xed37cd21c1d03cf6;

    // 0x18123749e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x78;
    *(uint8_t*)0x7fff001fedb6 = 0xa6;
    *(uint8_t*)0x7fff001fedb5 = 0xf2;
    *(uint8_t*)0x7fff001fedb4 = 0xbe;
    *(uint8_t*)0x7fff001fedb3 = 0xcc;
    *(uint8_t*)0x7fff001fedb2 = 0x8f;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v8425;

    // 0x1812374b9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xce;
    *(uint8_t*)0x7fff001fedbe = 0x65;
    *(uint8_t*)0x7fff001fedbd = 0xa7;
    *(uint8_t*)0x7fff001fedbc = 0x79;
    *(uint8_t*)0x7fff001fedbb = 0x8;
    *(uint8_t*)0x7fff001fedba = 0xf6;
    *(uint8_t*)0x7fff001fedb9 = 0x56;
    *(uint64_t*)0x7fff001fedb8 = v8465;

    // 0x1812374d7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8506;

    // 0x1812374e8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8276;

    // 0x18123752c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x3a;
    *(uint8_t*)0x7fff001fedc6 = 0x1e;
    *(uint8_t*)0x7fff001fedc5 = 0x1a;
    *(uint8_t*)0x7fff001fedc4 = 0x2;
    *(uint8_t*)0x7fff001fedc3 = 0xc9;
    *(uint8_t*)0x7fff001fedc2 = 0xf2;
    *(uint8_t*)0x7fff001fedc1 = 0x51;
    *(uint64_t*)0x7fff001fedc0 = v8619;

    // 0x181237560: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8683;

    // 0x181237571: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdd;
    *(uint8_t*)0x7fff001fed76 = 0xe0;
    *(uint8_t*)0x7fff001fed75 = 0x8f;
    *(uint8_t*)0x7fff001fed74 = 0x70;
    *(uint8_t*)0x7fff001fed73 = 0x7c;
    *(uint8_t*)0x7fff001fed72 = 0x29;
    *(uint8_t*)0x7fff001fed71 = 0x53;
    *(uint64_t*)0x7fff001fed70 = v8712;

    // 0x181237584: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8519;

    // 0x1812375a3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc51c19ed71189efc;

    // 0x1812375a6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x81;
    *(uint8_t*)0x7fff001fedfe = 0x55;
    *(uint8_t*)0x7fff001fedfd = 0x58;
    *(uint8_t*)0x7fff001fedfc = 0x2e;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0x20;
    *(uint8_t*)0x7fff001fedf9 = 0x16;
    *(uint64_t*)0x7fff001fedf8 = v8485;

    // 0x1812375ad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181237679: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9018;

    // 0x1812376be: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t964;
    *(uint8_t*)0x7fff001fedae = t965;
    *(uint8_t*)0x7fff001fedad = t966;
    *(uint8_t*)0x7fff001fedac = t967;
    *(uint8_t*)0x7fff001fedab = t968;
    *(uint8_t*)0x7fff001fedaa = t969;
    *(uint8_t*)0x7fff001feda9 = t970;
    *(uint64_t*)0x7fff001feda8 = v9098;

    // 0x1812376c9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v9111;

    // 0x1812376d4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t971;
    *(uint8_t*)0x7fff001fee26 = t972;
    *(uint8_t*)0x7fff001fee25 = t973;
    *(uint8_t*)0x7fff001fee24 = t974;
    *(uint8_t*)0x7fff001fee23 = t975;
    *(uint8_t*)0x7fff001fee22 = t976;
    *(uint8_t*)0x7fff001fee21 = t977;
    *(uint64_t*)0x7fff001fee20 = v9124;

    // 0x1812376df: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t978;
    *(uint8_t*)0x7fff001fed8e = t979;
    *(uint8_t*)0x7fff001fed8d = t980;
    *(uint8_t*)0x7fff001fed8c = t981;
    *(uint8_t*)0x7fff001fed8b = t982;
    *(uint8_t*)0x7fff001fed8a = t983;
    *(uint8_t*)0x7fff001fed89 = t984;
    *(uint64_t*)0x7fff001fed88 = v9137;

    // 0x1812376ed: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t985;
    *(uint8_t*)0x7fff001fed96 = t986;
    *(uint8_t*)0x7fff001fed95 = t987;
    *(uint8_t*)0x7fff001fed94 = t988;
    *(uint8_t*)0x7fff001fed93 = t989;
    *(uint8_t*)0x7fff001fed92 = t990;
    *(uint8_t*)0x7fff001fed91 = t991;
    *(uint64_t*)0x7fff001fed90 = v9150;

    // 0x1812376fb: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t992;
    *(uint8_t*)0x7fff001fee1e = t993;
    *(uint8_t*)0x7fff001fee1d = t994;
    *(uint8_t*)0x7fff001fee1c = t995;
    *(uint8_t*)0x7fff001fee1b = t996;
    *(uint8_t*)0x7fff001fee1a = t997;
    *(uint8_t*)0x7fff001fee19 = t998;
    *(uint64_t*)0x7fff001fee18 = v9163;

    // 0x181237706: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t999;
    *(uint8_t*)0x7fff001fed86 = t1000;
    *(uint8_t*)0x7fff001fed85 = t1001;
    *(uint8_t*)0x7fff001fed84 = t1002;
    *(uint8_t*)0x7fff001fed83 = t1003;
    *(uint8_t*)0x7fff001fed82 = t1004;
    *(uint8_t*)0x7fff001fed81 = t1005;
    *(uint64_t*)0x7fff001fed80 = v9176;

    // 0x18123770d: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t1006;
    *(uint8_t*)0x7fff001fed9e = t1007;
    *(uint8_t*)0x7fff001fed9d = t1008;
    *(uint8_t*)0x7fff001fed9c = t1009;
    *(uint8_t*)0x7fff001fed9b = t1010;
    *(uint8_t*)0x7fff001fed9a = t1011;
    *(uint8_t*)0x7fff001fed99 = t1012;
    *(uint64_t*)0x7fff001fed98 = v8802;

    // 0x181237718: mov dword ptr [r15 + rcx], r8d
    *(uint8_t*)0xab = t1010;
    *(uint8_t*)0xaa = t1011;
    *(uint8_t*)0xa9 = t1012;
    *(uint8_t*)0xa8 = t1013;
    *(uint32_t*)0xa8 = t1014;

    // 0x181237737: cmp rax, rcx
    *(bytes<0>*)<sym> = t1015;

    // 0x1812377a8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1016;
    *(uint8_t*)0x7fff001fee16 = t1017;
    *(uint8_t*)0x7fff001fee15 = t1018;
    *(uint8_t*)0x7fff001fee14 = t1019;
    *(uint8_t*)0x7fff001fee13 = t1020;
    *(uint8_t*)0x7fff001fee12 = t1021;
    *(uint8_t*)0x7fff001fee11 = t1022;
    *(uint64_t*)0x7fff001fee10 = v9390;

    // 0x1812377ed: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t1023;
    *(uint8_t*)0x7fff001fee46 = t1024;
    *(uint8_t*)0x7fff001fee45 = t1025;
    *(uint8_t*)0x7fff001fee44 = t1026;
    *(uint8_t*)0x7fff001fee43 = t1027;
    *(uint8_t*)0x7fff001fee42 = t1028;
    *(uint8_t*)0x7fff001fee41 = t1029;
    *(uint64_t*)0x7fff001fee40 = v9398;

    // 0x1812377f0: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1030;
    *(uint8_t*)0x7fff001fee4e = t1031;
    *(uint8_t*)0x7fff001fee4d = t1032;
    *(uint8_t*)0x7fff001fee4c = t1033;
    *(uint8_t*)0x7fff001fee4b = t1034;
    *(uint8_t*)0x7fff001fee4a = t1035;
    *(uint8_t*)0x7fff001fee49 = t1036;
    *(uint64_t*)0x7fff001fee48 = v9494;

    // 0x181237806: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1037;
    *(uint8_t*)0x7fff001fee26 = t1038;
    *(uint8_t*)0x7fff001fee25 = t1039;
    *(uint8_t*)0x7fff001fee24 = t1040;
    *(uint8_t*)0x7fff001fee23 = t1041;
    *(uint8_t*)0x7fff001fee22 = t1042;
    *(uint8_t*)0x7fff001fee21 = t1043;
    *(uint64_t*)0x7fff001fee20 = v9542;

    // 0x18123785f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9616;

    // 0x181237894: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9673;

    // 0x1812378bc: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1044;
    *(uint8_t*)0x7fff001fee7e = t1045;
    *(uint8_t*)0x7fff001fee7d = t1046;
    *(uint8_t*)0x7fff001fee7c = t1047;
    *(uint8_t*)0x7fff001fee7b = t1048;
    *(uint8_t*)0x7fff001fee7a = t1049;
    *(uint8_t*)0x7fff001fee79 = t1050;
    *(uint64_t*)0x7fff001fee78 = v9721;

    // 0x181237947: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1051;
    *(uint8_t*)0x7fff001feebe = t1052;
    *(uint8_t*)0x7fff001feebd = t1053;
    *(uint8_t*)0x7fff001feebc = t1054;
    *(uint8_t*)0x7fff001feebb = t1055;
    *(uint8_t*)0x7fff001feeba = t1056;
    *(uint8_t*)0x7fff001feeb9 = t1057;
    *(uint64_t*)0x7fff001feeb8 = v9915;

    // 0x1812379a0: mov qword ptr [r11 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t1058;
    *(uint8_t*)0x7fff001feec6 = t1059;
    *(uint8_t*)0x7fff001feec5 = t1060;
    *(uint8_t*)0x7fff001feec4 = t1061;
    *(uint8_t*)0x7fff001feec3 = t1062;
    *(uint8_t*)0x7fff001feec2 = t1063;
    *(uint8_t*)0x7fff001feec1 = t1064;
    *(uint64_t*)0x7fff001feec0 = v10026;

    // 0x1812379b8: mov qword ptr [r11 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t1065;
    *(uint8_t*)0x7fff001feee6 = t1066;
    *(uint8_t*)0x7fff001feee5 = t1067;
    *(uint8_t*)0x7fff001feee4 = t1068;
    *(uint8_t*)0x7fff001feee3 = t1069;
    *(uint8_t*)0x7fff001feee2 = t1070;
    *(uint8_t*)0x7fff001feee1 = t1071;
    *(uint64_t*)0x7fff001feee0 = v10059;

    // 0x1812379da: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t1072;
    *(uint8_t*)0x7fff001fef36 = t1073;
    *(uint8_t*)0x7fff001fef35 = t1074;
    *(uint8_t*)0x7fff001fef34 = t1075;
    *(uint8_t*)0x7fff001fef33 = t1076;
    *(uint8_t*)0x7fff001fef32 = t1077;
    *(uint8_t*)0x7fff001fef31 = t1078;
    *(uint64_t*)0x7fff001fef30 = v10095;

    // 0x1812379ff: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1079;
    *(uint8_t*)0x7fff001fefde = t1080;
    *(uint8_t*)0x7fff001fefdd = t1081;
    *(uint8_t*)0x7fff001fefdc = t1082;
    *(uint8_t*)0x7fff001fefdb = t1083;
    *(uint8_t*)0x7fff001fefda = t1084;
    *(uint8_t*)0x7fff001fefd9 = t1085;
    *(uint64_t*)0x7fff001fefd8 = v10142;

    // 0x1803faa32: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1803faa37;

    // 0x1803faa3f: call 0x1800362be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x1803faa44;

    // 0x1800362be: push r15
    *(uint8_t*)0x7fff001feff7 = t1086;
    *(uint8_t*)0x7fff001feff6 = t1087;
    *(uint8_t*)0x7fff001feff5 = t1088;
    *(uint8_t*)0x7fff001feff4 = t1089;
    *(uint8_t*)0x7fff001feff3 = t1090;
    *(uint8_t*)0x7fff001feff2 = t1091;
    *(uint8_t*)0x7fff001feff1 = t1092;
    *(uint64_t*)0x7fff001feff0 = v10291;

    // 0x1800362c0: push r14
    *(uint8_t*)0x7fff001fefef = t1093;
    *(uint8_t*)0x7fff001fefee = t1094;
    *(uint8_t*)0x7fff001fefed = t1095;
    *(uint8_t*)0x7fff001fefec = t1096;
    *(uint8_t*)0x7fff001fefeb = t1097;
    *(uint8_t*)0x7fff001fefea = t1098;
    *(uint8_t*)0x7fff001fefe9 = t1099;
    *(uint64_t*)0x7fff001fefe8 = v10295;

    // 0x1800362c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t1100;
    *(uint8_t*)0x7fff001fefe6 = t1101;
    *(uint8_t*)0x7fff001fefe5 = t1102;
    *(uint8_t*)0x7fff001fefe4 = t1103;
    *(uint8_t*)0x7fff001fefe3 = t1104;
    *(uint8_t*)0x7fff001fefe2 = t1105;
    *(uint8_t*)0x7fff001fefe1 = t1106;
    *(uint64_t*)0x7fff001fefe0 = v10315;

    // 0x1800362c4: push r12
    *(uint8_t*)0x7fff001fefdf = t1107;
    *(uint8_t*)0x7fff001fefde = t1108;
    *(uint8_t*)0x7fff001fefdd = t1109;
    *(uint8_t*)0x7fff001fefdc = t1110;
    *(uint8_t*)0x7fff001fefdb = t1111;
    *(uint8_t*)0x7fff001fefda = t1112;
    *(uint8_t*)0x7fff001fefd9 = t1113;
    *(uint64_t*)0x7fff001fefd8 = v10305;

    // 0x1800362c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1114;
    *(uint8_t*)0x7fff001fefd6 = t1115;
    *(uint8_t*)0x7fff001fefd5 = t1116;
    *(uint8_t*)0x7fff001fefd4 = t1117;
    *(uint8_t*)0x7fff001fefd3 = t1118;
    *(uint8_t*)0x7fff001fefd2 = t1119;
    *(uint8_t*)0x7fff001fefd1 = t1120;
    *(uint64_t*)0x7fff001fefd0 = v10311;

    // 0x1800362c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t1121;
    *(uint8_t*)0x7fff001fefce = t1122;
    *(uint8_t*)0x7fff001fefcd = t1123;
    *(uint8_t*)0x7fff001fefcc = t1124;
    *(uint8_t*)0x7fff001fefcb = t1125;
    *(uint8_t*)0x7fff001fefca = t1126;
    *(uint8_t*)0x7fff001fefc9 = t1127;
    *(uint64_t*)0x7fff001fefc8 = v10269;

    // 0x1800362c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1128;
    *(uint8_t*)0x7fff001fefc6 = t1129;
    *(uint8_t*)0x7fff001fefc5 = t1130;
    *(uint8_t*)0x7fff001fefc4 = t1131;
    *(uint8_t*)0x7fff001fefc3 = t1132;
    *(uint8_t*)0x7fff001fefc2 = t1133;
    *(uint8_t*)0x7fff001fefc1 = t1134;
    *(uint64_t*)0x7fff001fefc0 = v10325;

    // 0x1800362c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t1135;
    *(uint8_t*)0x7fff001fefbe = t1136;
    *(uint8_t*)0x7fff001fefbd = t1137;
    *(uint8_t*)0x7fff001fefbc = t1138;
    *(uint8_t*)0x7fff001fefbb = t1139;
    *(uint8_t*)0x7fff001fefba = t1140;
    *(uint8_t*)0x7fff001fefb9 = t1141;
    *(uint64_t*)0x7fff001fefb8 = v10303;

    // 0x180036307: cmp rbx, qword ptr [rsi + 0x10]
    *(bytes<0>*)<sym> = v10506;

    // 0x1800363ab: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800363f9: cmp rdi, r9
    *(bytes<0>*)<sym> = t1142;

    // 0x1800363fc: mov qword ptr [rsp + 0x58], r9
    *(uint8_t*)0x7fff001fef8f = t1143;
    *(uint8_t*)0x7fff001fef8e = t1144;
    *(uint8_t*)0x7fff001fef8d = t1145;
    *(uint8_t*)0x7fff001fef8c = t1146;
    *(uint8_t*)0x7fff001fef8b = t1147;
    *(uint8_t*)0x7fff001fef8a = t1148;
    *(uint8_t*)0x7fff001fef89 = t1149;
    *(uint64_t*)0x7fff001fef88 = v10574;

    // 0x180036405: cmp rax, rcx
    *(bytes<0>*)<sym> = t1150;

    // 0x180036453: call r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x3;
    *(uint8_t*)0x7fff001fef29 = 0x64;
    *(uint64_t*)0x7fff001fef28 = 0x180036456;

    // 0x8ceabfeffe548316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x8ceabfeffe548318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x8ceabfeffe54831a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x8ceabfeffe54831c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x8ceabfeffe54831e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x8ceabfeffe548320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x8ceabfeffe548322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x8ceabfeffe548324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x8ceabfeffe548326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x8ceabfeffe548328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x8ceabfeffe54832a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x8ceabfeffe54832c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x8ceabfeffe54832e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x8ceabfeffe548330: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x8ceabfeffe548332: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x8ceabfeffe548334: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x8ceabfeffe548336: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x8ceabfeffe548338: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x8ceabfeffe54833a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x8ceabfeffe54833c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x8ceabfeffe54833e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x8ceabfeffe548340: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x8ceabfeffe548342: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x8ceabfeffe548344: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0x8ceabfeffe548346: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0x8ceabfeffe548348: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0x8ceabfeffe54834a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0x8ceabfeffe54834c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0x8ceabfeffe54834e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0x8ceabfeffe548350: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0x8ceabfeffe548352: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0x8ceabfeffe548354: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0x8ceabfeffe548356: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0x8ceabfeffe548358: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0x8ceabfeffe54835a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0x8ceabfeffe54835c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0x8ceabfeffe54835e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0x8ceabfeffe548360: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0x8ceabfeffe548362: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0x8ceabfeffe548364: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0x8ceabfeffe548366: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;
```

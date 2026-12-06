# Devirtualized pseudocode — chain driver_14040fae8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040fae8` |
| seed | `0x6b2450061b85ad48` |
| insns_emulated | `3608` |
| expected_insns | `994` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c65628183ad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 930 |
| raw mem_writes | 6335 |
| stmts after lifting | 2245 |
| constant-only writes before fold | 1027 |
| constant-only writes after fold  | 1027 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 492 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c65628183af
```

## CSE common sub-expressions

```
    t1 = (v3044 ^ v3042)
    t2 = (v3046 * v3042)
    t3 = (v3057 >> 0x3c)
    t4 = (v3066 >> 0x20)
    t5 = (v3068 >> (zext<64>(extract<7:0>(v3059)) & 0x3f))
    t6 = (v3084 ^ v3082)
    t7 = (v3086 * v3082)
    t8 = (v3097 >> 0x3c)
    t9 = (v3106 >> 0x20)
   t10 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t11 = (v3075 ^ v3053)
   t12 = (v3122 * v3042)
   t13 = (v3115 ^ v3093)
   t14 = (v3133 * v3082)
   t15 = (v3140 ^ v3129)
   t16 = (v3151 + v3144)
   t17 = (v3163 ^ v3161)
   t18 = (v3165 * v3161)
   t19 = (v3176 >> 0x3c)
   t20 = (v3185 >> 0x20)
   t21 = (v3187 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
   t22 = (v3194 ^ v3172)
   t23 = (v3201 * v3161)
   t24 = (v3208 ^ v3129)
   t25 = (v3219 ^ v3212)
   t26 = (v3230 ^ v3228)
   t27 = (v3243 * v3228)
   t28 = (v3254 >> 0x3c)
   t29 = (v3263 >> 0x20)
   t30 = (v3265 >> (zext<64>(extract<7:0>(v3256)) & 0x3f))
   t31 = (v3272 ^ v3250)
   t32 = (v3279 * v3228)
   t33 = (v3286 ^ v3129)
   t34 = (v3297 ^ v3290)
   t35 = (v3299 | v3221)
   t36 = concat(0x0, ((v3318 == 1) ? 0x1 : 0x0))
   t37 = (v2932 ^ v3322)
   t38 = (v3324 * v3322)
   t39 = (v3335 >> 0x3c)
   t40 = (v3344 >> 0x20)
   t41 = (v3346 >> (zext<64>(extract<7:0>(v3337)) & 0x3f))
   t42 = (v3353 ^ v3331)
   t43 = (v3360 * v3322)
   t44 = (v3367 ^ v3129)
   t45 = zext<?>(v3461)
   t46 = concat(0x0, ((v3386 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3547)
   t48 = (v3548 * v3153)
   t49 = (v3583 - v3477)
   t50 = (v3593 - v3576)
   t51 = (v3603 + v3595)
   t52 = (v3520 + v3559)
   t53 = (v3576 + v3477)
   t54 = (v3677 + v3660)
   t55 = zext<?>(v3757)
   t56 = (v3780 - v3773)
   t57 = (v3790 + v3782)
   t58 = (v3773 + v3664)
   t59 = (v3804 + v3800)
   t60 = (v3585 - v3831)
   t61 = (v3846 + v3838)
   t62 = (v3831 + v3664)
   t63 = (v3860 + v3856)
   t64 = concat(v3696, v3697, v3698, v3699, v3879, v3880, v3881, v3882)
   t65 = (v4362 * v3507)
   t66 = (v4364 + concat(v3696, v3697, v3698, v3699, v3879, v3880, v3881, v3882))
   t67 = (v4476 ^ v4474)
   t68 = (v4478 * v4474)
   t69 = (v4489 >> 0x3c)
   t70 = (v4498 >> 0x20)
   t71 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
   t72 = (v4507 ^ v4485)
   t73 = (v4533 * v4474)
   t74 = (v4546 ^ v4544)
   t75 = (v4548 * v4544)
   t76 = (v4559 >> 0x3c)
   t77 = (v4568 >> 0x20)
   t78 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
   t79 = (v4577 ^ v4555)
   t80 = (v4584 * v4544)
   t81 = (v4619 - v4621)
   t82 = (v4591 ^ v4540)
   t83 = concat(0x0, ((v4670 == 1) ? 0x1 : 0x0))
   t84 = (v4689 ^ v4687)
   t85 = (v4691 * v4687)
   t86 = (v4702 >> 0x3c)
   t87 = (v4711 >> 0x20)
   t88 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t89 = (v4720 ^ v4698)
   t90 = (v4727 * v4687)
   t91 = (v4734 ^ v4540)
   t92 = concat(0x0, ((v4760 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4764)
   t94 = (v4776 ^ v4774)
   t95 = (v4778 * v4774)
   t96 = (v4789 >> 0x3c)
   t97 = (v4798 >> 0x20)
   t98 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t99 = (v4807 ^ v4785)
  t100 = (v4814 * v4774)
  t101 = zext<?>(v4825)
  t102 = concat(extract<63:8>(v4826), (((v4670 == 1) ? 0x1 : 0x0) & ((v4760 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, (0x1 & (((v4670 == 1) ? 0x1 : 0x0) & ((v4760 == 1) ? 0x1 : 0x0))))
  t104 = (v4821 ^ v4540)
  t105 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
  t106 = (v3479 ^ v4877)
  t107 = (v4879 * v4877)
  t108 = (v4890 >> 0x3c)
  t109 = (v4899 >> 0x20)
  t110 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
  t111 = (v4908 ^ v4886)
  t112 = (v4915 * v4877)
  t113 = (v4922 ^ v4540)
  t114 = (v4621 + v4635)
  t115 = (v4926 - v4933)
  t116 = (v4985 + v4935)
  t117 = zext<?>(v5058)
  t118 = zext<?>(v5061)
  t119 = (v4987 * v5062)
  t120 = (v4933 + v5080)
  t121 = (v5103 - v5095)
  t122 = (v5394 - v5095)
  t123 = (v5401 - v5126)
  t124 = (v5428 + v5409)
  t125 = (v5095 + v5462)
  t126 = (v5483 - v5475)
  t127 = (v5497 ^ v5493)
  t128 = (v5499 * v5493)
  t129 = (v5510 >> 0x3c)
  t130 = (v5519 >> 0x20)
  t131 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t132 = (v5537 ^ v5535)
  t133 = (v5539 * v5535)
  t134 = (v5550 >> 0x3c)
  t135 = (v5559 >> 0x20)
  t136 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
  t137 = (v5528 ^ v5506)
  t138 = (v5575 * v5493)
  t139 = (v5568 ^ v5546)
  t140 = (v5586 * v5535)
  t141 = (v5593 ^ v5582)
  t142 = (v5648 ^ v5646)
  t143 = (v5650 * v5646)
  t144 = (v5661 >> 0x3c)
  t145 = (v5670 >> 0x20)
  t146 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
  t147 = (v5679 ^ v5657)
  t148 = (v5686 * v5646)
  t149 = (v5693 ^ v5582)
  t150 = concat(extract<63:8>(v5625), ((v5712 == 1) ? 0x1 : 0x0))
  t151 = (v5722 ^ v5720)
  t152 = (v5724 * v5720)
  t153 = (v5735 >> 0x3c)
  t154 = (v5744 >> 0x20)
  t155 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
  t156 = (v5753 ^ v5731)
  t157 = (v5760 * v5720)
  t158 = (v5767 ^ v5582)
  t159 = concat(extract<63:8>(v5771), ((v5786 == 1) ? 0x1 : 0x0))
  t160 = (v5495 ^ v5794)
  t161 = (v5796 * v5794)
  t162 = (v5807 >> 0x3c)
  t163 = (v5816 >> 0x20)
  t164 = (v5820 >> (zext<64>(extract<7:0>(v5809)) & 0x3f))
  t165 = (v5827 ^ v5818)
  t166 = (v5851 * v5794)
  t167 = (v5858 ^ v5582)
  t168 = (v5080 + v4631)
  t169 = (v5862 - v3555)
  t170 = (v5896 - v5869)
  t171 = (v5898 - v5126)
  t172 = (v5914 - v5621)
  t173 = (v5930 + v5922)
  t174 = (v5869 + v3613)
  t175 = (v5940 + v5462)
  t176 = (v5948 + v5621)
  t177 = (v5964 + v5956)
  t178 = concat(extract<63:8>(v5625), (((v5712 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v5625), ((((v5712 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0)) & ((v5786 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v5989)
  t181 = zext<?>(v5992)
  t182 = (v5932 * v5993)
  t183 = (v5966 + v6000)
  t184 = (v6027 * v6029)
  t185 = (v6037 | v6039)
  t186 = (v6041 * v6029)
  t187 = (v6065 * v6063)
  t188 = (v6067 + v6031)
  t189 = (v6059 * v6025)
  t190 = (v6083 * v6029)
  t191 = (v6029 * v6063)
  t192 = (v6114 >> 0x32)
  t193 = (v6085 + v6079)
  t194 = (v6116 + v6123)
  t195 = (v6079 - v6141)
  t196 = (v6145 + v6089)
  t197 = (v6163 - v6141)
  t198 = (v6141 + v6071)
  t199 = (v6203 - v6221)
  t200 = (v6211 + v6221)
  t201 = (v6225 * v6004)
  t202 = (v6233 + v6241)
  t203 = (v6273 - v6275)
  t204 = (v6309 | v6287)
  t205 = (v6277 * v6316)
  t206 = (v6345 + v6275)
  t207 = (v6370 | v6296)
  t208 = (v6377 | v6287)
  t209 = (v6384 | v6035)
  t210 = (v6398 * v6391)
  t211 = (v6404 + v6400)
  t212 = (v6406 * v2792)
  t213 = zext<?>(v6431)
  t214 = zext<?>(v6436)
  t215 = zext<?>(v6444)
  t216 = zext<?>(v6455)
  t217 = zext<?>(v6466)
  t218 = zext<?>(v6469)
  t219 = zext<?>(v6477)
  t220 = zext<?>(v6485)
  t221 = (v6493 >> 0x19)
  t222 = (v6502 >> 0x19)
  t223 = zext<?>(v6511)
  t224 = zext<?>(v6514)
  t225 = zext<?>(v6522)
  t226 = zext<?>(v6525)
  t227 = concat(0x0, (((~(v6542) & ~(v6546)) == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, (((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6567)
  t230 = zext<?>(v6578)
  t231 = zext<?>(v6586)
  t232 = zext<?>(v6595)
  t233 = zext<?>(v6604)
  t234 = (v6596 << 0x19)
  t235 = (v6486 | v6612)
  t236 = (v6434 >> 0x32)
  t237 = (v6429 >> 0x32)
  t238 = zext<?>(v6651)
  t239 = zext<?>(v6654)
  t240 = concat(0x0, (((~(v6671) & ~(v6675)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v6679)
  t242 = concat(0x0, ((v6700 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v6704)
  t244 = zext<?>(v6712)
  t245 = concat(0x0, (((~(v6729) & ~(v6733)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6791)
  t247 = zext<?>(v6800)
  t248 = concat(0x0, ((v6821 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v6825)
  t250 = zext<?>(v6833)
  t251 = zext<?>(v6841)
  t252 = zext<?>(v6852)
  t253 = zext<?>(v6861)
  t254 = zext<?>(v6870)
  t255 = (v6881 & v6619)
  t256 = (v6879 << 0x32)
  t257 = (v6883 | v6890)
  t258 = (v6904 - v6897)
  t259 = (v6906 * v6316)
  t260 = (v6914 + v6897)
  t261 = -(v6939)
  t262 = (v6976 - v6960)
  t263 = (v6960 + v6986)
  t264 = (v6968 - v6986)
  t265 = (v6998 * v7006)
  t266 = (v7008 + v6990)
  t267 = (v7033 * v6391)
  t268 = (v7039 + v7035)
  t269 = (v7041 * v3477)
  t270 = zext<?>(v7160)
  t271 = zext<?>(v7163)
  t272 = zext<?>(v7173)
  t273 = zext<?>(v7181)
  t274 = zext<?>(v7191)
  t275 = (v7144 * v7192)
  t276 = zext<?>(v7209)
  t277 = concat(extract<63:8>(v7192), ((v5786 == 1) ? 0x1 : 0x0))
  t278 = concat(extract<63:8>(v7192), (((v5786 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)))
  t279 = concat(extract<63:8>(v7192), ((((v5786 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)) & ((v5640 == 1) ? 0x1 : 0x0)))
  t280 = zext<?>(v7240)
  t281 = zext<?>(v7245)
  t282 = zext<?>(v7271)
  t283 = -(v7203)
  t284 = -(zext<?>(v7348))
  t285 = (v7354 * v7313)
  t286 = (v7346 * v7313)
  t287 = (v7366 + v7207)
  t288 = ((v7362 + v7215) + zext<?>(v7372))
  t289 = (v7410 * v7412)
  t290 = (v7418 * v7412)
  t291 = (v7424 * v7426)
  t292 = (v7428 + v7414)
  t293 = (v7420 * v7408)
  t294 = (v7444 * v7426)
  t295 = (v7450 + v7440)
  t296 = (v7446 + v7440)
  t297 = (v7432 + v7470)
  t298 = (v7460 - v7470)
  t299 = (v7490 | v7006)
  t300 = (v7482 * v7492)
  t301 = (v7499 + v7474)
  t302 = (v7522 - v3555)
  t303 = (v7536 - v7532)
  t304 = (v7546 + v7538)
  t305 = (v7532 + v3613)
  t306 = (v7564 + v7556)
  t307 = (v7548 * v7006)
  t308 = (v7566 + v7574)
  t309 = (v7619 * v5062)
  t310 = (v7613 - v7627)
  t311 = (v7639 + v7631)
  t312 = (v7631 - v7649)
  t313 = (v7661 + v7653)
  t314 = (v7683 + v7675)
  t315 = (v7675 - v7693)
  t316 = (v7707 + v7705)
  t317 = (v7709 * v7006)
  t318 = (v7721 + v7627)
  t319 = (v7729 + v7649)
  t320 = (v7745 + v7693)
  t321 = (v7753 + v7717)
  t322 = (v7769 + v7761)
  t323 = (v7771 + v6006)
  t324 = zext<?>(v7869)
  t325 = extract<63:56>(v2048)
  t326 = extract<55:48>(v2048)
  t327 = extract<47:40>(v2048)
  t328 = extract<39:32>(v2048)
  t329 = extract<31:24>(v2048)
  t330 = extract<23:16>(v2048)
  t331 = extract<15:8>(v2048)
  t332 = extract<63:56>(v2050)
  t333 = extract<55:48>(v2050)
  t334 = extract<47:40>(v2050)
  t335 = extract<39:32>(v2050)
  t336 = extract<31:24>(v2050)
  t337 = extract<23:16>(v2050)
  t338 = extract<15:8>(v2050)
  t339 = extract<63:56>(v2054)
  t340 = extract<55:48>(v2054)
  t341 = extract<47:40>(v2054)
  t342 = extract<39:32>(v2054)
  t343 = extract<31:24>(v2054)
  t344 = extract<23:16>(v2054)
  t345 = extract<15:8>(v2054)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2056)
  t354 = extract<55:48>(v2056)
  t355 = extract<47:40>(v2056)
  t356 = extract<39:32>(v2056)
  t357 = extract<31:24>(v2056)
  t358 = extract<23:16>(v2056)
  t359 = extract<15:8>(v2056)
  t360 = extract<63:56>(v2051)
  t361 = extract<55:48>(v2051)
  t362 = extract<47:40>(v2051)
  t363 = extract<39:32>(v2051)
  t364 = extract<31:24>(v2051)
  t365 = extract<23:16>(v2051)
  t366 = extract<15:8>(v2051)
  t367 = extract<63:56>(v2053)
  t368 = extract<55:48>(v2053)
  t369 = extract<47:40>(v2053)
  t370 = extract<39:32>(v2053)
  t371 = extract<31:24>(v2053)
  t372 = extract<23:16>(v2053)
  t373 = extract<15:8>(v2053)
  t374 = extract<63:56>(v2055)
  t375 = extract<55:48>(v2055)
  t376 = extract<47:40>(v2055)
  t377 = extract<39:32>(v2055)
  t378 = extract<31:24>(v2055)
  t379 = extract<23:16>(v2055)
  t380 = extract<15:8>(v2055)
  t381 = extract<63:56>(v2057)
  t382 = extract<55:48>(v2057)
  t383 = extract<47:40>(v2057)
  t384 = extract<39:32>(v2057)
  t385 = extract<31:24>(v2057)
  t386 = extract<23:16>(v2057)
  t387 = extract<15:8>(v2057)
  t388 = extract<63:56>(v2403)
  t389 = extract<55:48>(v2403)
  t390 = extract<47:40>(v2403)
  t391 = extract<39:32>(v2403)
  t392 = extract<31:24>(v2403)
  t393 = extract<23:16>(v2403)
  t394 = extract<15:8>(v2403)
  t395 = extract<63:56>(v2059)
  t396 = extract<55:48>(v2059)
  t397 = extract<47:40>(v2059)
  t398 = extract<39:32>(v2059)
  t399 = extract<31:24>(v2059)
  t400 = extract<23:16>(v2059)
  t401 = extract<15:8>(v2059)
  t402 = extract<63:56>(v2049)
  t403 = extract<55:48>(v2049)
  t404 = extract<47:40>(v2049)
  t405 = extract<39:32>(v2049)
  t406 = extract<31:24>(v2049)
  t407 = extract<23:16>(v2049)
  t408 = extract<15:8>(v2049)
  t409 = extract<63:56>(v2932)
  t410 = extract<55:48>(v2932)
  t411 = extract<47:40>(v2932)
  t412 = extract<39:32>(v2932)
  t413 = extract<31:24>(v2932)
  t414 = extract<23:16>(v2932)
  t415 = extract<15:8>(v2932)
  t416 = (v3371 - v3378)
  t417 = extract<63:56>(v3394)
  t418 = extract<55:48>(v3394)
  t419 = extract<47:40>(v3394)
  t420 = extract<39:32>(v3394)
  t421 = extract<31:24>(v3394)
  t422 = extract<23:16>(v3394)
  t423 = extract<15:8>(v3394)
  t424 = extract<63:56>(v3407)
  t425 = extract<55:48>(v3407)
  t426 = extract<47:40>(v3407)
  t427 = extract<39:32>(v3407)
  t428 = extract<31:24>(v3407)
  t429 = extract<23:16>(v3407)
  t430 = extract<15:8>(v3407)
  t431 = extract<63:56>(v3420)
  t432 = extract<55:48>(v3420)
  t433 = extract<47:40>(v3420)
  t434 = extract<39:32>(v3420)
  t435 = extract<31:24>(v3420)
  t436 = extract<23:16>(v3420)
  t437 = extract<15:8>(v3420)
  t438 = extract<63:56>(v3435)
  t439 = extract<55:48>(v3435)
  t440 = extract<47:40>(v3435)
  t441 = extract<39:32>(v3435)
  t442 = extract<31:24>(v3435)
  t443 = extract<23:16>(v3435)
  t444 = extract<15:8>(v3435)
  t445 = extract<31:0>(v2053)
  t446 = extract<63:56>(v3464)
  t447 = extract<55:48>(v3464)
  t448 = extract<47:40>(v3464)
  t449 = extract<39:32>(v3464)
  t450 = extract<31:24>(v3464)
  t451 = extract<23:16>(v3464)
  t452 = extract<15:8>(v3464)
  t453 = extract<63:56>(v3507)
  t454 = extract<55:48>(v3507)
  t455 = extract<47:40>(v3507)
  t456 = extract<39:32>(v3507)
  t457 = extract<31:24>(v3507)
  t458 = extract<23:16>(v3507)
  t459 = extract<15:8>(v3507)
  t460 = (extract<31:0>(v3545) & extract<31:0>(v3320))
  t461 = extract<63:56>(v3555)
  t462 = extract<55:48>(v3555)
  t463 = extract<47:40>(v3555)
  t464 = extract<39:32>(v3555)
  t465 = extract<31:24>(v3555)
  t466 = extract<23:16>(v3555)
  t467 = extract<15:8>(v3555)
  t468 = extract<63:56>(v3613)
  t469 = extract<55:48>(v3613)
  t470 = extract<47:40>(v3613)
  t471 = extract<39:32>(v3613)
  t472 = extract<31:24>(v3613)
  t473 = extract<23:16>(v3613)
  t474 = extract<15:8>(v3613)
  t475 = extract<63:56>(v3477)
  t476 = extract<55:48>(v3477)
  t477 = extract<47:40>(v3477)
  t478 = extract<39:32>(v3477)
  t479 = extract<31:24>(v3477)
  t480 = extract<23:16>(v3477)
  t481 = extract<15:8>(v3477)
  t482 = extract<63:56>(v3479)
  t483 = extract<55:48>(v3479)
  t484 = extract<47:40>(v3479)
  t485 = extract<39:32>(v3479)
  t486 = extract<31:24>(v3479)
  t487 = extract<23:16>(v3479)
  t488 = extract<15:8>(v3479)
  t489 = extract<31:0>(v3479)
  t490 = extract<63:56>(v3758)
  t491 = extract<55:48>(v3758)
  t492 = extract<47:40>(v3758)
  t493 = extract<39:32>(v3758)
  t494 = extract<63:56>(v4370)
  t495 = extract<55:48>(v4370)
  t496 = extract<47:40>(v4370)
  t497 = extract<39:32>(v4370)
  t498 = extract<31:24>(v4370)
  t499 = extract<23:16>(v4370)
  t500 = extract<15:8>(v4370)
  t501 = extract<63:56>(v4631)
  t502 = extract<55:48>(v4631)
  t503 = extract<47:40>(v4631)
  t504 = extract<39:32>(v4631)
  t505 = extract<31:24>(v4631)
  t506 = extract<23:16>(v4631)
  t507 = extract<15:8>(v4631)
  t508 = (v4648 - v4655)
  t509 = (v4738 - v4745)
  t510 = extract<31:0>(v4762)
  t511 = ((v4760 == 1) ? 0x1 : 0x0)
  t512 = extract<31:0>(v4674)
  t513 = (v4844 - v4851)
  t514 = ((v4866 == 1) ? 0x1 : 0x0)
  t515 = extract<31:0>(v4868)
  t516 = (0x1 & (((v4670 == 1) ? 0x1 : 0x0) & ((v4760 == 1) ? 0x1 : 0x0)))
  t517 = zext<?>(v5057)
  t518 = (v5058 & extract<31:0>(v4868))
  t519 = extract<63:56>(v5062)
  t520 = extract<55:48>(v5062)
  t521 = extract<47:40>(v5062)
  t522 = extract<39:32>(v5062)
  t523 = extract<31:24>(v5061)
  t524 = extract<23:16>(v5061)
  t525 = extract<15:8>(v5061)
  t526 = extract<63:56>(v5462)
  t527 = extract<55:48>(v5462)
  t528 = extract<47:40>(v5462)
  t529 = extract<39:32>(v5462)
  t530 = extract<31:24>(v5462)
  t531 = extract<23:16>(v5462)
  t532 = extract<15:8>(v5462)
  t533 = (v5625 - v5632)
  t534 = ((v5640 == 1) ? 0x1 : 0x0)
  t535 = (v5697 - v5704)
  t536 = ((v5712 == 1) ? 0x1 : 0x0)
  t537 = (v5771 - v5778)
  t538 = ((v5786 == 1) ? 0x1 : 0x0)
  t539 = extract<63:56>(v5877)
  t540 = extract<55:48>(v5877)
  t541 = extract<47:40>(v5877)
  t542 = extract<39:32>(v5877)
  t543 = extract<31:24>(v5877)
  t544 = extract<23:16>(v5877)
  t545 = extract<15:8>(v5877)
  t546 = ((((v5712 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0)) & ((v5786 == 1) ? 0x1 : 0x0))
  t547 = zext<?>(v5988)
  t548 = (v5989 & 0x1)
  t549 = extract<63:56>(v6006)
  t550 = extract<55:48>(v6006)
  t551 = extract<47:40>(v6006)
  t552 = extract<39:32>(v6006)
  t553 = extract<31:24>(v6006)
  t554 = extract<23:16>(v6006)
  t555 = extract<15:8>(v6006)
  t556 = extract<63:56>(v6041)
  t557 = extract<55:48>(v6041)
  t558 = extract<47:40>(v6041)
  t559 = extract<39:32>(v6041)
  t560 = extract<31:24>(v6041)
  t561 = extract<23:16>(v6041)
  t562 = extract<15:8>(v6041)
  t563 = extract<63:56>(v6004)
  t564 = extract<55:48>(v6004)
  t565 = extract<47:40>(v6004)
  t566 = extract<39:32>(v6004)
  t567 = extract<31:24>(v5992)
  t568 = extract<23:16>(v5992)
  t569 = extract<15:8>(v5992)
  t570 = extract<63:56>(v6316)
  t571 = extract<55:48>(v6316)
  t572 = extract<47:40>(v6316)
  t573 = extract<39:32>(v6316)
  t574 = extract<31:24>(v6316)
  t575 = extract<23:16>(v6316)
  t576 = extract<15:8>(v6316)
  t577 = extract<63:56>(v6349)
  t578 = extract<55:48>(v6349)
  t579 = extract<47:40>(v6349)
  t580 = extract<39:32>(v6349)
  t581 = extract<31:24>(v6349)
  t582 = extract<23:16>(v6349)
  t583 = extract<15:8>(v6349)
  t584 = extract<63:56>(v6414)
  t585 = extract<55:48>(v6414)
  t586 = extract<47:40>(v6414)
  t587 = extract<39:32>(v6414)
  t588 = extract<31:24>(v6414)
  t589 = extract<23:16>(v6414)
  t590 = extract<15:8>(v6414)
  t591 = extract<31:0>(v6429)
  t592 = (v6431 | extract<31:0>(v6434))
  t593 = (extract<31:0>(v6112) + extract<31:0>(v6434))
  t594 = (v6444 - v6436)
  t595 = extract<31:0>(v6434)
  t596 = (v6466 & 0x1ffffff)
  t597 = (v6444 & 0x1ffffff)
  t598 = (v6455 & 0x1ffffff)
  t599 = extract<31:0>(v6504)
  t600 = (v6511 & 0x1ffffff)
  t601 = extract<31:0>((v6495 + v6504))
  t602 = (extract<31:0>(v6504) | extract<31:0>(v6495))
  t603 = (v6469 - v6477)
  t604 = (v6485 - v6477)
  t605 = (v6522 + extract<31:0>(v6548))
  t606 = (v6567 & 0x1ffffff)
  t607 = (v6567 - v6525)
  t608 = (v6586 - extract<31:0>(v6565))
  t609 = (0x1ffffff & v6595)
  t610 = extract<63:56>(v6633)
  t611 = extract<55:48>(v6633)
  t612 = extract<47:40>(v6633)
  t613 = extract<39:32>(v6633)
  t614 = extract<31:24>(v6633)
  t615 = extract<23:16>(v6633)
  t616 = extract<15:8>(v6633)
  t617 = extract<31:0>(v6633)
  t618 = (v6651 | extract<31:0>(v6626))
  t619 = (v6514 - v6578)
  t620 = (extract<31:0>(v6495) + extract<31:0>(v6548))
  t621 = (v6679 & 0x1ffffff)
  t622 = (extract<31:0>(v6702) & extract<31:0>(v6548))
  t623 = (v6704 | extract<31:0>(v6677))
  t624 = (v6604 - v6578)
  t625 = extract<63:56>(v6737)
  t626 = extract<55:48>(v6737)
  t627 = extract<47:40>(v6737)
  t628 = extract<39:32>(v6737)
  t629 = extract<31:24>(v6737)
  t630 = extract<23:16>(v6737)
  t631 = extract<15:8>(v6737)
  t632 = extract<63:56>(v6245)
  t633 = extract<55:48>(v6245)
  t634 = extract<47:40>(v6245)
  t635 = extract<39:32>(v6245)
  t636 = extract<31:24>(v6245)
  t637 = extract<23:16>(v6245)
  t638 = extract<15:8>(v6245)
  t639 = extract<63:56>(v6761)
  t640 = extract<55:48>(v6761)
  t641 = extract<47:40>(v6761)
  t642 = extract<39:32>(v6761)
  t643 = extract<31:24>(v6761)
  t644 = extract<23:16>(v6761)
  t645 = extract<15:8>(v6761)
  t646 = extract<63:56>(v6776)
  t647 = extract<55:48>(v6776)
  t648 = extract<47:40>(v6776)
  t649 = extract<39:32>(v6776)
  t650 = extract<31:24>(v6776)
  t651 = extract<23:16>(v6776)
  t652 = extract<15:8>(v6776)
  t653 = (v6525 + extract<31:0>(v6565))
  t654 = -(v6791)
  t655 = (v6800 & 0x1ffffff)
  t656 = (extract<31:0>(v6823) & extract<31:0>(v6565))
  t657 = (v6825 | extract<31:0>(v6774))
  t658 = (v6833 + v6654)
  t659 = (extract<31:0>(v6850) + extract<31:0>(v6626))
  t660 = (v6852 + v6712)
  t661 = (v6861 - v6841)
  t662 = extract<63:56>(v6918)
  t663 = extract<55:48>(v6918)
  t664 = extract<47:40>(v6918)
  t665 = extract<39:32>(v6918)
  t666 = extract<31:24>(v6918)
  t667 = extract<23:16>(v6918)
  t668 = extract<15:8>(v6918)
  t669 = extract<63:56>(v7012)
  t670 = extract<55:48>(v7012)
  t671 = extract<47:40>(v7012)
  t672 = extract<39:32>(v7012)
  t673 = extract<31:24>(v7012)
  t674 = extract<23:16>(v7012)
  t675 = extract<15:8>(v7012)
  t676 = extract<63:56>(v7049)
  t677 = extract<55:48>(v7049)
  t678 = extract<47:40>(v7049)
  t679 = extract<39:32>(v7049)
  t680 = extract<31:24>(v7049)
  t681 = extract<23:16>(v7049)
  t682 = extract<15:8>(v7049)
  t683 = (v7160 & 0x1)
  t684 = (extract<31:0>(v7171) & extract<31:0>(v4868))
  t685 = (v7173 & v7163)
  t686 = (v7181 | 0x1)
  t687 = ((((v5786 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)) & ((v5640 == 1) ? 0x1 : 0x0))
  t688 = zext<?>(v7239)
  t689 = (v7240 & 0x1)
  t690 = (v7245 | 0x1)
  t691 = extract<63:56>(v7378)
  t692 = extract<55:48>(v7378)
  t693 = extract<47:40>(v7378)
  t694 = extract<39:32>(v7378)
  t695 = extract<31:24>(v7378)
  t696 = extract<23:16>(v7378)
  t697 = extract<15:8>(v7378)
  t698 = extract<63:56>(v7370)
  t699 = extract<55:48>(v7370)
  t700 = extract<47:40>(v7370)
  t701 = extract<39:32>(v7370)
  t702 = extract<31:24>(v7370)
  t703 = extract<23:16>(v7370)
  t704 = extract<15:8>(v7370)
  t705 = extract<63:56>(v7503)
  t706 = extract<55:48>(v7503)
  t707 = extract<47:40>(v7503)
  t708 = extract<39:32>(v7503)
  t709 = extract<31:24>(v7503)
  t710 = extract<23:16>(v7503)
  t711 = extract<15:8>(v7503)
  t712 = extract<63:56>(v7578)
  t713 = extract<55:48>(v7578)
  t714 = extract<47:40>(v7578)
  t715 = extract<39:32>(v7578)
  t716 = extract<31:24>(v7578)
  t717 = extract<23:16>(v7578)
  t718 = extract<15:8>(v7578)
  t719 = concat(v7387, v7388, v7389, v7390, v7391, v7392, v7393, v7394, v7398, v7399, v7400, v7401, v7402, v7403, v7404, v7405)
  t720 = extract<7:0>(v7847)
  t721 = (0x2 * extract<7:0>(v7847))
  t722 = (0x3 * extract<7:0>(v7847))
  t723 = (0x4 * extract<7:0>(v7847))
  t724 = (0x5 * extract<7:0>(v7847))
  t725 = (0x6 * extract<7:0>(v7847))
  t726 = (0x7 * extract<7:0>(v7847))
  t727 = (0x8 * extract<7:0>(v7847))
  t728 = (0x9 * extract<7:0>(v7847))
  t729 = (0xa * extract<7:0>(v7847))
  t730 = (0xb * extract<7:0>(v7847))
  t731 = (0xc * extract<7:0>(v7847))
  t732 = (0xd * extract<7:0>(v7847))
  t733 = (0xe * extract<7:0>(v7847))
  t734 = (0xf * extract<7:0>(v7847))
  t735 = (0x10 * extract<7:0>(v7847))
  t736 = (0x11 * extract<7:0>(v7847))
  t737 = (0x12 * extract<7:0>(v7847))
  t738 = (0x13 * extract<7:0>(v7847))
  t739 = (0x14 * extract<7:0>(v7847))
  t740 = (0x15 * extract<7:0>(v7847))
  t741 = (0x16 * extract<7:0>(v7847))
  t742 = (0x17 * extract<7:0>(v7847))
  t743 = (0x18 * extract<7:0>(v7847))
  t744 = (0x19 * extract<7:0>(v7847))
  t745 = (0x1a * extract<7:0>(v7847))
  t746 = (0x1b * extract<7:0>(v7847))
  t747 = (0x1c * extract<7:0>(v7847))
  t748 = (0x1d * extract<7:0>(v7847))
  t749 = (0x1e * extract<7:0>(v7847))
  t750 = (0x1f * extract<7:0>(v7847))
  t751 = (0x20 * extract<7:0>(v7847))
  t752 = (0x21 * extract<7:0>(v7847))
  t753 = (0x22 * extract<7:0>(v7847))
  t754 = (0x23 * extract<7:0>(v7847))
  t755 = (0x24 * extract<7:0>(v7847))
  t756 = (0x25 * extract<7:0>(v7847))
  t757 = (0x26 * extract<7:0>(v7847))
  t758 = (0x27 * extract<7:0>(v7847))
  t759 = (0x28 * extract<7:0>(v7847))
  t760 = (0x29 * extract<7:0>(v7847))
  t761 = (0x2a * extract<7:0>(v7847))
  t762 = (0x2b * extract<7:0>(v7847))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142af211f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ef2e46: mov rbp, rsp
    rbp = v2770;

    // 0x141ef2e50: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141ef2e58: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141ef2e7b: mov rcx, r15
    rcx = v2807;

    // 0x141ef2ed1: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x141ef2ef0: imul rcx, rsi
    rcx = v2838;

    // 0x141ef2f32: mov r8, rbx
    r8 = v2932;

    // 0x141ef2f35: xor r8, rdi
    r8 = t1;

    // 0x141ef2f38: imul r8, rdi
    r8 = t2;

    // 0x141ef2f3c: mov rcx, r8
    rcx = v3053;

    // 0x141ef2f3f: shr rcx, 0x3c
    rcx = t3;

    // 0x141ef2f43: mov rsi, r8
    rsi = v3053;

    // 0x141ef2f46: shr rsi, 0x20
    rsi = t4;

    // 0x141ef2f4a: shr rsi, cl
    rsi = t5;

    // 0x141ef2f57: mov r10, rbx
    r10 = v2932;

    // 0x141ef2f5a: xor r10, r9
    r10 = t6;

    // 0x141ef2f5d: imul r10, r9
    r10 = t7;

    // 0x141ef2f61: mov rcx, r10
    rcx = v3093;

    // 0x141ef2f64: shr rcx, 0x3c
    rcx = t8;

    // 0x141ef2f68: mov r11, r10
    r11 = v3093;

    // 0x141ef2f6b: shr r11, 0x20
    r11 = t9;

    // 0x141ef2f6f: shr r11, cl
    r11 = t10;

    // 0x141ef2f72: xor rsi, r8
    rsi = t11;

    // 0x141ef2f75: imul rsi, rdi
    rsi = t12;

    // 0x141ef2f79: xor r11, r10
    r11 = t13;

    // 0x141ef2f7c: imul r11, r9
    r11 = t14;

    // 0x141ef2f80: xor r11, rsi
    r11 = t15;

    // 0x141ef2f8d: add r14, r11
    r14 = t16;

    // 0x141ef2f9a: mov r9, rbx
    r9 = v2932;

    // 0x141ef2f9d: xor r9, r8
    r9 = t17;

    // 0x141ef2fa0: imul r9, r8
    r9 = t18;

    // 0x141ef2fa4: mov rcx, r9
    rcx = v3172;

    // 0x141ef2fa7: shr rcx, 0x3c
    rcx = t19;

    // 0x141ef2fab: mov r10, r9
    r10 = v3172;

    // 0x141ef2fae: shr r10, 0x20
    r10 = t20;

    // 0x141ef2fb2: shr r10, cl
    r10 = t21;

    // 0x141ef2fb5: xor r10, r9
    r10 = t22;

    // 0x141ef2fb8: imul r10, r8
    r10 = t23;

    // 0x141ef2fbc: xor r10, rsi
    r10 = t24;

    // 0x141ef2fc9: xor r8, r10
    r8 = t25;

    // 0x141ef2fd6: mov r10, rbx
    r10 = v2932;

    // 0x141ef2fe0: xor r10, r9
    r10 = t26;

    // 0x141ef2fe3: imul r10, r9
    r10 = t27;

    // 0x141ef2fe7: mov rcx, r10
    rcx = v3250;

    // 0x141ef2fea: shr rcx, 0x3c
    rcx = t28;

    // 0x141ef2fee: mov r11, r10
    r11 = v3250;

    // 0x141ef2ff1: shr r11, 0x20
    r11 = t29;

    // 0x141ef2ff5: shr r11, cl
    r11 = t30;

    // 0x141ef2ff8: xor r11, r10
    r11 = t31;

    // 0x141ef2ffb: imul r11, r9
    r11 = t32;

    // 0x141ef2fff: xor r11, rsi
    r11 = t33;

    // 0x141ef300c: xor rcx, r11
    rcx = t34;

    // 0x141ef3011: or rcx, r8
    rcx = t35;

    // 0x141ef3014: sete dil
    rdi = t36;

    // 0x141ef3022: xor rbx, r8
    rbx = t37;

    // 0x141ef3025: imul rbx, r8
    rbx = t38;

    // 0x141ef3029: mov rcx, rbx
    rcx = v3331;

    // 0x141ef302c: shr rcx, 0x3c
    rcx = t39;

    // 0x141ef3030: mov r10, rbx
    r10 = v3331;

    // 0x141ef3033: shr r10, 0x20
    r10 = t40;

    // 0x141ef3037: shr r10, cl
    r10 = t41;

    // 0x141ef303a: xor r10, rbx
    r10 = t42;

    // 0x141ef303d: imul r10, r8
    r10 = t43;

    // 0x141ef3041: xor r10, rsi
    r10 = t44;

    // 0x141ef305f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ef3068: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ef3074: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ef3080: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141ef3088: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141ef3097: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141ef30a3: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t45;

    // 0x141ef30ab: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141ef30ba: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141ef30c2: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ef30e8: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141ef30f7: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x141ef3110: sete dl
    rdx = t46;

    // 0x141ef3113: and edx, edi
    rdx = t47;

    // 0x141ef3115: imul rdx, r14
    rdx = t48;

    // 0x141ef3119: mov rbx, rdx
    rbx = v3555;

    // 0x141ef312a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x141ef3138: sub rdi, rax
    rdi = t49;

    // 0x141ef313b: mov rdx, rdi
    rdx = v3585;

    // 0x141ef313e: sub rdx, r8
    rdx = t50;

    // 0x141ef314b: add r9, rdx
    r9 = t51;

    // 0x141ef314e: add r11, rbx
    r11 = t52;

    // 0x141ef316c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2863;

    // 0x141ef3170: or rdx, r13
    rdx = v3649;

    // 0x141ef3173: imul r9, rdx
    r9 = v3605;

    // 0x141ef3177: mov r11, rax
    r11 = v3477;

    // 0x141ef3181: add r8, rax
    r8 = t53;

    // 0x141ef3184: add r8, r9
    r8 = t54;

    // 0x141ef31b2: imul r9, rdx
    r9 = v3725;

    // 0x141ef31b6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x141ef31ca: mov r15d, dword ptr [rax + r8]
    r15 = t55;

    // 0x141ef31e2: mov r8, rdi
    r8 = v3585;

    // 0x141ef31e5: sub r8, rax
    r8 = t56;

    // 0x141ef31f2: add r9, r8
    r9 = t57;

    // 0x141ef31f5: imul r9, rdx
    r9 = v3792;

    // 0x141ef31f9: add rax, r11
    rax = t58;

    // 0x141ef31fc: add rax, r9
    rax = t59;

    // 0x141ef321a: sub rdi, rax
    rdi = t60;

    // 0x141ef3227: add r8, rdi
    r8 = t61;

    // 0x141ef322a: imul r8, rdx
    r8 = v3848;

    // 0x141ef322e: add rax, r11
    rax = t62;

    // 0x141ef3231: add rax, r8
    rax = t63;

    // 0x141ef3255: mov rax, r11
    rax = v3894;

    // 0x141ef325b: mov rcx, rax
    rcx = v3898;

    // 0x141ef326e: imul rdi, rdx
    rdi = v3918;

    // 0x141ef3275: mov r9, r10
    r9 = v3433;

    // 0x141ef3285: mov rdi, r14
    rdi = v3574;

    // 0x141ef329b: imul rcx, rdx
    rcx = v3969;

    // 0x141ef32a2: mov r14, r9
    r14 = v3938;

    // 0x141ef32bc: mov rcx, rbx
    rcx = v3737;

    // 0x141ef32df: mov r15, rdi
    r15 = v3950;

    // 0x141ef32e5: imul rdx, qword ptr [rbp - 0x80]
    rdx = v4039;

    // 0x141ef32f4: mov r11, qword ptr [rbp - 0x68]
    r11 = v3448;

    // 0x141ef32f8: mov rcx, r11
    rcx = v4097;

    // 0x141ef3309: mov rax, rcx
    rax = v4101;

    // 0x141ef330f: mov rdi, rax
    rdi = v4112;

    // 0x141ef3327: imul rax, r13
    rax = v4121;

    // 0x141ef335d: add rax, rdi
    rax = v4117;

    // 0x141ef336c: mov r11, rax
    r11 = v4192;

    // 0x141ef3372: add r11, r11
    r11 = v4212;

    // 0x141ef3375: lea r15, [rax + rdi]
    r15 = v4208;

    // 0x141ef3379: mov r9, r15
    r9 = v4227;

    // 0x141ef337c: sub r15, r11
    r15 = v4227;

    // 0x141ef337f: mov r11, rax
    r11 = v4192;

    // 0x141ef33a3: mov r11, rax
    r11 = v4192;

    // 0x141ef33c9: mov rax, qword ptr [rdi + r8]
    rax = t64;

    // 0x141ef33e2: imul r8, qword ptr [rbp - 0xc0]
    r8 = t65;

    // 0x141ef33f4: add r8, qword ptr [rdi + r10]
    r8 = t66;

    // 0x141ef3418: mov rax, rdx
    rax = v4412;

    // 0x141ef3438: mov r9, rax
    r9 = v4460;

    // 0x141ef343b: imul rdx, r13
    rdx = v4450;

    // 0x141ef3449: mov r8, rsi
    r8 = v3479;

    // 0x141ef344c: xor r8, rdi
    r8 = t67;

    // 0x141ef344f: imul r8, rdi
    r8 = t68;

    // 0x141ef3453: mov rcx, r8
    rcx = v4485;

    // 0x141ef3456: shr rcx, 0x3c
    rcx = t69;

    // 0x141ef345a: mov rax, r8
    rax = v4485;

    // 0x141ef345d: shr rax, 0x20
    rax = t70;

    // 0x141ef3461: shr rax, cl
    rax = t71;

    // 0x141ef346b: xor rax, r8
    rax = t72;

    // 0x141ef346e: imul rax, rdi
    rax = t73;

    // 0x141ef347c: mov rdi, rsi
    rdi = v3479;

    // 0x141ef347f: xor rdi, rdx
    rdi = t74;

    // 0x141ef3482: imul rdi, rdx
    rdi = t75;

    // 0x141ef3486: mov rcx, rdi
    rcx = v4555;

    // 0x141ef3489: shr rcx, 0x3c
    rcx = t76;

    // 0x141ef348d: mov r8, rdi
    r8 = v4555;

    // 0x141ef3490: shr r8, 0x20
    r8 = t77;

    // 0x141ef3494: shr r8, cl
    r8 = t78;

    // 0x141ef3497: xor r8, rdi
    r8 = t79;

    // 0x141ef349a: imul r8, rdx
    r8 = t80;

    // 0x141ef349e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x141ef34bb: mov r10, qword ptr [rbp - 0x70]
    r10 = v3555;

    // 0x141ef34bf: sub rdx, r10
    rdx = t81;

    // 0x141ef34c2: imul rdx, rcx
    rdx = v4623;

    // 0x141ef34c6: mov r14, rdx
    r14 = v4631;

    // 0x141ef34d0: xor r8, rax
    r8 = t82;

    // 0x141ef34e2: sete dil
    rdi = t83;

    // 0x141ef34e6: mov rdx, rdi
    rdx = v4672;

    // 0x141ef34fa: mov r8, rsi
    r8 = v3479;

    // 0x141ef34fd: xor r8, rdi
    r8 = t84;

    // 0x141ef3500: imul r8, rdi
    r8 = t85;

    // 0x141ef3504: mov rcx, r8
    rcx = v4698;

    // 0x141ef3507: shr rcx, 0x3c
    rcx = t86;

    // 0x141ef350b: mov r9, r8
    r9 = v4698;

    // 0x141ef350e: shr r9, 0x20
    r9 = t87;

    // 0x141ef3512: shr r9, cl
    r9 = t88;

    // 0x141ef3515: xor r9, r8
    r9 = t89;

    // 0x141ef3518: imul r9, rdi
    r9 = t90;

    // 0x141ef351c: xor r9, rax
    r9 = t91;

    // 0x141ef352e: sete dil
    rdi = t92;

    // 0x141ef3532: mov r11d, edi
    r11 = t93;

    // 0x141ef3545: mov r8, rsi
    r8 = v3479;

    // 0x141ef3548: xor r8, rdi
    r8 = t94;

    // 0x141ef354b: imul r8, rdi
    r8 = t95;

    // 0x141ef354f: mov rcx, r8
    rcx = v4785;

    // 0x141ef3552: shr rcx, 0x3c
    rcx = t96;

    // 0x141ef3556: mov r9, r8
    r9 = v4785;

    // 0x141ef3559: shr r9, 0x20
    r9 = t97;

    // 0x141ef355d: shr r9, cl
    r9 = t98;

    // 0x141ef3560: xor r9, r8
    r9 = t99;

    // 0x141ef3563: imul r9, rdi
    r9 = t100;

    // 0x141ef3567: mov ecx, edx
    rcx = t101;

    // 0x141ef3569: and cl, r11b
    rcx = t102;

    // 0x141ef356f: and r15b, cl
    r15 = t103;

    // 0x141ef3572: xor r9, rax
    r9 = t104;

    // 0x141ef3584: sete dl
    rdx = t105;

    // 0x141ef3597: xor rsi, r8
    rsi = t106;

    // 0x141ef359a: imul rsi, r8
    rsi = t107;

    // 0x141ef359e: mov rcx, rsi
    rcx = v4886;

    // 0x141ef35a1: shr rcx, 0x3c
    rcx = t108;

    // 0x141ef35a5: mov rdi, rsi
    rdi = v4886;

    // 0x141ef35a8: shr rdi, 0x20
    rdi = t109;

    // 0x141ef35ac: shr rdi, cl
    rdi = t110;

    // 0x141ef35af: xor rdi, rsi
    rdi = t111;

    // 0x141ef35b2: imul rdi, r8
    rdi = t112;

    // 0x141ef35b6: xor rdi, rax
    rdi = t113;

    // 0x141ef35b9: lea rsi, [r10 + r14]
    rsi = t114;

    // 0x141ef35bd: sub rdi, rsi
    rdi = t115;

    // 0x141ef35ca: mov r10, qword ptr [rbp - 0x68]
    r10 = v3448;

    // 0x141ef35ce: mov r9, r10
    r9 = v4945;

    // 0x141ef35d1: xor r9, rax
    r9 = v4943;

    // 0x141ef35d8: mov rcx, r9
    rcx = v4956;

    // 0x141ef35df: mov r8, r9
    r8 = v4956;

    // 0x141ef35f3: add r11, rdi
    r11 = t116;

    // 0x141ef3607: mov r9, r10
    r9 = v4945;

    // 0x141ef360a: xor r9, rax
    r9 = v5006;

    // 0x141ef3611: mov rcx, r9
    rcx = v5017;

    // 0x141ef3618: mov rdi, r9
    rdi = v5017;

    // 0x141ef3629: movzx eax, r15b
    rax = t117;

    // 0x141ef362d: and eax, edx
    rax = t118;

    // 0x141ef3636: imul r11, rax
    r11 = t119;

    // 0x141ef363d: mov r13, qword ptr [rbp - 0x80]
    r13 = v2893;

    // 0x141ef3644: add rsi, r11
    rsi = t120;

    // 0x141ef3651: sub r14, rsi
    r14 = t121;

    // 0x141ef365e: imul r14, rax
    r14 = v5105;

    // 0x141ef3688: mov r9, r10
    r9 = v4945;

    // 0x141ef368b: mov rdx, r10
    rdx = v4945;

    // 0x141ef368e: xor r9, r8
    r9 = v5167;

    // 0x141ef3695: mov rcx, r9
    rcx = v5180;

    // 0x141ef369c: mov r10, r9
    r10 = v5180;

    // 0x141ef36cf: mov r9, rdx
    r9 = v5171;

    // 0x141ef36d2: xor r9, r8
    r9 = v5243;

    // 0x141ef36d9: mov rcx, r9
    rcx = v5254;

    // 0x141ef36e0: mov r10, r9
    r10 = v5254;

    // 0x141ef3721: xor rdx, r8
    rdx = v5345;

    // 0x141ef3728: mov rcx, rdx
    rcx = v5354;

    // 0x141ef372f: mov r10, rdx
    r10 = v5354;

    // 0x141ef3743: sub r10, rsi
    r10 = t122;

    // 0x141ef3746: sub r10, r14
    r10 = t123;

    // 0x141ef375a: add r12, r10
    r12 = t124;

    // 0x141ef376b: lea rax, [r14 + r12]
    rax = v5126;

    // 0x141ef3776: add rsi, rax
    rsi = t125;

    // 0x141ef3783: sub r13, rsi
    r13 = t126;

    // 0x141ef3790: mov rax, qword ptr [rbp - 0x20]
    rax = v3420;

    // 0x141ef3794: mov r8, rax
    r8 = v5495;

    // 0x141ef3797: xor r8, rsi
    r8 = t127;

    // 0x141ef379a: imul r8, rsi
    r8 = t128;

    // 0x141ef379e: mov rcx, r8
    rcx = v5506;

    // 0x141ef37a1: shr rcx, 0x3c
    rcx = t129;

    // 0x141ef37a5: mov r15, r8
    r15 = v5506;

    // 0x141ef37a8: shr r15, 0x20
    r15 = t130;

    // 0x141ef37ac: shr r15, cl
    r15 = t131;

    // 0x141ef37b9: mov r10, rax
    r10 = v5495;

    // 0x141ef37bc: xor r10, r9
    r10 = t132;

    // 0x141ef37bf: imul r10, r9
    r10 = t133;

    // 0x141ef37c3: mov rcx, r10
    rcx = v5546;

    // 0x141ef37c6: shr rcx, 0x3c
    rcx = t134;

    // 0x141ef37ca: mov rbx, r10
    rbx = v5546;

    // 0x141ef37cd: shr rbx, 0x20
    rbx = t135;

    // 0x141ef37d1: shr rbx, cl
    rbx = t136;

    // 0x141ef37d4: xor r15, r8
    r15 = t137;

    // 0x141ef37d7: imul r15, rsi
    r15 = t138;

    // 0x141ef37db: xor rbx, r10
    rbx = t139;

    // 0x141ef37de: imul rbx, r9
    rbx = t140;

    // 0x141ef37e2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2794;

    // 0x141ef37e6: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3649;

    // 0x141ef37f7: imul r13, rcx
    r13 = v5485;

    // 0x141ef37fb: xor rbx, r15
    rbx = t141;

    // 0x141ef3819: mov r8, rax
    r8 = v5495;

    // 0x141ef381c: xor r8, rsi
    r8 = t142;

    // 0x141ef381f: imul r8, rsi
    r8 = t143;

    // 0x141ef3823: mov rcx, r8
    rcx = v5657;

    // 0x141ef3826: shr rcx, 0x3c
    rcx = t144;

    // 0x141ef382a: mov r9, r8
    r9 = v5657;

    // 0x141ef382d: shr r9, 0x20
    r9 = t145;

    // 0x141ef3831: shr r9, cl
    r9 = t146;

    // 0x141ef3834: xor r9, r8
    r9 = t147;

    // 0x141ef3837: imul r9, rsi
    r9 = t148;

    // 0x141ef383b: xor r9, r15
    r9 = t149;

    // 0x141ef384b: sete bl
    rbx = t150;

    // 0x141ef385b: mov r8, rax
    r8 = v5495;

    // 0x141ef385e: xor r8, rsi
    r8 = t151;

    // 0x141ef3861: imul r8, rsi
    r8 = t152;

    // 0x141ef3865: mov rcx, r8
    rcx = v5731;

    // 0x141ef3868: shr rcx, 0x3c
    rcx = t153;

    // 0x141ef386c: mov r9, r8
    r9 = v5731;

    // 0x141ef386f: shr r9, 0x20
    r9 = t154;

    // 0x141ef3873: shr r9, cl
    r9 = t155;

    // 0x141ef3876: xor r9, r8
    r9 = t156;

    // 0x141ef3879: imul r9, rsi
    r9 = t157;

    // 0x141ef387d: xor r9, r15
    r9 = t158;

    // 0x141ef388d: sete r9b
    r9 = t159;

    // 0x141ef389f: xor rax, rsi
    rax = t160;

    // 0x141ef38a2: imul rax, rsi
    rax = t161;

    // 0x141ef38a6: mov rcx, rax
    rcx = v5803;

    // 0x141ef38a9: shr rcx, 0x3c
    rcx = t162;

    // 0x141ef38ad: mov rdx, rax
    rdx = v5803;

    // 0x141ef38b0: mov r8, rax
    r8 = v5803;

    // 0x141ef38b3: shr rdx, 0x20
    rdx = t163;

    // 0x141ef38b7: shr rdx, cl
    rdx = t164;

    // 0x141ef38ba: mov rax, qword ptr [rbp - 0x48]
    rax = v4070;

    // 0x141ef38be: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4141;

    // 0x141ef38c2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4514;

    // 0x141ef38ca: xor rdx, r8
    rdx = t165;

    // 0x141ef38cd: imul rdx, rsi
    rdx = t166;

    // 0x141ef38d1: xor rdx, r15
    rdx = t167;

    // 0x141ef38d4: add r11, qword ptr [rbp - 0xd8]
    r11 = t168;

    // 0x141ef38db: sub rdx, qword ptr [rbp - 0x70]
    rdx = t169;

    // 0x141ef38e3: mov rcx, rdx
    rcx = v5877;

    // 0x141ef38e6: sub rcx, r11
    rcx = t170;

    // 0x141ef38e9: sub rcx, r14
    rcx = t171;

    // 0x141ef38ec: sub rcx, r12
    rcx = v5906;

    // 0x141ef38ef: sub rcx, r13
    rcx = t172;

    // 0x141ef38fc: add rax, rcx
    rax = t173;

    // 0x141ef38ff: add r11, qword ptr [rbp - 0xc8]
    r11 = t174;

    // 0x141ef3906: add r11, qword ptr [rbp - 0xd0]
    r11 = t175;

    // 0x141ef390d: add r11, r13
    r11 = t176;

    // 0x141ef391a: add rdx, r11
    rdx = t177;

    // 0x141ef391d: and bl, byte ptr [rbp - 1]
    rbx = t178;

    // 0x141ef3920: and bl, r9b
    rbx = t179;

    // 0x141ef3923: movzx ecx, bl
    rcx = t180;

    // 0x141ef3926: and ecx, r10d
    rcx = t181;

    // 0x141ef3929: imul rax, rcx
    rax = t182;

    // 0x141ef392d: mov r11, rcx
    r11 = v5993;

    // 0x141ef3930: add rdx, rax
    rdx = t183;

    // 0x141ef3945: mov r9, qword ptr [rbp - 0x50]
    r9 = v3394;

    // 0x141ef3949: imul rsi, r9
    rsi = t184;

    // 0x141ef394d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5062;

    // 0x141ef3954: mov rax, r10
    rax = v6035;

    // 0x141ef3957: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4601;

    // 0x141ef395e: or rax, r14
    rax = t185;

    // 0x141ef3965: imul rax, r9
    rax = t186;

    // 0x141ef3973: mov rdx, rax
    rdx = v6059;

    // 0x141ef3976: imul rdx, rdi
    rdx = t187;

    // 0x141ef397a: add rdx, rsi
    rdx = t188;

    // 0x141ef397d: imul rax, rcx
    rax = t189;

    // 0x141ef3985: imul rsi, r9
    rsi = t190;

    // 0x141ef3989: imul r9, rdi
    r9 = t191;

    // 0x141ef398d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x141ef399a: mov r15, qword ptr [rbp - 0x78]
    r15 = v4339;

    // 0x141ef399e: mov rdi, r15
    rdi = v6112;

    // 0x141ef39a1: shr rdi, cl
    rdi = t192;

    // 0x141ef39a4: add rsi, rax
    rsi = t193;

    // 0x141ef39a7: add rdi, rsi
    rdi = t194;

    // 0x141ef39aa: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5113;

    // 0x141ef39b1: imul rdi, rbx
    rdi = v6131;

    // 0x141ef39b5: sub rax, rdi
    rax = t195;

    // 0x141ef39b8: add rax, r9
    rax = t196;

    // 0x141ef39bb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4192;

    // 0x141ef39c2: add rcx, rsi
    rcx = v6123;

    // 0x141ef39c5: sub rcx, rdi
    rcx = t197;

    // 0x141ef39c8: add rdi, rdx
    rdi = t198;

    // 0x141ef39cb: mov rdx, rax
    rdx = v6153;

    // 0x141ef39ce: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5440;

    // 0x141ef39d6: sub rcx, rdx
    rcx = v6171;

    // 0x141ef39d9: sub rax, rdx
    rax = v6153;

    // 0x141ef39dc: add rdi, rdx
    rdi = v6179;

    // 0x141ef39df: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5608;

    // 0x141ef39e3: imul rcx, rdx
    rcx = v6195;

    // 0x141ef39e7: sub rax, rcx
    rax = t199;

    // 0x141ef39ea: add rdi, rcx
    rdi = t200;

    // 0x141ef39ed: imul rax, r11
    rax = t201;

    // 0x141ef39f1: add rdi, rax
    rdi = t202;

    // 0x141ef3a01: or r12, qword ptr [rbp - 0x30]
    r12 = v2863;

    // 0x141ef3a05: mov rax, qword ptr [rbp - 0x88]
    rax = v3407;

    // 0x141ef3a0c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3464;

    // 0x141ef3a13: sub rax, rcx
    rax = t203;

    // 0x141ef3a16: mov r8, rsi
    r8 = v6189;

    // 0x141ef3a19: or r8, rdx
    r8 = v6219;

    // 0x141ef3a1c: mov rsi, r12
    rsi = v6266;

    // 0x141ef3a1f: mov rdx, r11
    rdx = v6004;

    // 0x141ef3a26: or rsi, r11
    rsi = v6004;

    // 0x141ef3a29: or rsi, r8
    rsi = t204;

    // 0x141ef3a34: imul rax, rsi
    rax = t205;

    // 0x141ef3a38: add rax, rcx
    rax = t206;

    // 0x141ef3a42: mov r11, rbx
    r11 = v6139;

    // 0x141ef3a48: or r11, rdx
    r11 = t207;

    // 0x141ef3a4b: or r11, r8
    r11 = t208;

    // 0x141ef3a4e: or r11, r10
    r11 = t209;

    // 0x141ef3a5b: imul rax, r11
    rax = t210;

    // 0x141ef3a69: add rcx, rax
    rcx = t211;

    // 0x141ef3a6c: imul rcx, qword ptr [rbp - 0x28]
    rcx = t212;

    // 0x141ef3a75: mov rcx, r15
    rcx = v6112;

    // 0x141ef3a78: mov eax, ecx
    rax = t213;

    // 0x141ef3a7a: mov r13, qword ptr [rbp - 0x118]
    r13 = v2932;

    // 0x141ef3a81: or eax, r13d
    rax = t214;

    // 0x141ef3a84: add r15d, r13d
    r15 = t215;

    // 0x141ef3a87: mov esi, r15d
    rsi = t215;

    // 0x141ef3a8a: sub r15d, eax
    r15 = t216;

    // 0x141ef3a92: mov ebx, r13d
    rbx = t217;

    // 0x141ef3a95: and ebx, edx
    rbx = t218;

    // 0x141ef3a97: and esi, edx
    rsi = t219;

    // 0x141ef3a99: and r15d, edx
    r15 = t220;

    // 0x141ef3a9c: mov r14, rcx
    r14 = v6429;

    // 0x141ef3a9f: shr r14, 0x19
    r14 = t221;

    // 0x141ef3aa3: mov rax, r13
    rax = v6434;

    // 0x141ef3aa6: shr rax, 0x19
    rax = t222;

    // 0x141ef3aaa: mov r9d, eax
    r9 = t223;

    // 0x141ef3aad: and r9d, edx
    r9 = t224;

    // 0x141ef3ab0: lea r8d, [r14 + rax]
    r8 = t225;

    // 0x141ef3ab4: or eax, r14d
    rax = t226;

    // 0x141ef3abc: seta r10b
    r10 = t227;

    // 0x141ef3ac5: seta bl
    rbx = t228;

    // 0x141ef3ac8: add r8d, r10d
    r8 = t229;

    // 0x141ef3acb: mov esi, r8d
    rsi = t229;

    // 0x141ef3ace: and esi, edx
    rsi = t230;

    // 0x141ef3ad0: sub r8d, eax
    r8 = t231;

    // 0x141ef3ad3: sub r8d, ebx
    r8 = t232;

    // 0x141ef3ad6: and edx, r8d
    rdx = t233;

    // 0x141ef3ad9: shl r8, 0x19
    r8 = t234;

    // 0x141ef3add: or r15, r8
    r15 = t235;

    // 0x141ef3ae0: shr r13, 0x32
    r13 = t236;

    // 0x141ef3ae4: shr rcx, 0x32
    rcx = t237;

    // 0x141ef3aec: mov r8d, ecx
    r8 = t238;

    // 0x141ef3aef: or r8d, r13d
    r8 = t239;

    // 0x141ef3af7: seta cl
    rcx = t240;

    // 0x141ef3afa: add r14d, r10d
    r14 = t241;

    // 0x141ef3b07: sete r9b
    r9 = t242;

    // 0x141ef3b0b: and r9d, r10d
    r9 = t243;

    // 0x141ef3b0e: or r9d, ecx
    r9 = t244;

    // 0x141ef3b15: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x141ef3b1c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6006;

    // 0x141ef3b27: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6349;

    // 0x141ef3b32: seta cl
    rcx = t245;

    // 0x141ef3b35: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6414;

    // 0x141ef3b40: mov rsi, rdx
    rsi = v6735;

    // 0x141ef3b43: add eax, ebx
    rax = t246;

    // 0x141ef3b45: neg eax
    rax = t247;

    // 0x141ef3b4e: sete dl
    rdx = t248;

    // 0x141ef3b51: and edx, ebx
    rdx = t249;

    // 0x141ef3b53: or edx, ecx
    rdx = t250;

    // 0x141ef3b55: add edx, r8d
    rdx = t251;

    // 0x141ef3b58: mov rax, qword ptr [rbp - 0x78]
    rax = v6633;

    // 0x141ef3b5c: add eax, r13d
    rax = t252;

    // 0x141ef3b5f: add eax, r9d
    rax = t253;

    // 0x141ef3b62: sub eax, edx
    rax = t254;

    // 0x141ef3b64: mov rcx, rax
    rcx = v6871;

    // 0x141ef3b71: and rax, r15
    rax = t255;

    // 0x141ef3b74: shl rcx, 0x32
    rcx = t256;

    // 0x141ef3b78: or rax, rcx
    rax = t257;

    // 0x141ef3b7b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3435;

    // 0x141ef3b82: sub rcx, rax
    rcx = t258;

    // 0x141ef3b85: imul rcx, qword ptr [rbp - 0x50]
    rcx = t259;

    // 0x141ef3b8a: add rcx, rax
    rcx = t260;

    // 0x141ef3b94: mov rax, qword ptr [rbp - 0x68]
    rax = v3448;

    // 0x141ef3b98: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3758;

    // 0x141ef3b9f: sub rax, rcx
    rax = t261;

    // 0x141ef3ba2: or r12, qword ptr [rbp - 0x60]
    r12 = v5440;

    // 0x141ef3baa: add rcx, r12
    rcx = v6939;

    // 0x141ef3bad: sub rax, r12
    rax = v6941;

    // 0x141ef3bb0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4412;

    // 0x141ef3bb7: sub rdx, rcx
    rdx = t262;

    // 0x141ef3bba: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6978;

    // 0x141ef3bbf: add rcx, rdx
    rcx = t263;

    // 0x141ef3bc2: sub rax, rdx
    rax = t264;

    // 0x141ef3bc5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6004;

    // 0x141ef3bc9: imul rax, rbx
    rax = t265;

    // 0x141ef3bcd: add rax, rcx
    rax = t266;

    // 0x141ef3bd0: mov r13, rsi
    r13 = v6789;

    // 0x141ef3be4: imul rax, r11
    rax = t267;

    // 0x141ef3bf2: add rcx, rax
    rcx = t268;

    // 0x141ef3bf5: imul rcx, qword ptr [rbp - 0x128]
    rcx = t269;

    // 0x141ef3c0e: mov r10, qword ptr [rbp - 0x140]
    r10 = v3494;

    // 0x141ef3c23: mov rax, r10
    rax = v7066;

    // 0x141ef3c29: mov rcx, rax
    rcx = v7076;

    // 0x141ef3c2c: mov r8, rdx
    r8 = v7077;

    // 0x141ef3c2f: add r8, rsi
    r8 = v7068;

    // 0x141ef3c32: mov r9, qword ptr [rbp - 0x148]
    r9 = v3481;

    // 0x141ef3c47: mov rax, r10
    rax = v7066;

    // 0x141ef3c4d: mov rdi, rax
    rdi = v7103;

    // 0x141ef3c50: add r14, r8
    r14 = v7085;

    // 0x141ef3c61: add rdx, r8
    rdx = v7120;

    // 0x141ef3c68: add r15, rdx
    r15 = v7124;

    // 0x141ef3c6b: add rdi, qword ptr [rbp - 0x150]
    rdi = v3004;

    // 0x141ef3c79: mov edx, dword ptr [rbp - 0x94]
    rdx = t270;

    // 0x141ef3c7f: and edx, dword ptr [rbp - 0x14]
    rdx = t271;

    // 0x141ef3c82: mov rax, qword ptr [rbp - 0xf8]
    rax = v4672;

    // 0x141ef3c89: and eax, dword ptr [rbp - 0x90]
    rax = t272;

    // 0x141ef3c8f: and eax, edx
    rax = t273;

    // 0x141ef3c91: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4601;

    // 0x141ef3c98: or eax, r12d
    rax = t274;

    // 0x141ef3c9f: imul rdi, rax
    rdi = t275;

    // 0x141ef3ca3: add rcx, rdi
    rcx = v7203;

    // 0x141ef3ca6: adc r14, r15
    r14 = t276;

    // 0x141ef3ca9: mov al, byte ptr [rbp - 2]
    rax = t277;

    // 0x141ef3cac: and al, byte ptr [rbp - 3]
    rax = t278;

    // 0x141ef3caf: and al, byte ptr [rbp - 1]
    rax = t279;

    // 0x141ef3cb2: movzx eax, al
    rax = t280;

    // 0x141ef3cb5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3649;

    // 0x141ef3cbc: and eax, edx
    rax = t281;

    // 0x141ef3cbe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2893;

    // 0x141ef3ccb: or eax, edx
    rax = t282;

    // 0x141ef3cdc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5154;

    // 0x141ef3ce5: or esi, eax
    rsi = t282;

    // 0x141ef3ce7: mov r11, rsi
    r11 = v7306;

    // 0x141ef3cf4: mov rax, r10
    rax = v7066;

    // 0x141ef3cfa: add rdx, r8
    rdx = v7120;

    // 0x141ef3cfd: mov r8, r9
    r8 = v7093;

    // 0x141ef3d04: add r8, rdx
    r8 = v7324;

    // 0x141ef3d07: sub rax, rdi
    rax = t283;

    // 0x141ef3d0a: sbb r8, r15
    r8 = t284;

    // 0x141ef3d0d: imul r8, r11
    r8 = t285;

    // 0x141ef3d11: imul rax, r11
    rax = t286;

    // 0x141ef3d15: add rax, rcx
    rax = t287;

    // 0x141ef3d18: adc r8, r14
    r8 = t288;

    // 0x141ef3d37: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3507;

    // 0x141ef3d3e: imul rcx, rsi
    rcx = t289;

    // 0x141ef3d42: mov r8, qword ptr [rbp - 0x40]
    r8 = v6041;

    // 0x141ef3d46: imul r8, rsi
    r8 = t290;

    // 0x141ef3d4a: mov rdx, r8
    rdx = v7420;

    // 0x141ef3d57: imul rdx, rdi
    rdx = t291;

    // 0x141ef3d5b: add rdx, rcx
    rdx = t292;

    // 0x141ef3d5e: imul r8, rax
    r8 = t293;

    // 0x141ef3d62: mov rax, rsi
    rax = v7412;

    // 0x141ef3d65: imul rax, rdi
    rax = t294;

    // 0x141ef3d69: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4370;

    // 0x141ef3d70: add rcx, r8
    rcx = t295;

    // 0x141ef3d73: add rax, r8
    rax = t296;

    // 0x141ef3d76: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5113;

    // 0x141ef3d7d: imul rcx, rdi
    rcx = v7452;

    // 0x141ef3d81: add rdx, rcx
    rdx = t297;

    // 0x141ef3d84: sub rax, rcx
    rax = t298;

    // 0x141ef3d87: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6287;

    // 0x141ef3d8b: or rcx, rbx
    rcx = t299;

    // 0x141ef3d8e: imul rax, rcx
    rax = t300;

    // 0x141ef3d92: add rax, rdx
    rax = t301;

    // 0x141ef3da6: sub rax, qword ptr [rbp - 0x70]
    rax = t302;

    // 0x141ef3daa: imul rax, r12
    rax = v7524;

    // 0x141ef3dae: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5877;

    // 0x141ef3db2: sub rdx, rax
    rdx = t303;

    // 0x141ef3dbf: add rcx, rdx
    rcx = t304;

    // 0x141ef3dc2: add rax, qword ptr [rbp - 0xc8]
    rax = t305;

    // 0x141ef3dd3: add rdx, rax
    rdx = t306;

    // 0x141ef3dd6: imul rcx, rbx
    rcx = t307;

    // 0x141ef3dda: add rdx, rcx
    rdx = t308;

    // 0x141ef3dee: imul rax, r12
    rax = v7597;

    // 0x141ef3e03: imul r8, r12
    r8 = v7605;

    // 0x141ef3e14: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t309;

    // 0x141ef3e1c: sub r8, rcx
    r8 = t310;

    // 0x141ef3e29: add rdx, r8
    rdx = t311;

    // 0x141ef3e2c: imul rdx, rdi
    rdx = v7641;

    // 0x141ef3e30: sub r8, rdx
    r8 = t312;

    // 0x141ef3e3d: add rsi, r8
    rsi = t313;

    // 0x141ef3e45: sub r8, rsi
    r8 = v7653;

    // 0x141ef3e52: add rdi, r8
    rdi = t314;

    // 0x141ef3e55: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7685;

    // 0x141ef3e5a: sub r8, rdi
    r8 = t315;

    // 0x141ef3e5d: mov r9, r8
    r9 = v7697;

    // 0x141ef3e6a: add r8, r9
    r8 = t316;

    // 0x141ef3e6d: imul r8, rbx
    r8 = t317;

    // 0x141ef3e78: add rax, rcx
    rax = t318;

    // 0x141ef3e7b: add rax, rdx
    rax = t319;

    // 0x141ef3e7e: add rax, rsi
    rax = v7737;

    // 0x141ef3e81: add rax, rdi
    rax = t320;

    // 0x141ef3e84: add rax, r8
    rax = t321;

    // 0x141ef3e91: add rcx, rax
    rcx = t322;

    // 0x141ef3e94: add rcx, qword ptr [rbp - 0x20]
    rcx = t323;

    // 0x141ef3e98: mov r12, r13
    r12 = v7020;

    // 0x141ef3ea2: pop rbp
    rbp = v2057;

    // 0x1403be762: mov rsp, r12
    rsp = v7787;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6245;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6761;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7012;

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
    rbx = v7049;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t324;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7503;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403be772: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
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
    *(uint8_t*)0x7fff001fee77 = t332;
    *(uint8_t*)0x7fff001fee76 = t333;
    *(uint8_t*)0x7fff001fee75 = t334;
    *(uint8_t*)0x7fff001fee74 = t335;
    *(uint8_t*)0x7fff001fee73 = t336;
    *(uint8_t*)0x7fff001fee72 = t337;
    *(uint8_t*)0x7fff001fee71 = t338;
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
    *(uint8_t*)0x7fff001fee97 = t339;
    *(uint8_t*)0x7fff001fee96 = t340;
    *(uint8_t*)0x7fff001fee95 = t341;
    *(uint8_t*)0x7fff001fee94 = t342;
    *(uint8_t*)0x7fff001fee93 = t343;
    *(uint8_t*)0x7fff001fee92 = t344;
    *(uint8_t*)0x7fff001fee91 = t345;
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
    *(uint8_t*)0x7fff001feecf = t346;
    *(uint8_t*)0x7fff001feece = t347;
    *(uint8_t*)0x7fff001feecd = t348;
    *(uint8_t*)0x7fff001feecc = t349;
    *(uint8_t*)0x7fff001feecb = t350;
    *(uint8_t*)0x7fff001feeca = t351;
    *(uint8_t*)0x7fff001feec9 = t352;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t353;
    *(uint8_t*)0x7fff001fee26 = t354;
    *(uint8_t*)0x7fff001fee25 = t355;
    *(uint8_t*)0x7fff001fee24 = t356;
    *(uint8_t*)0x7fff001fee23 = t357;
    *(uint8_t*)0x7fff001fee22 = t358;
    *(uint8_t*)0x7fff001fee21 = t359;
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
    *(uint8_t*)0x7fff001fef2f = t360;
    *(uint8_t*)0x7fff001fef2e = t361;
    *(uint8_t*)0x7fff001fef2d = t362;
    *(uint8_t*)0x7fff001fef2c = t363;
    *(uint8_t*)0x7fff001fef2b = t364;
    *(uint8_t*)0x7fff001fef2a = t365;
    *(uint8_t*)0x7fff001fef29 = t366;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t367;
    *(uint8_t*)0x7fff001fef3e = t368;
    *(uint8_t*)0x7fff001fef3d = t369;
    *(uint8_t*)0x7fff001fef3c = t370;
    *(uint8_t*)0x7fff001fef3b = t371;
    *(uint8_t*)0x7fff001fef3a = t372;
    *(uint8_t*)0x7fff001fef39 = t373;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t374;
    *(uint8_t*)0x7fff001fef46 = t375;
    *(uint8_t*)0x7fff001fef45 = t376;
    *(uint8_t*)0x7fff001fef44 = t377;
    *(uint8_t*)0x7fff001fef43 = t378;
    *(uint8_t*)0x7fff001fef42 = t379;
    *(uint8_t*)0x7fff001fef41 = t380;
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
    *(uint8_t*)0x7fff001fef67 = t381;
    *(uint8_t*)0x7fff001fef66 = t382;
    *(uint8_t*)0x7fff001fef65 = t383;
    *(uint8_t*)0x7fff001fef64 = t384;
    *(uint8_t*)0x7fff001fef63 = t385;
    *(uint8_t*)0x7fff001fef62 = t386;
    *(uint8_t*)0x7fff001fef61 = t387;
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
    *(uint8_t*)0x7fff001fef97 = t388;
    *(uint8_t*)0x7fff001fef96 = t389;
    *(uint8_t*)0x7fff001fef95 = t390;
    *(uint8_t*)0x7fff001fef94 = t391;
    *(uint8_t*)0x7fff001fef93 = t392;
    *(uint8_t*)0x7fff001fef92 = t393;
    *(uint8_t*)0x7fff001fef91 = t394;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t395;
    *(uint8_t*)0x7fff001fef9e = t396;
    *(uint8_t*)0x7fff001fef9d = t397;
    *(uint8_t*)0x7fff001fef9c = t398;
    *(uint8_t*)0x7fff001fef9b = t399;
    *(uint8_t*)0x7fff001fef9a = t400;
    *(uint8_t*)0x7fff001fef99 = t401;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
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

    // 0x14040faff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142af2130: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142af2141: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ef2e45: push rbp
    *(uint8_t*)0x7fff001fee37 = t381;
    *(uint8_t*)0x7fff001fee36 = t382;
    *(uint8_t*)0x7fff001fee35 = t383;
    *(uint8_t*)0x7fff001fee34 = t384;
    *(uint8_t*)0x7fff001fee33 = t385;
    *(uint8_t*)0x7fff001fee32 = t386;
    *(uint8_t*)0x7fff001fee31 = t387;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ef2e77: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141ef2e9a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x428812dd3aa18919;

    // 0x141ef2ea0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2863;

    // 0x141ef2eb1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x428812dd3aa1891a;

    // 0x141ef2eb8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2893;

    // 0x141ef2ec8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x74c7e181818248f2;

    // 0x141ef2ece: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x141ef2ee0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x74c7e181818248f1;

    // 0x141ef2ee3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xc0;
    *(uint8_t*)0x7fff001fee26 = 0xec;
    *(uint8_t*)0x7fff001fee25 = 0x4b;
    *(uint8_t*)0x7fff001fee24 = 0x44;
    *(uint8_t*)0x7fff001fee23 = 0xfc;
    *(uint8_t*)0x7fff001fee22 = 0x48;
    *(uint8_t*)0x7fff001fee21 = 0x18;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141ef2f16: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x8c;
    *(uint8_t*)0x7fff001fece6 = 0x11;
    *(uint8_t*)0x7fff001fece5 = 0x97;
    *(uint8_t*)0x7fff001fece4 = 0xb0;
    *(uint8_t*)0x7fff001fece3 = 0x15;
    *(uint8_t*)0x7fff001fece2 = 0xb3;
    *(uint8_t*)0x7fff001fece1 = 0xb2;
    *(uint64_t*)0x7fff001fece0 = v3004;

    // 0x141ef2f21: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3023;

    // 0x141ef2fd9: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t409;
    *(uint8_t*)0x7fff001fed1e = t410;
    *(uint8_t*)0x7fff001fed1d = t411;
    *(uint8_t*)0x7fff001fed1c = t412;
    *(uint8_t*)0x7fff001fed1b = t413;
    *(uint8_t*)0x7fff001fed1a = t414;
    *(uint8_t*)0x7fff001fed19 = t415;
    *(uint64_t*)0x7fff001fed18 = v2932;

    // 0x141ef304e: cmp r10, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x141ef3064: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t417;
    *(uint8_t*)0x7fff001fede6 = t418;
    *(uint8_t*)0x7fff001fede5 = t419;
    *(uint8_t*)0x7fff001fede4 = t420;
    *(uint8_t*)0x7fff001fede3 = t421;
    *(uint8_t*)0x7fff001fede2 = t422;
    *(uint8_t*)0x7fff001fede1 = t423;
    *(uint64_t*)0x7fff001fede0 = v3394;

    // 0x141ef306d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t424;
    *(uint8_t*)0x7fff001fedae = t425;
    *(uint8_t*)0x7fff001fedad = t426;
    *(uint8_t*)0x7fff001fedac = t427;
    *(uint8_t*)0x7fff001fedab = t428;
    *(uint8_t*)0x7fff001fedaa = t429;
    *(uint8_t*)0x7fff001feda9 = t430;
    *(uint64_t*)0x7fff001feda8 = v3407;

    // 0x141ef307c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v3420;

    // 0x141ef3090: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t438;
    *(uint8_t*)0x7fff001fecfe = t439;
    *(uint8_t*)0x7fff001fecfd = t440;
    *(uint8_t*)0x7fff001fecfc = t441;
    *(uint8_t*)0x7fff001fecfb = t442;
    *(uint8_t*)0x7fff001fecfa = t443;
    *(uint8_t*)0x7fff001fecf9 = t444;
    *(uint64_t*)0x7fff001fecf8 = v3435;

    // 0x141ef309f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3448;

    // 0x141ef30a3: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t445;

    // 0x141ef30b3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t446;
    *(uint8_t*)0x7fff001fed2e = t447;
    *(uint8_t*)0x7fff001fed2d = t448;
    *(uint8_t*)0x7fff001fed2c = t449;
    *(uint8_t*)0x7fff001fed2b = t450;
    *(uint8_t*)0x7fff001fed2a = t451;
    *(uint8_t*)0x7fff001fed29 = t452;
    *(uint64_t*)0x7fff001fed28 = v3464;

    // 0x141ef30d2: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3481;

    // 0x141ef30e1: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3494;

    // 0x141ef30f0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t453;
    *(uint8_t*)0x7fff001fed76 = t454;
    *(uint8_t*)0x7fff001fed75 = t455;
    *(uint8_t*)0x7fff001fed74 = t456;
    *(uint8_t*)0x7fff001fed73 = t457;
    *(uint8_t*)0x7fff001fed72 = t458;
    *(uint8_t*)0x7fff001fed71 = t459;
    *(uint64_t*)0x7fff001fed70 = v3507;

    // 0x141ef3105: movdqu xmmword ptr [r8 + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x8c1197b015b3b208;

    // 0x141ef3113: and edx, edi
    *(bytes<0>*)<sym> = t460;

    // 0x141ef311c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t461;
    *(uint8_t*)0x7fff001fedc6 = t462;
    *(uint8_t*)0x7fff001fedc5 = t463;
    *(uint8_t*)0x7fff001fedc4 = t464;
    *(uint8_t*)0x7fff001fedc3 = t465;
    *(uint8_t*)0x7fff001fedc2 = t466;
    *(uint8_t*)0x7fff001fedc1 = t467;
    *(uint64_t*)0x7fff001fedc0 = v3555;

    // 0x141ef3151: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t468;
    *(uint8_t*)0x7fff001fed6e = t469;
    *(uint8_t*)0x7fff001fed6d = t470;
    *(uint8_t*)0x7fff001fed6c = t471;
    *(uint8_t*)0x7fff001fed6b = t472;
    *(uint8_t*)0x7fff001fed6a = t473;
    *(uint8_t*)0x7fff001fed69 = t474;
    *(uint64_t*)0x7fff001fed68 = v3613;

    // 0x141ef3165: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xcba02b0592f08d2;

    // 0x141ef317a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t475;
    *(uint8_t*)0x7fff001fed0e = t476;
    *(uint8_t*)0x7fff001fed0d = t477;
    *(uint8_t*)0x7fff001fed0c = t478;
    *(uint8_t*)0x7fff001fed0b = t479;
    *(uint8_t*)0x7fff001fed0a = t480;
    *(uint8_t*)0x7fff001fed09 = t481;
    *(uint64_t*)0x7fff001fed08 = v3477;

    // 0x141ef3191: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001fecc7 = t482;
    *(uint8_t*)0x7fff001fecc6 = t483;
    *(uint8_t*)0x7fff001fecc5 = t484;
    *(uint8_t*)0x7fff001fecc4 = t485;
    *(uint8_t*)0x7fff001fecc3 = t486;
    *(uint8_t*)0x7fff001fecc2 = t487;
    *(uint8_t*)0x7fff001fecc1 = t488;
    *(uint64_t*)0x7fff001fecc0 = v3479;

    // 0x141ef31ca: mov r15d, dword ptr [rax + r8]
    *(bytes<0>*)<sym> = t489;

    // 0x141ef31ce: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t490;
    *(uint8_t*)0x7fff001fed16 = t491;
    *(uint8_t*)0x7fff001fed15 = t492;
    *(uint8_t*)0x7fff001fed14 = t493;
    *(uint8_t*)0x7fff001fed13 = t486;
    *(uint8_t*)0x7fff001fed12 = t487;
    *(uint8_t*)0x7fff001fed11 = t488;
    *(uint64_t*)0x7fff001fed10 = v3758;

    // 0x141ef3209: mov dword ptr [r8 + rax], r15d
    *(uint8_t*)0x7fff001fecc3 = t486;
    *(uint8_t*)0x7fff001fecc2 = t487;
    *(uint8_t*)0x7fff001fecc1 = t488;
    *(uint32_t*)0x7fff001fecc0 = v3757;

    // 0x141ef323e: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x7fff001fecc3 = t371;
    *(uint8_t*)0x7fff001fecc2 = t372;
    *(uint8_t*)0x7fff001fecc1 = t373;
    *(uint32_t*)0x7fff001fecc0 = v3461;

    // 0x141ef32a5: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3938;

    // 0x141ef32ed: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4070;

    // 0x141ef332b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4141;

    // 0x141ef332f: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3649;

    // 0x141ef3382: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4192;

    // 0x141ef33b3: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef33bc: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef33cd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = v3696;
    *(uint8_t*)0x7fff001fedbe = v3697;
    *(uint8_t*)0x7fff001fedbd = v3698;
    *(uint8_t*)0x7fff001fedbc = v3699;
    *(uint8_t*)0x7fff001fedbb = v3879;
    *(uint8_t*)0x7fff001fedba = v3880;
    *(uint8_t*)0x7fff001fedb9 = v3881;
    *(uint64_t*)0x7fff001fedb8 = v4339;

    // 0x141ef33f8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t494;
    *(uint8_t*)0x7fff001fed26 = t495;
    *(uint8_t*)0x7fff001fed25 = t496;
    *(uint8_t*)0x7fff001fed24 = t497;
    *(uint8_t*)0x7fff001fed23 = t498;
    *(uint8_t*)0x7fff001fed22 = t499;
    *(uint8_t*)0x7fff001fed21 = t500;
    *(uint64_t*)0x7fff001fed20 = v4370;

    // 0x141ef340e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x54;
    *(uint8_t*)0x7fff001fed36 = 0x11;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0x65;
    *(uint8_t*)0x7fff001fed33 = 0x62;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0x6f;
    *(uint64_t*)0x7fff001fed30 = v4412;

    // 0x141ef3467: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4514;

    // 0x141ef34aa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4601;

    // 0x141ef34c9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t501;
    *(uint8_t*)0x7fff001fed5e = t502;
    *(uint8_t*)0x7fff001fed5d = t503;
    *(uint8_t*)0x7fff001fed5c = t504;
    *(uint8_t*)0x7fff001fed5b = t505;
    *(uint8_t*)0x7fff001fed5a = t506;
    *(uint8_t*)0x7fff001fed59 = t507;
    *(uint64_t*)0x7fff001fed58 = v4631;

    // 0x141ef34df: cmp r8, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x141ef34e9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4672;

    // 0x141ef352b: cmp r9, rcx
    *(bytes<0>*)<sym> = t509;

    // 0x141ef3532: mov r11d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x141ef3535: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint32_t*)0x7fff001fed9c = t510;

    // 0x141ef3567: mov ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x141ef3581: cmp r9, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x141ef3587: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t514;
    *(uint32_t*)0x7fff001feda0 = t515;

    // 0x141ef3629: movzx eax, r15b
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x141ef362d: and eax, edx
    *(bytes<0>*)<sym> = t518;

    // 0x141ef362f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t519;
    *(uint8_t*)0x7fff001fed8e = t520;
    *(uint8_t*)0x7fff001fed8d = t521;
    *(uint8_t*)0x7fff001fed8c = t522;
    *(uint8_t*)0x7fff001fed8b = t523;
    *(uint8_t*)0x7fff001fed8a = t524;
    *(uint8_t*)0x7fff001fed89 = t525;
    *(uint64_t*)0x7fff001fed88 = v5062;

    // 0x141ef3657: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5113;

    // 0x141ef3671: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdf232cb2c71d3194;

    // 0x141ef3677: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5154;

    // 0x141ef36ba: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2d9ca4de2c4639b;

    // 0x141ef36c1: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141ef3708: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39b960ec662916d6;

    // 0x141ef3711: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141ef3749: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141ef3763: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5440;

    // 0x141ef376f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t526;
    *(uint8_t*)0x7fff001fed66 = t527;
    *(uint8_t*)0x7fff001fed65 = t528;
    *(uint8_t*)0x7fff001fed64 = t529;
    *(uint8_t*)0x7fff001fed63 = t530;
    *(uint8_t*)0x7fff001fed62 = t531;
    *(uint8_t*)0x7fff001fed61 = t532;
    *(uint64_t*)0x7fff001fed60 = v5462;

    // 0x141ef37f3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5608;

    // 0x141ef3808: cmp rbx, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x141ef380b: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t534;
    *(uint8_t*)0x7fff001fee2f = t534;

    // 0x141ef3848: cmp r9, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x141ef384e: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t536;
    *(uint8_t*)0x7fff001fee2d = t536;

    // 0x141ef388a: cmp r9, rcx
    *(bytes<0>*)<sym> = t537;

    // 0x141ef3891: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t538;
    *(uint8_t*)0x7fff001fee2e = t538;

    // 0x141ef38c6: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v5838;

    // 0x141ef38df: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
    *(uint64_t*)0x7fff001fede8 = v5877;

    // 0x141ef3923: movzx ecx, bl
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x141ef3926: and ecx, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x141ef3933: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t549;
    *(uint8_t*)0x7fff001fee16 = t550;
    *(uint8_t*)0x7fff001fee15 = t551;
    *(uint8_t*)0x7fff001fee14 = t552;
    *(uint8_t*)0x7fff001fee13 = t553;
    *(uint8_t*)0x7fff001fee12 = t554;
    *(uint8_t*)0x7fff001fee11 = t555;
    *(uint64_t*)0x7fff001fee10 = v6006;

    // 0x141ef3961: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t556;
    *(uint8_t*)0x7fff001fedf6 = t557;
    *(uint8_t*)0x7fff001fedf5 = t558;
    *(uint8_t*)0x7fff001fedf4 = t559;
    *(uint8_t*)0x7fff001fedf3 = t560;
    *(uint8_t*)0x7fff001fedf2 = t561;
    *(uint8_t*)0x7fff001fedf1 = t562;
    *(uint64_t*)0x7fff001fedf0 = v6041;

    // 0x141ef3a22: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t567;
    *(uint8_t*)0x7fff001fedfa = t568;
    *(uint8_t*)0x7fff001fedf9 = t569;
    *(uint64_t*)0x7fff001fedf8 = v6004;

    // 0x141ef3a2c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t570;
    *(uint8_t*)0x7fff001fede6 = t571;
    *(uint8_t*)0x7fff001fede5 = t572;
    *(uint8_t*)0x7fff001fede4 = t573;
    *(uint8_t*)0x7fff001fede3 = t574;
    *(uint8_t*)0x7fff001fede2 = t575;
    *(uint8_t*)0x7fff001fede1 = t576;
    *(uint64_t*)0x7fff001fede0 = v6316;

    // 0x141ef3a30: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6287;

    // 0x141ef3a3b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t577;
    *(uint8_t*)0x7fff001fedae = t578;
    *(uint8_t*)0x7fff001fedad = t579;
    *(uint8_t*)0x7fff001fedac = t580;
    *(uint8_t*)0x7fff001fedab = t581;
    *(uint8_t*)0x7fff001fedaa = t582;
    *(uint8_t*)0x7fff001feda9 = t583;
    *(uint64_t*)0x7fff001feda8 = v6349;

    // 0x141ef3a71: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t584;
    *(uint8_t*)0x7fff001fee0e = t585;
    *(uint8_t*)0x7fff001fee0d = t586;
    *(uint8_t*)0x7fff001fee0c = t587;
    *(uint8_t*)0x7fff001fee0b = t588;
    *(uint8_t*)0x7fff001fee0a = t589;
    *(uint8_t*)0x7fff001fee09 = t590;
    *(uint64_t*)0x7fff001fee08 = v6414;

    // 0x141ef3a78: mov eax, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x141ef3a81: or eax, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x141ef3a84: add r15d, r13d
    *(bytes<0>*)<sym> = t593;

    // 0x141ef3a8a: sub r15d, eax
    *(bytes<0>*)<sym> = t594;

    // 0x141ef3a92: mov ebx, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x141ef3a95: and ebx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x141ef3a97: and esi, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141ef3a99: and r15d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141ef3aaa: mov r9d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x141ef3aad: and r9d, edx
    *(bytes<0>*)<sym> = t600;

    // 0x141ef3ab0: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t601;

    // 0x141ef3ab4: or eax, r14d
    *(bytes<0>*)<sym> = t602;

    // 0x141ef3aba: cmp ebx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x141ef3ac2: cmp r15d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x141ef3ac8: add r8d, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x141ef3ace: and esi, edx
    *(bytes<0>*)<sym> = t606;

    // 0x141ef3ad0: sub r8d, eax
    *(bytes<0>*)<sym> = t607;

    // 0x141ef3ad3: sub r8d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x141ef3ad6: and edx, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x141ef3ae8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t610;
    *(uint8_t*)0x7fff001fedbe = t611;
    *(uint8_t*)0x7fff001fedbd = t612;
    *(uint8_t*)0x7fff001fedbc = t613;
    *(uint8_t*)0x7fff001fedbb = t614;
    *(uint8_t*)0x7fff001fedba = t615;
    *(uint8_t*)0x7fff001fedb9 = t616;
    *(uint64_t*)0x7fff001fedb8 = v6633;

    // 0x141ef3aec: mov r8d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x141ef3aef: or r8d, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x141ef3af4: cmp r9d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x141ef3afa: add r14d, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x141ef3b00: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t621;

    // 0x141ef3b0b: and r9d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x141ef3b0e: or r9d, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x141ef3b13: cmp edx, esi
    *(bytes<0>*)<sym> = t624;

    // 0x141ef3b20: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t625;
    *(uint8_t*)0x7fff001fee46 = t626;
    *(uint8_t*)0x7fff001fee45 = t627;
    *(uint8_t*)0x7fff001fee44 = t628;
    *(uint8_t*)0x7fff001fee43 = t629;
    *(uint8_t*)0x7fff001fee42 = t630;
    *(uint8_t*)0x7fff001fee41 = t631;
    *(uint64_t*)0x7fff001fee40 = v6737;

    // 0x141ef3b23: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
    *(uint64_t*)0x7fff001fee48 = v6245;

    // 0x141ef3b2e: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t639;
    *(uint8_t*)0x7fff001fee76 = t640;
    *(uint8_t*)0x7fff001fee75 = t641;
    *(uint8_t*)0x7fff001fee74 = t642;
    *(uint8_t*)0x7fff001fee73 = t643;
    *(uint8_t*)0x7fff001fee72 = t644;
    *(uint8_t*)0x7fff001fee71 = t645;
    *(uint64_t*)0x7fff001fee70 = v6761;

    // 0x141ef3b39: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t646;
    *(uint8_t*)0x7fff001feeee = t647;
    *(uint8_t*)0x7fff001feeed = t648;
    *(uint8_t*)0x7fff001feeec = t649;
    *(uint8_t*)0x7fff001feeeb = t650;
    *(uint8_t*)0x7fff001feeea = t651;
    *(uint8_t*)0x7fff001feee9 = t652;
    *(uint64_t*)0x7fff001feee8 = v6776;

    // 0x141ef3b43: add eax, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x141ef3b45: neg eax
    *(bytes<0>*)<sym> = t654;

    // 0x141ef3b49: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t655;

    // 0x141ef3b51: and edx, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x141ef3b53: or edx, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x141ef3b55: add edx, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x141ef3b5c: add eax, r13d
    *(bytes<0>*)<sym> = t659;

    // 0x141ef3b5f: add eax, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x141ef3b62: sub eax, edx
    *(bytes<0>*)<sym> = t661;

    // 0x141ef3b8d: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t662;
    *(uint8_t*)0x7fff001fef2e = t663;
    *(uint8_t*)0x7fff001fef2d = t664;
    *(uint8_t*)0x7fff001fef2c = t665;
    *(uint8_t*)0x7fff001fef2b = t666;
    *(uint8_t*)0x7fff001fef2a = t667;
    *(uint8_t*)0x7fff001fef29 = t668;
    *(uint64_t*)0x7fff001fef28 = v6918;

    // 0x141ef3bd3: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t669;
    *(uint8_t*)0x7fff001fef36 = t670;
    *(uint8_t*)0x7fff001fef35 = t671;
    *(uint8_t*)0x7fff001fef34 = t672;
    *(uint8_t*)0x7fff001fef33 = t673;
    *(uint8_t*)0x7fff001fef32 = t674;
    *(uint8_t*)0x7fff001fef31 = t675;
    *(uint64_t*)0x7fff001fef30 = v7012;

    // 0x141ef3bfd: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t676;
    *(uint8_t*)0x7fff001fef96 = t677;
    *(uint8_t*)0x7fff001fef95 = t678;
    *(uint8_t*)0x7fff001fef94 = t679;
    *(uint8_t*)0x7fff001fef93 = t680;
    *(uint8_t*)0x7fff001fef92 = t681;
    *(uint8_t*)0x7fff001fef91 = t682;
    *(uint64_t*)0x7fff001fef90 = v7049;

    // 0x141ef3c79: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t510;

    // 0x141ef3c7f: and edx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t683;

    // 0x141ef3c89: and eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t684;

    // 0x141ef3c8f: and eax, edx
    *(bytes<0>*)<sym> = t685;

    // 0x141ef3c98: or eax, r12d
    *(bytes<0>*)<sym> = t686;

    // 0x141ef3cb2: movzx eax, al
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x141ef3cbc: and eax, edx
    *(bytes<0>*)<sym> = t689;

    // 0x141ef3ccb: or eax, edx
    *(bytes<0>*)<sym> = t690;

    // 0x141ef3d1b: mov qword ptr [r13 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t691;
    *(uint8_t*)0x7fff001fefae = t692;
    *(uint8_t*)0x7fff001fefad = t693;
    *(uint8_t*)0x7fff001fefac = t694;
    *(uint8_t*)0x7fff001fefab = t695;
    *(uint8_t*)0x7fff001fefaa = t696;
    *(uint8_t*)0x7fff001fefa9 = t697;
    *(uint64_t*)0x7fff001fefa8 = v7378;

    // 0x141ef3d22: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t698;
    *(uint8_t*)0x7fff001fefa6 = t699;
    *(uint8_t*)0x7fff001fefa5 = t700;
    *(uint8_t*)0x7fff001fefa4 = t701;
    *(uint8_t*)0x7fff001fefa3 = t702;
    *(uint8_t*)0x7fff001fefa2 = t703;
    *(uint8_t*)0x7fff001fefa1 = t704;
    *(uint64_t*)0x7fff001fefa0 = v7370;

    // 0x141ef3d95: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v7503;

    // 0x141ef3ddd: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t712;
    *(uint8_t*)0x7fff001fefde = t713;
    *(uint8_t*)0x7fff001fefdd = t714;
    *(uint8_t*)0x7fff001fefdc = t715;
    *(uint8_t*)0x7fff001fefdb = t716;
    *(uint8_t*)0x7fff001fefda = t717;
    *(uint8_t*)0x7fff001fefd9 = t718;
    *(uint64_t*)0x7fff001fefd8 = v7578;

    // 0x1403be765: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x1403be76a;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t719;

    // 0x1403be772: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x1403be776;

    // 0x54111c6562816fbd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t720;
    *(uint8_t*)0x54111c6562816fbd = t720;

    // 0x54111c6562816fbf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t721;
    *(uint8_t*)0x54111c6562816fbd = t721;

    // 0x54111c6562816fc1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t722;
    *(uint8_t*)0x54111c6562816fbd = t722;

    // 0x54111c6562816fc3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t723;
    *(uint8_t*)0x54111c6562816fbd = t723;

    // 0x54111c6562816fc5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t724;
    *(uint8_t*)0x54111c6562816fbd = t724;

    // 0x54111c6562816fc7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t725;
    *(uint8_t*)0x54111c6562816fbd = t725;

    // 0x54111c6562816fc9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t726;
    *(uint8_t*)0x54111c6562816fbd = t726;

    // 0x54111c6562816fcb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t727;
    *(uint8_t*)0x54111c6562816fbd = t727;

    // 0x54111c6562816fcd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t728;
    *(uint8_t*)0x54111c6562816fbd = t728;

    // 0x54111c6562816fcf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t729;
    *(uint8_t*)0x54111c6562816fbd = t729;

    // 0x54111c6562816fd1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t730;
    *(uint8_t*)0x54111c6562816fbd = t730;

    // 0x54111c6562816fd3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t731;
    *(uint8_t*)0x54111c6562816fbd = t731;

    // 0x54111c6562816fd5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t732;
    *(uint8_t*)0x54111c6562816fbd = t732;

    // 0x54111c6562816fd7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t733;
    *(uint8_t*)0x54111c6562816fbd = t733;

    // 0x54111c6562816fd9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t734;
    *(uint8_t*)0x54111c6562816fbd = t734;

    // 0x54111c6562816fdb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t735;
    *(uint8_t*)0x54111c6562816fbd = t735;

    // 0x54111c6562816fdd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t736;
    *(uint8_t*)0x54111c6562816fbd = t736;

    // 0x54111c6562816fdf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t737;
    *(uint8_t*)0x54111c6562816fbd = t737;

    // 0x54111c6562816fe1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t738;
    *(uint8_t*)0x54111c6562816fbd = t738;

    // 0x54111c6562816fe3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t739;
    *(uint8_t*)0x54111c6562816fbd = t739;

    // 0x54111c6562816fe5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t740;
    *(uint8_t*)0x54111c6562816fbd = t740;

    // 0x54111c6562816fe7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t741;
    *(uint8_t*)0x54111c6562816fbd = t741;

    // 0x54111c6562816fe9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t742;
    *(uint8_t*)0x54111c6562816fbd = t742;

    // 0x54111c6562816feb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t743;
    *(uint8_t*)0x54111c6562816fbd = t743;

    // 0x54111c6562816fed: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t744;
    *(uint8_t*)0x54111c6562816fbd = t744;

    // 0x54111c6562816fef: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t745;
    *(uint8_t*)0x54111c6562816fbd = t745;

    // 0x54111c6562816ff1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t746;
    *(uint8_t*)0x54111c6562816fbd = t746;

    // 0x54111c6562816ff3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t747;
    *(uint8_t*)0x54111c6562816fbd = t747;

    // 0x54111c6562816ff5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t748;
    *(uint8_t*)0x54111c6562816fbd = t748;

    // 0x54111c6562816ff7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t749;
    *(uint8_t*)0x54111c6562816fbd = t749;

    // 0x54111c6562816ff9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t750;
    *(uint8_t*)0x54111c6562816fbd = t750;

    // 0x54111c6562816ffb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t751;
    *(uint8_t*)0x54111c6562816fbd = t751;

    // 0x54111c6562816ffd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t752;
    *(uint8_t*)0x54111c6562816fbd = t752;

    // 0x54111c6562816fff: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t753;
    *(uint8_t*)0x54111c6562816fbd = t753;

    // 0x54111c6562817001: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t754;
    *(uint8_t*)0x54111c6562816fbd = t754;

    // 0x54111c6562817003: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t755;
    *(uint8_t*)0x54111c6562816fbd = t755;

    // 0x54111c6562817005: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t756;
    *(uint8_t*)0x54111c6562816fbd = t756;

    // 0x54111c6562817007: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t757;
    *(uint8_t*)0x54111c6562816fbd = t757;

    // 0x54111c6562817009: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t758;
    *(uint8_t*)0x54111c6562816fbd = t758;

    // 0x54111c656281700b: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t759;
    *(uint8_t*)0x54111c6562816fbd = t759;

    // 0x54111c656281700d: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t760;
    *(uint8_t*)0x54111c6562816fbd = t760;

    // 0x54111c656281700f: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t761;
    *(uint8_t*)0x54111c6562816fbd = t761;

    // 0x54111c6562817011: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t762;
    *(uint8_t*)0x54111c6562816fbd = t762;
```

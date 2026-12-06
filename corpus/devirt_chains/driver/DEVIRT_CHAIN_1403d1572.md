# Devirtualized pseudocode — chain driver_1403d1572

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d1572` |
| seed | `0x4d2a4cec6adcaa5c` |
| insns_emulated | `3737` |
| expected_insns | `1182` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce0d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 6337 |
| stmts after lifting | 2540 |
| constant-only writes before fold | 1142 |
| constant-only writes after fold  | 1142 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 584 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce0f
```

## CSE common sub-expressions

```
    t1 = (v2848 * v2818)
    t2 = (v2918 * v2818)
    t3 = (v2920 + v2795)
    t4 = (v2937 + 0xfffffffffffffeb0)
    t5 = (v2939 - v2867)
    t6 = (v2955 + v2947)
    t7 = (v2867 + v2850)
    t8 = (v2982 + v2978)
    t9 = (v3286 - v2924)
   t10 = (v3078 + v3288)
   t11 = zext<?>(v3838)
   t12 = zext<?>(v3852)
   t13 = zext<?>(v3879)
   t14 = zext<?>(v3884)
   t15 = zext<?>(v3899)
   t16 = zext<?>(v3908)
   t17 = (v3823 >> 0x2c)
   t18 = (v3825 >> 0x16)
   t19 = zext<?>(v3951)
   t20 = zext<?>(v3954)
   t21 = zext<?>(v3980)
   t22 = zext<?>(v4000)
   t23 = concat(0x0, (((~(v4017) & ~(v4021)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4043)
   t25 = zext<?>(v4046)
   t26 = zext<?>(v4063)
   t27 = zext<?>(v4074)
   t28 = concat(0x0, (((~(v4091) & ~(v4095)) == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((v4111 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4115)
   t31 = zext<?>(v4123)
   t32 = zext<?>(v4170)
   t33 = zext<?>(v4187)
   t34 = zext<?>(v4198)
   t35 = zext<?>(v4209)
   t36 = concat(0x0, ((v4226 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4234)
   t38 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4253)
   t40 = (v4263 >> 0x2c)
   t41 = zext<?>(v4272)
   t42 = zext<?>(v4281)
   t43 = zext<?>(v4290)
   t44 = zext<?>(v4298)
   t45 = (v4306 >> 0x16)
   t46 = concat(0x0, (((~(v4328) & ~(v4332)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4336)
   t48 = zext<?>(v4353)
   t49 = concat(0x0, (((~(v4370) & ~(v4374)) == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v4390 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4394)
   t52 = zext<?>(v4402)
   t53 = zext<?>(v4410)
   t54 = zext<?>(v4419)
   t55 = zext<?>(v4427)
   t56 = concat(extract<63:8>(v4435), (extract<7:0>(v4427) & extract<7:0>(v4298)))
   t57 = concat(extract<63:8>(v4435), ((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298)))
   t58 = (v4064 << 0x16)
   t59 = (v4001 | v4451)
   t60 = (v4188 << 0x2c)
   t61 = (v4458 & v4472)
   t62 = (v4474 | v4465)
   t63 = (v4490 ^ v4488)
   t64 = (v4492 * v4488)
   t65 = (v4503 >> 0x3c)
   t66 = (v4512 >> 0x20)
   t67 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t68 = (v4530 ^ v4528)
   t69 = (v4532 * v4528)
   t70 = (v4543 >> 0x3c)
   t71 = (v4552 >> 0x20)
   t72 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t73 = (v4521 ^ v4499)
   t74 = (v4568 * v4488)
   t75 = (v4561 ^ v4539)
   t76 = (v4579 * v4528)
   t77 = (v4586 ^ v4575)
   t78 = (v4597 ^ v4590)
   t79 = (v4608 ^ v4606)
   t80 = (v4610 * v4606)
   t81 = (v4621 >> 0x3c)
   t82 = (v4630 >> 0x20)
   t83 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t84 = (v4639 ^ v4617)
   t85 = (v4646 * v4606)
   t86 = (v4653 ^ v4575)
   t87 = (v4664 ^ v4657)
   t88 = (v4666 | v4599)
   t89 = (v4481 ^ v4680)
   t90 = (v4682 * v4680)
   t91 = (v4693 >> 0x3c)
   t92 = (v4702 >> 0x20)
   t93 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t94 = (v4711 ^ v4689)
   t95 = (v4718 * v4680)
   t96 = (v4725 ^ v4575)
   t97 = (v4736 ^ v4729)
   t98 = (v4738 | v4673)
   t99 = zext<?>(v4754)
  t100 = concat(0x0, ((v4750 == 0) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v4435), ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298))))
  t102 = concat(0x0, (((v4750 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298)))))
  t103 = concat(extract<63:8>(v4428), (extract<7:0>(v4427) & (((v4750 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298))))))
  t104 = concat(extract<63:8>(v4428), ((extract<7:0>(v4427) & (((v4750 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298))))) ^ (((v4750 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298))))))
  t105 = zext<?>(v4814)
  t106 = zext<?>(v4819)
  t107 = zext<?>(v4835)
  t108 = zext<?>(v4842)
  t109 = zext<?>(v4850)
  t110 = zext<?>(v4859)
  t111 = zext<?>(v4920)
  t112 = zext<?>(v4929)
  t113 = concat(0x0, ((v4957 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4965)
  t115 = zext<?>(v5028)
  t116 = zext<?>(v5592)
  t117 = zext<?>(v5601)
  t118 = (v5842 ^ v5838)
  t119 = (v5844 * v5838)
  t120 = (v5855 >> 0x3c)
  t121 = (v5864 >> 0x20)
  t122 = (v5866 >> (zext<64>(extract<7:0>(v5857)) & 0x3f))
  t123 = (v5873 ^ v5851)
  t124 = (v5890 * v5838)
  t125 = (v5903 ^ v5901)
  t126 = (v5907 * v5901)
  t127 = (v5918 >> 0x3c)
  t128 = (v5927 >> 0x20)
  t129 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t130 = (v5936 ^ v5914)
  t131 = (v5943 * v5901)
  t132 = (v5897 ^ v5950)
  t133 = (v5961 ^ v5954)
  t134 = (v5985 ^ v5983)
  t135 = (v5987 * v5983)
  t136 = (v5998 >> 0x3c)
  t137 = (v6007 >> 0x20)
  t138 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t139 = (v6016 ^ v5994)
  t140 = (v6023 * v5983)
  t141 = (v6030 ^ v5950)
  t142 = (v6041 ^ v6034)
  t143 = (v6043 | v5970)
  t144 = concat(0x0, ((v6073 == 1) ? 0x1 : 0x0))
  t145 = (v6079 ^ v6077)
  t146 = (v6081 * v6077)
  t147 = (v6092 >> 0x3c)
  t148 = (v6101 >> 0x20)
  t149 = (v6105 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
  t150 = zext<?>(v6130)
  t151 = zext<?>(v6133)
  t152 = (v6112 ^ v6103)
  t153 = (v6142 * v6077)
  t154 = (v6149 ^ v5950)
  t155 = (v6160 ^ v6153)
  t156 = concat(0x0, ((v6167 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6184)
  t158 = zext<?>(v6192)
  t159 = (v6217 ^ v6213)
  t160 = (v6219 * v6213)
  t161 = (v6230 >> 0x3c)
  t162 = (v6239 >> 0x20)
  t163 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
  t164 = (v6248 ^ v6226)
  t165 = (v6264 ^ v6262)
  t166 = (v6266 * v6262)
  t167 = (v6277 >> 0x3c)
  t168 = (v6286 >> 0x20)
  t169 = (v6288 >> (zext<64>(extract<7:0>(v6279)) & 0x3f))
  t170 = (v6255 * v6213)
  t171 = (v6295 ^ v6273)
  t172 = (v6306 * v6262)
  t173 = (v6313 ^ v6302)
  t174 = (v6326 ^ v6324)
  t175 = (v6328 * v6324)
  t176 = (v6339 >> 0x3c)
  t177 = (v6348 >> 0x20)
  t178 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
  t179 = (v6364 ^ v6317)
  t180 = (v6357 ^ v6335)
  t181 = (v6384 * v6324)
  t182 = (v6391 ^ v6302)
  t183 = (v6402 ^ v6395)
  t184 = (v5882 * v6200)
  t185 = (v6450 - v6422)
  t186 = (v6366 | v6404)
  t187 = concat(extract<63:8>(v6200), ((v6469 == 1) ? 0x1 : 0x0))
  t188 = (v6475 ^ v6473)
  t189 = (v6477 * v6473)
  t190 = (v6488 >> 0x3c)
  t191 = (v6497 >> 0x20)
  t192 = (v6499 >> (zext<64>(extract<7:0>(v6490)) & 0x3f))
  t193 = (v6506 ^ v6484)
  t194 = (v6522 * v6473)
  t195 = concat(0x0, (0x1 & ((v6469 == 1) ? 0x1 : 0x0)))
  t196 = (v6529 ^ v6302)
  t197 = (v6547 ^ v6540)
  t198 = concat(0x0, ((v6561 == 1) ? 0x1 : 0x0))
  t199 = (v6580 ^ v6578)
  t200 = (v6582 * v6578)
  t201 = (v6593 >> 0x3c)
  t202 = (v6602 >> 0x20)
  t203 = (v6604 >> (zext<64>(extract<7:0>(v6595)) & 0x3f))
  t204 = zext<?>(v6619)
  t205 = zext<?>(v6622)
  t206 = (v6611 ^ v6589)
  t207 = (v6641 * v6578)
  t208 = (v6648 ^ v6302)
  t209 = (v6460 + v6422)
  t210 = (v6652 - v6659)
  t211 = (v6675 + v6667)
  t212 = (v6677 * v6623)
  t213 = (v6685 + v6659)
  t214 = (v6720 ^ v6716)
  t215 = (v6722 * v6716)
  t216 = (v6733 >> 0x3c)
  t217 = (v6742 >> 0x20)
  t218 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
  t219 = (v6760 ^ v6758)
  t220 = (v6764 * v6758)
  t221 = (v6775 >> 0x3c)
  t222 = (v6784 >> 0x20)
  t223 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
  t224 = (v6751 ^ v6729)
  t225 = (v6800 * v6716)
  t226 = (v6793 ^ v6771)
  t227 = (v6811 * v6758)
  t228 = (v6818 ^ v6807)
  t229 = (v6829 ^ v6822)
  t230 = (v6840 ^ v6838)
  t231 = (v6842 * v6838)
  t232 = (v6853 >> 0x3c)
  t233 = (v6862 >> 0x20)
  t234 = (v6864 >> (zext<64>(extract<7:0>(v6855)) & 0x3f))
  t235 = (v6871 ^ v6849)
  t236 = (v6878 * v6838)
  t237 = (v6885 ^ v6807)
  t238 = (v6896 ^ v6889)
  t239 = (v6907 ^ v6905)
  t240 = (v6911 * v6905)
  t241 = (v6922 >> 0x3c)
  t242 = (v6931 >> 0x20)
  t243 = (v6933 >> (zext<64>(extract<7:0>(v6924)) & 0x3f))
  t244 = (v6898 | v6831)
  t245 = (v6940 ^ v6918)
  t246 = (v6954 * v6905)
  t247 = (v6961 ^ v6807)
  t248 = (v6972 ^ v6965)
  t249 = (v6990 - v6708)
  t250 = (v6974 | v6947)
  t251 = concat(0x0, ((v7029 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7033)
  t253 = (v7054 ^ v7052)
  t254 = (v7056 * v7052)
  t255 = (v7067 >> 0x3c)
  t256 = (v7076 >> 0x20)
  t257 = (v7078 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
  t258 = (v7085 ^ v7063)
  t259 = (v7092 * v7052)
  t260 = (v7099 ^ v6807)
  t261 = (v7121 - v6708)
  t262 = (v7123 - v7013)
  t263 = (v7139 + v7131)
  t264 = (v7153 ^ v7149)
  t265 = (v7155 * v7149)
  t266 = (v7166 >> 0x3c)
  t267 = (v7175 >> 0x20)
  t268 = (v7177 >> (zext<64>(extract<7:0>(v7168)) & 0x3f))
  t269 = (v7193 ^ v7191)
  t270 = (v7195 * v7191)
  t271 = (v7206 >> 0x3c)
  t272 = (v7215 >> 0x20)
  t273 = (v7217 >> (zext<64>(extract<7:0>(v7208)) & 0x3f))
  t274 = (v7184 ^ v7162)
  t275 = (v7231 * v7149)
  t276 = (v7224 ^ v7202)
  t277 = (v7242 * v7191)
  t278 = (v7238 ^ v7249)
  t279 = (v7260 ^ v7253)
  t280 = (v7271 ^ v7269)
  t281 = (v7273 * v7269)
  t282 = (v7284 >> 0x3c)
  t283 = (v7293 >> 0x20)
  t284 = (v7295 >> (zext<64>(extract<7:0>(v7286)) & 0x3f))
  t285 = (v7302 ^ v7280)
  t286 = (v7309 * v7269)
  t287 = (v7316 ^ v7249)
  t288 = (v7327 ^ v7320)
  t289 = (v7338 ^ v7336)
  t290 = (v7340 * v7336)
  t291 = (v7351 >> 0x3c)
  t292 = (v7360 >> 0x20)
  t293 = (v7362 >> (zext<64>(extract<7:0>(v7353)) & 0x3f))
  t294 = (v7329 | v7262)
  t295 = (v7369 ^ v7347)
  t296 = (v7383 * v7336)
  t297 = (v7390 ^ v7249)
  t298 = (v7401 ^ v7394)
  t299 = (v7141 * v7034)
  t300 = (v7013 + v7410)
  t301 = (v7414 + v6708)
  t302 = (v7437 - v7416)
  t303 = (v7416 + v2805)
  t304 = (v7447 + v7468)
  t305 = (v7403 | v7376)
  t306 = concat(0x0, ((v7492 == 1) ? 0x1 : 0x0))
  t307 = (v7498 ^ v7496)
  t308 = (v7500 * v7496)
  t309 = (v7511 >> 0x3c)
  t310 = (v7520 >> 0x20)
  t311 = (v7522 >> (zext<64>(extract<7:0>(v7513)) & 0x3f))
  t312 = zext<?>(v7536)
  t313 = (v7529 ^ v7507)
  t314 = (v7555 * v7496)
  t315 = (v7562 ^ v7249)
  t316 = (v7566 - v6708)
  t317 = (v7573 - v7013)
  t318 = (v7581 - v7410)
  t319 = (v7589 - v7468)
  t320 = (v7605 + v7597)
  t321 = (v7607 * v7537)
  t322 = (v7615 + v7472)
  t323 = zext<?>(v7655)
  t324 = zext<?>(v7658)
  t325 = zext<?>(v7666)
  t326 = zext<?>(v7677)
  t327 = zext<?>(v7682)
  t328 = zext<?>(v7690)
  t329 = zext<?>(v7699)
  t330 = zext<?>(v7702)
  t331 = zext<?>(v7711)
  t332 = (v7721 >> 0x16)
  t333 = (v7730 >> 0x15)
  t334 = zext<?>(v7739)
  t335 = concat(0x0, ((v7756 == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, (((~(v7773) & ~(v7777)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v7798)
  t338 = zext<?>(v7809)
  t339 = zext<?>(v7814)
  t340 = zext<?>(v7822)
  t341 = zext<?>(v7831)
  t342 = zext<?>(v7840)
  t343 = (v7832 << 0x16)
  t344 = (v7712 | v7848)
  t345 = (v7862 >> 0x2c)
  t346 = (v7151 >> 0x2b)
  t347 = zext<?>(v7878)
  t348 = concat(0x0, ((v7898 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v7902)
  t350 = concat(0x0, ((v7919 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v7927)
  t352 = concat(0x0, (((~(v7944) & ~(v7948)) == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v7959)
  t354 = concat(0x0, ((v7966 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v7970)
  t356 = zext<?>(v7978)
  t357 = zext<?>(v7986)
  t358 = zext<?>(v7995)
  t359 = zext<?>(v8004)
  t360 = (v7855 & v8013)
  t361 = zext<?>(v8033)
  t362 = (v8036 << 0x2c)
  t363 = (v8038 | v8015)
  t364 = (v8045 >> 0x2e)
  t365 = (v8054 + v3288)
  t366 = (v8086 | v6432)
  t367 = (v8078 * v6193)
  t368 = (v8101 | v8103)
  t369 = (v8123 | v8105)
  t370 = (v8145 - v8095)
  t371 = (v8147 * v8138)
  t372 = (v8159 - v8095)
  t373 = (v8095 + v2818)
  t374 = (v8161 - v8155)
  t375 = (v8169 + v8155)
  t376 = (v8193 + v8185)
  t377 = (v8205 | v8207)
  t378 = (v8177 * v8209)
  t379 = (v8195 + v8216)
  t380 = (v8251 - v8243)
  t381 = (v8261 + v8253)
  t382 = (v8271 | v5963)
  t383 = (v8273 | v6043)
  t384 = concat(0x0, ((v8299 == 0) ? 0x1 : 0x0))
  t385 = (v8280 | v8103)
  t386 = (v8335 | v8328)
  t387 = (v8337 | v8203)
  t388 = (v8263 * v8351)
  t389 = (v8360 + v8368)
  t390 = (v8386 * v8209)
  t391 = (v8328 | v8203)
  t392 = (v8413 | v6366)
  t393 = (v8428 - v8430)
  t394 = (v8415 | v6404)
  t395 = concat(extract<63:8>(v8380), ((v8454 == 0) ? 0x1 : 0x0))
  t396 = concat(extract<63:8>(v8380), (((v8454 == 0) ? 0x1 : 0x0) & 0xe8))
  t397 = zext<?>(v8521)
  t398 = (v8522 | v8406)
  t399 = (v8524 * v8432)
  t400 = (v8531 + v8430)
  t401 = zext<?>(v8554)
  t402 = zext<?>(v8562)
  t403 = zext<?>(v8571)
  t404 = zext<?>(v8574)
  t405 = (v8575 << 0x2c)
  t406 = (v8583 + v8015)
  t407 = (v8598 - v8590)
  t408 = (v8600 * v8351)
  t409 = (v8608 + v8590)
  t410 = (v8642 * v8650)
  t411 = (v8656 + v8652)
  t412 = (v8693 + v8679)
  t413 = (v8695 - v8689)
  t414 = (v8711 + v8703)
  t415 = (v8713 * v7034)
  t416 = (v8735 + v8721)
  t417 = (v8762 * v8764)
  t418 = (v8770 * v8764)
  t419 = (v8776 + v8772)
  t420 = (v8778 * v8088)
  t421 = (v8772 - v8786)
  t422 = (v8798 + v8790)
  t423 = (v8800 * v8650)
  t424 = (v8790 - v8808)
  t425 = (v8820 + v8812)
  t426 = (v8822 * v8209)
  t427 = (v8766 + v8679)
  t428 = (v8834 + v8786)
  t429 = (v8842 + v8808)
  t430 = (v8850 + v8830)
  t431 = (v8866 + v8858)
  t432 = (v8868 + v7619)
  t433 = extract<63:56>(v2048)
  t434 = extract<55:48>(v2048)
  t435 = extract<47:40>(v2048)
  t436 = extract<39:32>(v2048)
  t437 = extract<31:24>(v2048)
  t438 = extract<23:16>(v2048)
  t439 = extract<15:8>(v2048)
  t440 = extract<63:56>(v2050)
  t441 = extract<55:48>(v2050)
  t442 = extract<47:40>(v2050)
  t443 = extract<39:32>(v2050)
  t444 = extract<31:24>(v2050)
  t445 = extract<23:16>(v2050)
  t446 = extract<15:8>(v2050)
  t447 = extract<63:56>(v2054)
  t448 = extract<55:48>(v2054)
  t449 = extract<47:40>(v2054)
  t450 = extract<39:32>(v2054)
  t451 = extract<31:24>(v2054)
  t452 = extract<23:16>(v2054)
  t453 = extract<15:8>(v2054)
  t454 = extract<63:56>(v2058)
  t455 = extract<55:48>(v2058)
  t456 = extract<47:40>(v2058)
  t457 = extract<39:32>(v2058)
  t458 = extract<31:24>(v2058)
  t459 = extract<23:16>(v2058)
  t460 = extract<15:8>(v2058)
  t461 = extract<63:56>(v2056)
  t462 = extract<55:48>(v2056)
  t463 = extract<47:40>(v2056)
  t464 = extract<39:32>(v2056)
  t465 = extract<31:24>(v2056)
  t466 = extract<23:16>(v2056)
  t467 = extract<15:8>(v2056)
  t468 = extract<63:56>(v2051)
  t469 = extract<55:48>(v2051)
  t470 = extract<47:40>(v2051)
  t471 = extract<39:32>(v2051)
  t472 = extract<31:24>(v2051)
  t473 = extract<23:16>(v2051)
  t474 = extract<15:8>(v2051)
  t475 = extract<63:56>(v2053)
  t476 = extract<55:48>(v2053)
  t477 = extract<47:40>(v2053)
  t478 = extract<39:32>(v2053)
  t479 = extract<31:24>(v2053)
  t480 = extract<23:16>(v2053)
  t481 = extract<15:8>(v2053)
  t482 = extract<63:56>(v2055)
  t483 = extract<55:48>(v2055)
  t484 = extract<47:40>(v2055)
  t485 = extract<39:32>(v2055)
  t486 = extract<31:24>(v2055)
  t487 = extract<23:16>(v2055)
  t488 = extract<15:8>(v2055)
  t489 = extract<63:56>(v2057)
  t490 = extract<55:48>(v2057)
  t491 = extract<47:40>(v2057)
  t492 = extract<39:32>(v2057)
  t493 = extract<31:24>(v2057)
  t494 = extract<23:16>(v2057)
  t495 = extract<15:8>(v2057)
  t496 = extract<63:56>(v2403)
  t497 = extract<55:48>(v2403)
  t498 = extract<47:40>(v2403)
  t499 = extract<39:32>(v2403)
  t500 = extract<31:24>(v2403)
  t501 = extract<23:16>(v2403)
  t502 = extract<15:8>(v2403)
  t503 = extract<63:56>(v2059)
  t504 = extract<55:48>(v2059)
  t505 = extract<47:40>(v2059)
  t506 = extract<39:32>(v2059)
  t507 = extract<31:24>(v2059)
  t508 = extract<23:16>(v2059)
  t509 = extract<15:8>(v2059)
  t510 = extract<63:56>(v2049)
  t511 = extract<55:48>(v2049)
  t512 = extract<47:40>(v2049)
  t513 = extract<39:32>(v2049)
  t514 = extract<31:24>(v2049)
  t515 = extract<23:16>(v2049)
  t516 = extract<15:8>(v2049)
  t517 = extract<63:56>(v2820)
  t518 = extract<55:48>(v2820)
  t519 = extract<47:40>(v2820)
  t520 = extract<39:32>(v2820)
  t521 = extract<31:24>(v2820)
  t522 = extract<23:16>(v2820)
  t523 = extract<15:8>(v2820)
  t524 = extract<63:56>(v2833)
  t525 = extract<55:48>(v2833)
  t526 = extract<47:40>(v2833)
  t527 = extract<39:32>(v2833)
  t528 = extract<31:24>(v2833)
  t529 = extract<23:16>(v2833)
  t530 = extract<15:8>(v2833)
  t531 = extract<63:56>(v2850)
  t532 = extract<55:48>(v2850)
  t533 = extract<47:40>(v2850)
  t534 = extract<39:32>(v2850)
  t535 = extract<31:24>(v2850)
  t536 = extract<23:16>(v2850)
  t537 = extract<15:8>(v2850)
  t538 = extract<63:56>(v2818)
  t539 = extract<55:48>(v2818)
  t540 = extract<47:40>(v2818)
  t541 = extract<39:32>(v2818)
  t542 = extract<31:24>(v2818)
  t543 = extract<23:16>(v2818)
  t544 = extract<15:8>(v2818)
  t545 = extract<63:56>(v3013)
  t546 = extract<55:48>(v3013)
  t547 = extract<47:40>(v3013)
  t548 = extract<39:32>(v3013)
  t549 = extract<31:24>(v3013)
  t550 = extract<23:16>(v3013)
  t551 = extract<15:8>(v3013)
  t552 = extract<63:56>(v3026)
  t553 = extract<55:48>(v3026)
  t554 = extract<47:40>(v3026)
  t555 = extract<39:32>(v3026)
  t556 = extract<31:24>(v3026)
  t557 = extract<23:16>(v3026)
  t558 = extract<15:8>(v3026)
  t559 = extract<63:56>(v3039)
  t560 = extract<55:48>(v3039)
  t561 = extract<47:40>(v3039)
  t562 = extract<39:32>(v3039)
  t563 = extract<31:24>(v3039)
  t564 = extract<23:16>(v3039)
  t565 = extract<15:8>(v3039)
  t566 = extract<63:56>(v3052)
  t567 = extract<55:48>(v3052)
  t568 = extract<47:40>(v3052)
  t569 = extract<39:32>(v3052)
  t570 = extract<31:24>(v3052)
  t571 = extract<23:16>(v3052)
  t572 = extract<15:8>(v3052)
  t573 = extract<63:56>(v3288)
  t574 = extract<55:48>(v3288)
  t575 = extract<47:40>(v3288)
  t576 = extract<39:32>(v3288)
  t577 = extract<31:24>(v3288)
  t578 = extract<23:16>(v3288)
  t579 = extract<15:8>(v3288)
  t580 = extract<63:56>(v3307)
  t581 = extract<55:48>(v3307)
  t582 = extract<47:40>(v3307)
  t583 = extract<39:32>(v3307)
  t584 = extract<31:24>(v3307)
  t585 = extract<23:16>(v3307)
  t586 = extract<15:8>(v3307)
  t587 = extract<63:56>(v3617)
  t588 = extract<55:48>(v3617)
  t589 = extract<47:40>(v3617)
  t590 = extract<39:32>(v3617)
  t591 = extract<31:24>(v3617)
  t592 = extract<23:16>(v3617)
  t593 = extract<15:8>(v3617)
  t594 = extract<31:0>(v3815)
  t595 = (extract<31:0>(v3815) - 0x2)
  t596 = extract<31:0>((v3617 + v3716))
  t597 = (v3879 & 0x3fffff)
  t598 = extract<31:24>(v3884)
  t599 = extract<23:16>(v3884)
  t600 = extract<15:8>(v3884)
  t601 = (v3879 - 0xf5e51457)
  t602 = (v3899 + 0x6e65)
  t603 = extract<63:56>(v3909)
  t604 = extract<55:48>(v3909)
  t605 = extract<47:40>(v3909)
  t606 = extract<39:32>(v3909)
  t607 = extract<31:24>(v3908)
  t608 = extract<23:16>(v3908)
  t609 = extract<15:8>(v3908)
  t610 = extract<31:0>(v3944)
  t611 = (v3951 & 0x3fffff)
  t612 = (v3838 & 0x3fffff)
  t613 = (v3852 & 0x3fffff)
  t614 = (v3980 - v4000)
  t615 = extract<31:0>(v4023)
  t616 = (v4043 - 0x1)
  t617 = (extract<31:0>(v3944) + v4046)
  t618 = (v4063 & 0x3fffff)
  t619 = (v3954 - v4074)
  t620 = (v4046 & 0x3fffff)
  t621 = (extract<31:0>(v4113) & extract<31:0>(v4023))
  t622 = (v4115 | extract<31:0>(v4097))
  t623 = (v4123 + extract<31:0>(v3928))
  t624 = (v4170 - 0x1)
  t625 = (v3852 + 0xfffc)
  t626 = (v4198 & 0x3fffff)
  t627 = (v4209 - 0xfffc)
  t628 = extract<31:0>((v4064 + v4232))
  t629 = (v4234 & 0x3fffff)
  t630 = (extract<31:0>(v4251) & extract<31:0>(v4232))
  t631 = extract<31:0>(v4265)
  t632 = (v4253 + v4187)
  t633 = (v4281 >> 0x13)
  t634 = (v4290 & 0x1)
  t635 = (0x2 - v3884)
  t636 = (extract<31:0>(v4310) + extract<31:0>(v4334))
  t637 = (v4336 & 0x3fffff)
  t638 = -(v4353)
  t639 = (extract<31:0>(v4392) & extract<31:0>(v4334))
  t640 = (v4394 | extract<31:0>(v4376))
  t641 = (v4402 + v4272)
  t642 = (v4410 >> 0x13)
  t643 = (v4419 & 0x1)
  t644 = extract<31:0>((0x4 + (v4752 + v4308)))
  t645 = ((extract<7:0>(v4427) & (((v4750 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298))))) ^ (((v4750 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4427) & extract<7:0>(v4298)) ^ extract<7:0>(v4298)))))
  t646 = zext<?>(v4813)
  t647 = (v3908 * v4814)
  t648 = extract<63:56>(v4820)
  t649 = extract<55:48>(v4820)
  t650 = extract<47:40>(v4820)
  t651 = extract<39:32>(v4820)
  t652 = extract<31:24>(v4819)
  t653 = extract<23:16>(v4819)
  t654 = extract<15:8>(v4819)
  t655 = (v4754 * v4814)
  t656 = (v3884 >> 0xb)
  t657 = (v4842 + 0x7e1)
  t658 = (v4850 * v4814)
  t659 = (v4835 + 0x7fe)
  t660 = (v4920 & 0x7ff)
  t661 = extract<63:56>(v4930)
  t662 = extract<55:48>(v4930)
  t663 = extract<47:40>(v4930)
  t664 = extract<39:32>(v4930)
  t665 = extract<31:24>(v4929)
  t666 = extract<23:16>(v4929)
  t667 = extract<15:8>(v4929)
  t668 = (extract<15:0>(v4929) - 0x2)
  t669 = (extract<31:0>(v4963) + v4859)
  t670 = (v4965 << 0xb)
  t671 = (v4819 + 0xf5e51457)
  t672 = (v5592 + 0xffff919b)
  t673 = extract<63:56>(v5963)
  t674 = extract<55:48>(v5963)
  t675 = extract<47:40>(v5963)
  t676 = extract<39:32>(v5963)
  t677 = extract<31:24>(v5963)
  t678 = extract<23:16>(v5963)
  t679 = extract<15:8>(v5963)
  t680 = extract<63:56>(v6043)
  t681 = extract<55:48>(v6043)
  t682 = extract<47:40>(v6043)
  t683 = extract<39:32>(v6043)
  t684 = extract<31:24>(v6043)
  t685 = extract<23:16>(v6043)
  t686 = extract<15:8>(v6043)
  t687 = extract<15:8>(v5601)
  t688 = extract<15:0>(v5601)
  t689 = extract<31:0>((v6128 + v5029))
  t690 = (v6130 + 0xfffff800)
  t691 = extract<63:56>(v6162)
  t692 = extract<55:48>(v6162)
  t693 = extract<47:40>(v6162)
  t694 = extract<39:32>(v6162)
  t695 = extract<31:24>(v6162)
  t696 = extract<23:16>(v6162)
  t697 = extract<15:8>(v6162)
  t698 = (extract<31:0>(v6182) & extract<31:0>(v6075))
  t699 = (v6184 | 0x1)
  t700 = extract<63:56>(v6193)
  t701 = extract<55:48>(v6193)
  t702 = extract<47:40>(v6193)
  t703 = extract<39:32>(v6193)
  t704 = extract<31:24>(v6192)
  t705 = extract<23:16>(v6192)
  t706 = extract<15:8>(v6192)
  t707 = extract<63:56>(v6366)
  t708 = extract<55:48>(v6366)
  t709 = extract<47:40>(v6366)
  t710 = extract<39:32>(v6366)
  t711 = extract<31:24>(v6366)
  t712 = extract<23:16>(v6366)
  t713 = extract<15:8>(v6366)
  t714 = extract<63:56>(v6404)
  t715 = extract<55:48>(v6404)
  t716 = extract<47:40>(v6404)
  t717 = extract<39:32>(v6404)
  t718 = extract<31:24>(v6404)
  t719 = extract<23:16>(v6404)
  t720 = extract<15:8>(v6404)
  t721 = extract<15:8>(v6133)
  t722 = extract<15:0>(v6133)
  t723 = extract<63:56>(v6556)
  t724 = extract<55:48>(v6556)
  t725 = extract<47:40>(v6556)
  t726 = extract<39:32>(v6556)
  t727 = extract<31:24>(v6556)
  t728 = extract<23:16>(v6556)
  t729 = extract<15:8>(v6556)
  t730 = (0x1 & ((v6469 == 1) ? 0x1 : 0x0))
  t731 = zext<?>(v6618)
  t732 = (extract<31:0>(v6576) & v6619)
  t733 = extract<63:56>(v6623)
  t734 = extract<55:48>(v6623)
  t735 = extract<47:40>(v6623)
  t736 = extract<39:32>(v6623)
  t737 = extract<31:24>(v6622)
  t738 = extract<23:16>(v6622)
  t739 = extract<15:8>(v6622)
  t740 = (0x1 & extract<31:0>(v7031))
  t741 = extract<63:56>(v7034)
  t742 = extract<55:48>(v7034)
  t743 = extract<47:40>(v7034)
  t744 = extract<39:32>(v7034)
  t745 = extract<31:24>(v7033)
  t746 = extract<23:16>(v7033)
  t747 = extract<15:8>(v7033)
  t748 = extract<63:56>(v7103)
  t749 = extract<55:48>(v7103)
  t750 = extract<47:40>(v7103)
  t751 = extract<39:32>(v7103)
  t752 = extract<31:24>(v7103)
  t753 = extract<23:16>(v7103)
  t754 = extract<15:8>(v7103)
  t755 = (extract<31:0>(v7494) & 0x1)
  t756 = extract<63:56>(v7537)
  t757 = extract<55:48>(v7537)
  t758 = extract<47:40>(v7537)
  t759 = extract<39:32>(v7537)
  t760 = extract<31:24>(v7536)
  t761 = extract<23:16>(v7536)
  t762 = extract<15:8>(v7536)
  t763 = extract<63:56>(v7619)
  t764 = extract<55:48>(v7619)
  t765 = extract<47:40>(v7619)
  t766 = extract<39:32>(v7619)
  t767 = extract<31:24>(v7619)
  t768 = extract<23:16>(v7619)
  t769 = extract<15:8>(v7619)
  t770 = extract<31:0>(v7151)
  t771 = (v7655 & 0x7376b)
  t772 = (v7658 + v7658)
  t773 = extract<31:0>((v7151 + v7675))
  t774 = (v7677 & 0x3fffff)
  t775 = -(v7666)
  t776 = extract<31:0>((v7151 + v7691))
  t777 = (v7699 + 0x27376b)
  t778 = (v7702 & 0x3fffff)
  t779 = (extract<31:0>(v7732) & 0x39d79)
  t780 = (v7682 - 0x27376b)
  t781 = (v7711 - v7682)
  t782 = (extract<31:0>(v7723) + extract<31:0>(v7762))
  t783 = extract<31:0>((v7799 + v7807))
  t784 = (v7809 & 0x3fffff)
  t785 = (v7809 - v7739)
  t786 = (v7822 - extract<31:0>(v7779))
  t787 = (0x3fffff & v7831)
  t788 = (extract<31:0>(v7871) & 0x47653)
  t789 = (v7798 & 0x3fffff)
  t790 = (extract<31:0>(v7900) & extract<31:0>(v7762))
  t791 = (v7814 - 0x21cebc)
  t792 = (extract<31:0>(v7925) | v7902)
  t793 = (v7840 - v7814)
  t794 = (v7739 + extract<31:0>(v7779))
  t795 = (extract<31:0>(v7968) & extract<31:0>(v7779))
  t796 = (v7970 | extract<31:0>(v7950))
  t797 = (v7978 + v7878)
  t798 = (v7927 + extract<31:0>(v7864))
  t799 = (v7995 - v7986)
  t800 = extract<63:56>(v8015)
  t801 = extract<55:48>(v8015)
  t802 = extract<47:40>(v8015)
  t803 = extract<39:32>(v8015)
  t804 = extract<31:24>(v8015)
  t805 = extract<23:16>(v8015)
  t806 = extract<15:8>(v8015)
  t807 = extract<31:0>((0xa3b29 + v8005))
  t808 = extract<63:56>(v8105)
  t809 = extract<55:48>(v8105)
  t810 = extract<47:40>(v8105)
  t811 = extract<39:32>(v8105)
  t812 = extract<31:24>(v8105)
  t813 = extract<23:16>(v8105)
  t814 = extract<15:8>(v8105)
  t815 = extract<63:56>(v8088)
  t816 = extract<55:48>(v8088)
  t817 = extract<47:40>(v8088)
  t818 = extract<39:32>(v8088)
  t819 = extract<31:24>(v8088)
  t820 = extract<23:16>(v8088)
  t821 = extract<15:8>(v8088)
  t822 = extract<63:56>(v8209)
  t823 = extract<55:48>(v8209)
  t824 = extract<47:40>(v8209)
  t825 = extract<39:32>(v8209)
  t826 = extract<31:24>(v8209)
  t827 = extract<23:16>(v8209)
  t828 = extract<15:8>(v8209)
  t829 = extract<63:56>(v8458)
  t830 = extract<55:48>(v8458)
  t831 = extract<47:40>(v8458)
  t832 = extract<39:32>(v8458)
  t833 = extract<31:24>(v8458)
  t834 = extract<23:16>(v8458)
  t835 = extract<15:8>(v8458)
  t836 = extract<63:56>(v8231)
  t837 = extract<55:48>(v8231)
  t838 = extract<47:40>(v8231)
  t839 = extract<39:32>(v8231)
  t840 = extract<31:24>(v8231)
  t841 = extract<23:16>(v8231)
  t842 = extract<15:8>(v8231)
  t843 = extract<63:56>(v8380)
  t844 = extract<55:48>(v8380)
  t845 = extract<47:40>(v8380)
  t846 = extract<39:32>(v8380)
  t847 = extract<31:24>(v8380)
  t848 = extract<23:16>(v8380)
  t849 = extract<15:8>(v8380)
  t850 = extract<63:56>(v8398)
  t851 = extract<55:48>(v8398)
  t852 = extract<47:40>(v8398)
  t853 = extract<39:32>(v8398)
  t854 = extract<31:24>(v8398)
  t855 = extract<23:16>(v8398)
  t856 = extract<15:8>(v8398)
  t857 = (((v8454 == 0) ? 0x1 : 0x0) & 0xe8)
  t858 = zext<?>(v8520)
  t859 = extract<63:56>(v8535)
  t860 = extract<55:48>(v8535)
  t861 = extract<47:40>(v8535)
  t862 = extract<39:32>(v8535)
  t863 = extract<31:24>(v8535)
  t864 = extract<23:16>(v8535)
  t865 = extract<15:8>(v8535)
  t866 = (v8033 | 0xfff)
  t867 = -(v8554)
  t868 = extract<31:0>((v8005 + v8563))
  t869 = (v8571 + 0xa4b28)
  t870 = extract<63:56>(v8612)
  t871 = extract<55:48>(v8612)
  t872 = extract<47:40>(v8612)
  t873 = extract<39:32>(v8612)
  t874 = extract<31:24>(v8612)
  t875 = extract<23:16>(v8612)
  t876 = extract<15:8>(v8612)
  t877 = extract<63:56>(v8658)
  t878 = extract<55:48>(v8658)
  t879 = extract<47:40>(v8658)
  t880 = extract<39:32>(v8658)
  t881 = extract<31:24>(v8658)
  t882 = extract<23:16>(v8658)
  t883 = extract<15:8>(v8658)
  t884 = extract<63:56>(v8743)
  t885 = extract<55:48>(v8743)
  t886 = extract<47:40>(v8743)
  t887 = extract<39:32>(v8743)
  t888 = extract<31:24>(v8743)
  t889 = extract<23:16>(v8743)
  t890 = extract<15:8>(v8743)
  t891 = extract<7:0>(v8942)
  t892 = (0x2 * extract<7:0>(v8942))
  t893 = (0x3 * extract<7:0>(v8942))
  t894 = (0x4 * extract<7:0>(v8942))
  t895 = (0x5 * extract<7:0>(v8942))
  t896 = (0x6 * extract<7:0>(v8942))
  t897 = (0x7 * extract<7:0>(v8942))
  t898 = (0x8 * extract<7:0>(v8942))
  t899 = (0x9 * extract<7:0>(v8942))
  t900 = (0xa * extract<7:0>(v8942))
  t901 = (0xb * extract<7:0>(v8942))
  t902 = (0xc * extract<7:0>(v8942))
  t903 = (0xd * extract<7:0>(v8942))
  t904 = (0xe * extract<7:0>(v8942))
  t905 = (0xf * extract<7:0>(v8942))
  t906 = (0x10 * extract<7:0>(v8942))
  t907 = (0x11 * extract<7:0>(v8942))
  t908 = (0x12 * extract<7:0>(v8942))
  t909 = (0x13 * extract<7:0>(v8942))
  t910 = (0x14 * extract<7:0>(v8942))
  t911 = (0x15 * extract<7:0>(v8942))
  t912 = (0x16 * extract<7:0>(v8942))
  t913 = (0x17 * extract<7:0>(v8942))
  t914 = (0x18 * extract<7:0>(v8942))
  t915 = (0x19 * extract<7:0>(v8942))
  t916 = (0x1a * extract<7:0>(v8942))
  t917 = (0x1b * extract<7:0>(v8942))
  t918 = (0x1c * extract<7:0>(v8942))
  t919 = (0x1d * extract<7:0>(v8942))
  t920 = (0x1e * extract<7:0>(v8942))
  t921 = (0x1f * extract<7:0>(v8942))
  t922 = (0x20 * extract<7:0>(v8942))
  t923 = (0x21 * extract<7:0>(v8942))
  t924 = (0x22 * extract<7:0>(v8942))
  t925 = (0x23 * extract<7:0>(v8942))
  t926 = (0x24 * extract<7:0>(v8942))
  t927 = (0x25 * extract<7:0>(v8942))
  t928 = (0x26 * extract<7:0>(v8942))
  t929 = (0x27 * extract<7:0>(v8942))
  t930 = (0x28 * extract<7:0>(v8942))
  t931 = (0x29 * extract<7:0>(v8942))
  t932 = (0x2a * extract<7:0>(v8942))
  t933 = (0x2b * extract<7:0>(v8942))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429fdb7c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420e2ab8: mov rbp, rsp
    rbp = v2783;

    // 0x1420e2ac2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420e2acd: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1420e2ad2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1420e2ade: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1420e2aed: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1420e2aff: imul rax, rdi
    rax = t1;

    // 0x1420e2b47: imul r10, rdi
    r10 = t2;

    // 0x1420e2b4b: mov rbx, rdi
    rbx = v2818;

    // 0x1420e2b52: lea rdx, [r10 + rbp]
    rdx = t3;

    // 0x1420e2b56: add rdx, -0x150
    rdx = t4;

    // 0x1420e2b5d: sub rdx, rcx
    rdx = t5;

    // 0x1420e2b6a: add rsi, rdx
    rsi = t6;

    // 0x1420e2b6d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1420e2b7c: imul rsi, r8
    rsi = v2957;

    // 0x1420e2b80: add rcx, rax
    rcx = t7;

    // 0x1420e2b83: add rcx, rsi
    rcx = t8;

    // 0x1420e2b86: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1420e2b95: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1420e2b9d: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1420e2bac: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1420e2bb8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1420e2bc4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1420e2bd3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1420e2be2: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1420e2c00: mov rsi, r14
    rsi = v3082;

    // 0x1420e2c03: xor rsi, rdx
    rsi = v3084;

    // 0x1420e2c0a: mov rcx, rsi
    rcx = v3095;

    // 0x1420e2c11: mov r8, rsi
    r8 = v3095;

    // 0x1420e2c22: mov r9, r8
    r9 = v3131;

    // 0x1420e2c2f: mov rsi, r14
    rsi = v3082;

    // 0x1420e2c32: xor rsi, rdx
    rsi = v3137;

    // 0x1420e2c39: mov rcx, rsi
    rcx = v3148;

    // 0x1420e2c40: mov r8, rsi
    r8 = v3148;

    // 0x1420e2c54: mov r15, r9
    r15 = v3135;

    // 0x1420e2c6e: mov r8, r14
    r8 = v3082;

    // 0x1420e2c71: xor r8, rsi
    r8 = v3206;

    // 0x1420e2c78: mov rcx, r8
    rcx = v3217;

    // 0x1420e2c7f: mov r9, r8
    r9 = v3217;

    // 0x1420e2ca4: mov r8, rcx
    r8 = v3277;

    // 0x1420e2cb1: sub rcx, rbx
    rcx = t9;

    // 0x1420e2cbb: add r11, rcx
    r11 = t10;

    // 0x1420e2ccf: mov rbx, rdi
    rbx = v3328;

    // 0x1420e2d03: or r8, rdx
    r8 = v3199;

    // 0x1420e2d1b: mov r8, r14
    r8 = v3082;

    // 0x1420e2d1e: xor r8, rdx
    r8 = v3417;

    // 0x1420e2d25: mov rcx, r8
    rcx = v3428;

    // 0x1420e2d2c: mov r9, r8
    r9 = v3428;

    // 0x1420e2d5e: mov r9, rcx
    r9 = v3499;

    // 0x1420e2d86: mov r15, rax
    r15 = v3011;

    // 0x1420e2da2: mov r8, r14
    r8 = v3082;

    // 0x1420e2da5: xor r8, rsi
    r8 = v3566;

    // 0x1420e2dac: mov rcx, r8
    rcx = v3588;

    // 0x1420e2db3: mov rdx, r8
    rdx = v3588;

    // 0x1420e2dbd: add rdi, qword ptr [rbp - 0x10]
    rdi = v2850;

    // 0x1420e2dd6: mov rsi, r14
    rsi = v3082;

    // 0x1420e2dd9: xor rsi, rax
    rsi = v3647;

    // 0x1420e2de0: mov rcx, rsi
    rcx = v3658;

    // 0x1420e2de7: mov r8, rsi
    r8 = v3658;

    // 0x1420e2e19: imul rax, r9
    rax = v3724;

    // 0x1420e2e3c: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3753;

    // 0x1420e2e54: add r10, r15
    r10 = v2920;

    // 0x1420e2e57: mov r11, r10
    r11 = v3815;

    // 0x1420e2e5a: mov r8, r10
    r8 = v3815;

    // 0x1420e2e64: mov r12d, r10d
    r12 = t11;

    // 0x1420e2e6e: sub r10d, esi
    r10 = t12;

    // 0x1420e2e80: lea edx, [rdi + rsi]
    rdx = t13;

    // 0x1420e2e83: mov edi, edx
    rdi = t13;

    // 0x1420e2e85: and edi, ecx
    rdi = t14;

    // 0x1420e2e8d: sub edx, eax
    rdx = t15;

    // 0x1420e2e8f: add edx, 0x6e65
    rdx = t16;

    // 0x1420e2e99: shr r11, 0x2c
    r11 = t17;

    // 0x1420e2e9d: mov r14, rsi
    r14 = v3716;

    // 0x1420e2ea4: shr r8, 0x16
    r8 = t18;

    // 0x1420e2ea8: mov ebx, r8d
    rbx = t19;

    // 0x1420e2eab: and ebx, ecx
    rbx = t20;

    // 0x1420e2ead: mov r13, rsi
    r13 = v3716;

    // 0x1420e2eba: and r12d, ecx
    r12 = t21;

    // 0x1420e2ec1: mov r9d, r10d
    r9 = t12;

    // 0x1420e2ec4: and r9d, ecx
    r9 = t22;

    // 0x1420e2ecc: seta dil
    rdi = t23;

    // 0x1420e2ee0: mov edx, edi
    rdx = t24;

    // 0x1420e2ee2: sub edx, esi
    rdx = t25;

    // 0x1420e2ee6: add r8d, edx
    r8 = t26;

    // 0x1420e2ee9: mov eax, r8d
    rax = t26;

    // 0x1420e2eec: and eax, ecx
    rax = t27;

    // 0x1420e2ef2: seta cl
    rcx = t28;

    // 0x1420e2efd: sete al
    rax = t29;

    // 0x1420e2f00: and eax, edi
    rax = t30;

    // 0x1420e2f02: or eax, ecx
    rax = t31;

    // 0x1420e2f19: add eax, r11d
    rax = t32;

    // 0x1420e2f1f: sub eax, edx
    rax = t33;

    // 0x1420e2f26: add r10d, ecx
    r10 = t34;

    // 0x1420e2f2e: and r10d, ebx
    r10 = t35;

    // 0x1420e2f36: setb sil
    rsi = t36;

    // 0x1420e2f3a: lea ecx, [r8 + rsi]
    rcx = t37;

    // 0x1420e2f46: sete dl
    rdx = t38;

    // 0x1420e2f49: and edx, esi
    rdx = t39;

    // 0x1420e2f4b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3617;

    // 0x1420e2f4f: mov rdi, rsi
    rdi = v4261;

    // 0x1420e2f52: shr rdi, 0x2c
    rdi = t40;

    // 0x1420e2f56: add edi, r14d
    rdi = t41;

    // 0x1420e2f59: add edx, eax
    rdx = t42;

    // 0x1420e2f5b: shr edx, 0x13
    rdx = t43;

    // 0x1420e2f5e: and edx, 1
    rdx = t44;

    // 0x1420e2f61: mov rcx, rsi
    rcx = v4261;

    // 0x1420e2f64: mov r11, rsi
    r11 = v4261;

    // 0x1420e2f67: shr rcx, 0x16
    rcx = t45;

    // 0x1420e2f6d: mov r14d, dword ptr [rbp - 0x90]
    r14 = t14;

    // 0x1420e2f7b: seta sil
    rsi = t46;

    // 0x1420e2f7f: add ecx, esi
    rcx = t47;

    // 0x1420e2f81: add r13d, ecx
    r13 = t47;

    // 0x1420e2f84: and r13d, ebx
    r13 = t48;

    // 0x1420e2f8c: seta bl
    rbx = t49;

    // 0x1420e2f98: sete r15b
    r15 = t50;

    // 0x1420e2f9c: and r15d, esi
    r15 = t51;

    // 0x1420e2f9f: or r15d, ebx
    r15 = t52;

    // 0x1420e2fa2: add r15d, edi
    r15 = t53;

    // 0x1420e2fa5: shr r15d, 0x13
    r15 = t54;

    // 0x1420e2fa9: and r15d, 1
    r15 = t55;

    // 0x1420e2fad: mov r13d, r15d
    r13 = t55;

    // 0x1420e2fb0: and r13b, dl
    r13 = t56;

    // 0x1420e2fb3: xor r13b, dl
    r13 = t57;

    // 0x1420e2fb6: shl r8, 0x16
    r8 = t58;

    // 0x1420e2fba: or r9, r8
    r9 = t59;

    // 0x1420e2fbd: shl rax, 0x2c
    rax = t60;

    // 0x1420e2fcb: and r9, rcx
    r9 = t61;

    // 0x1420e2fce: or r9, rax
    r9 = t62;

    // 0x1420e2fdb: mov rsi, r9
    rsi = v4481;

    // 0x1420e2fde: xor rsi, rdx
    rsi = t63;

    // 0x1420e2fe1: imul rsi, rdx
    rsi = t64;

    // 0x1420e2fe5: mov rcx, rsi
    rcx = v4499;

    // 0x1420e2fe8: shr rcx, 0x3c
    rcx = t65;

    // 0x1420e2fec: mov rax, rsi
    rax = v4499;

    // 0x1420e2fef: shr rax, 0x20
    rax = t66;

    // 0x1420e2ff3: shr rax, cl
    rax = t67;

    // 0x1420e3000: mov r8, r9
    r8 = v4481;

    // 0x1420e3003: xor r8, rdi
    r8 = t68;

    // 0x1420e3006: imul r8, rdi
    r8 = t69;

    // 0x1420e300a: mov rcx, r8
    rcx = v4539;

    // 0x1420e300d: shr rcx, 0x3c
    rcx = t70;

    // 0x1420e3011: mov r10, r8
    r10 = v4539;

    // 0x1420e3014: shr r10, 0x20
    r10 = t71;

    // 0x1420e3018: shr r10, cl
    r10 = t72;

    // 0x1420e301b: xor rax, rsi
    rax = t73;

    // 0x1420e301e: imul rax, rdx
    rax = t74;

    // 0x1420e3022: xor r10, r8
    r10 = t75;

    // 0x1420e3025: imul r10, rdi
    r10 = t76;

    // 0x1420e3029: xor r10, rax
    r10 = t77;

    // 0x1420e3036: xor rdx, r10
    rdx = t78;

    // 0x1420e3043: mov rdi, r9
    rdi = v4481;

    // 0x1420e3046: xor rdi, rsi
    rdi = t79;

    // 0x1420e3049: imul rdi, rsi
    rdi = t80;

    // 0x1420e304d: mov rcx, rdi
    rcx = v4617;

    // 0x1420e3050: shr rcx, 0x3c
    rcx = t81;

    // 0x1420e3054: mov r8, rdi
    r8 = v4617;

    // 0x1420e3057: shr r8, 0x20
    r8 = t82;

    // 0x1420e305b: shr r8, cl
    r8 = t83;

    // 0x1420e305e: xor r8, rdi
    r8 = t84;

    // 0x1420e3061: imul r8, rsi
    r8 = t85;

    // 0x1420e3065: xor r8, rax
    r8 = t86;

    // 0x1420e3072: xor rsi, r8
    rsi = t87;

    // 0x1420e3075: or rsi, rdx
    rsi = t88;

    // 0x1420e3082: xor r9, rdx
    r9 = t89;

    // 0x1420e3085: imul r9, rdx
    r9 = t90;

    // 0x1420e3089: mov rcx, r9
    rcx = v4689;

    // 0x1420e308c: shr rcx, 0x3c
    rcx = t91;

    // 0x1420e3090: mov rdi, r9
    rdi = v4689;

    // 0x1420e3093: shr rdi, 0x20
    rdi = t92;

    // 0x1420e3097: shr rdi, cl
    rdi = t93;

    // 0x1420e309a: xor rdi, r9
    rdi = t94;

    // 0x1420e309d: imul rdi, rdx
    rdi = t95;

    // 0x1420e30a1: xor rdi, rax
    rdi = t96;

    // 0x1420e30ae: xor rax, rdi
    rax = t97;

    // 0x1420e30b1: or rax, rsi
    rax = t98;

    // 0x1420e30b4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3716;

    // 0x1420e30bb: lea edi, [rax + r11 + 4]
    rdi = t99;

    // 0x1420e30c0: setne al
    rax = t100;

    // 0x1420e30cd: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2846;

    // 0x1420e30d7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3328;

    // 0x1420e30ee: not r13b
    r13 = t101;

    // 0x1420e30f1: and al, r13b
    rax = t102;

    // 0x1420e30f4: and r15b, al
    r15 = t103;

    // 0x1420e30f7: xor r15b, al
    r15 = t104;

    // 0x1420e30fa: movzx eax, r15b
    rax = t105;

    // 0x1420e30fe: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3909;

    // 0x1420e3102: imul ecx, eax
    rcx = t106;

    // 0x1420e3109: imul edi, eax
    rdi = t107;

    // 0x1420e310c: mov ecx, r14d
    rcx = t14;

    // 0x1420e310f: shr ecx, 0xb
    rcx = t108;

    // 0x1420e3112: add ecx, 0x7e1
    rcx = t109;

    // 0x1420e3118: imul ecx, eax
    rcx = t110;

    // 0x1420e311b: mov r9, qword ptr [rbp - 0x28]
    r9 = v3499;

    // 0x1420e311f: imul rdx, r9
    rdx = v4782;

    // 0x1420e3123: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3734;

    // 0x1420e3127: mov rax, rbx
    rax = v4870;

    // 0x1420e313b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2905;

    // 0x1420e313f: imul rax, r10
    rax = v4874;

    // 0x1420e3147: add edi, 0x7fe
    rdi = t111;

    // 0x1420e314d: and edi, 0x7ff
    rdi = t112;

    // 0x1420e315e: setb r13b
    r13 = t113;

    // 0x1420e3162: add r13d, ecx
    r13 = t114;

    // 0x1420e319f: shl r13d, 0xb
    r13 = t115;

    // 0x1420e31a3: imul rdi, r9
    rdi = v4993;

    // 0x1420e31a7: mov r8, rbx
    r8 = v4870;

    // 0x1420e31ad: mov rcx, r14
    rcx = v4882;

    // 0x1420e31ba: imul r8, r10
    r8 = v5042;

    // 0x1420e31c5: imul rax, r9
    rax = v5020;

    // 0x1420e31cc: mov rdi, rbx
    rdi = v4870;

    // 0x1420e31d2: imul rdi, r10
    rdi = v5100;

    // 0x1420e31d9: mov r8, rdi
    r8 = v5108;

    // 0x1420e31f5: mov r9, rdx
    r9 = v5150;

    // 0x1420e3209: mov r10, rsi
    r10 = v4761;

    // 0x1420e3215: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3011;

    // 0x1420e321c: mov rcx, r8
    rcx = v5200;

    // 0x1420e322d: mov rax, rcx
    rax = v5204;

    // 0x1420e3233: mov rsi, rax
    rsi = v5215;

    // 0x1420e324c: imul rax, r9
    rax = v5224;

    // 0x1420e327e: mov r8, rdx
    r8 = v5285;

    // 0x1420e3281: add rax, rsi
    rax = v5220;

    // 0x1420e32af: mov rsi, rax
    rsi = v5291;

    // 0x1420e32b6: mov r11, rax
    r11 = v5291;

    // 0x1420e32fa: mov rcx, rax
    rcx = v5291;

    // 0x1420e3333: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3797;

    // 0x1420e333a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4820;

    // 0x1420e333e: add esi, edx
    rsi = t116;

    // 0x1420e3340: add esi, 0xffff919b
    rsi = t117;

    // 0x1420e33aa: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5739;

    // 0x1420e33c0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3082;

    // 0x1420e33c4: xor rdx, rax
    rdx = v5780;

    // 0x1420e33cb: mov rcx, rdx
    rcx = v5791;

    // 0x1420e33d2: mov rdi, rdx
    rdi = v5791;

    // 0x1420e33f1: mov r10, qword ptr [rbp - 0x30]
    r10 = v3039;

    // 0x1420e33f5: mov r9, r10
    r9 = v5840;

    // 0x1420e33f8: xor r9, r8
    r9 = t118;

    // 0x1420e33fb: imul r9, r8
    r9 = t119;

    // 0x1420e33ff: mov rcx, r9
    rcx = v5851;

    // 0x1420e3402: shr rcx, 0x3c
    rcx = t120;

    // 0x1420e3406: mov rdx, r9
    rdx = v5851;

    // 0x1420e3409: shr rdx, 0x20
    rdx = t121;

    // 0x1420e340d: shr rdx, cl
    rdx = t122;

    // 0x1420e341d: xor rdx, r9
    rdx = t123;

    // 0x1420e3420: imul rdx, r8
    rdx = t124;

    // 0x1420e342e: mov r8, r10
    r8 = v5840;

    // 0x1420e3431: mov r9, r10
    r9 = v5840;

    // 0x1420e3434: xor r8, rdi
    r8 = t125;

    // 0x1420e3437: imul r8, rdi
    r8 = t126;

    // 0x1420e343b: mov rcx, r8
    rcx = v5914;

    // 0x1420e343e: shr rcx, 0x3c
    rcx = t127;

    // 0x1420e3442: mov r10, r8
    r10 = v5914;

    // 0x1420e3445: shr r10, 0x20
    r10 = t128;

    // 0x1420e3449: shr r10, cl
    r10 = t129;

    // 0x1420e344c: xor r10, r8
    r10 = t130;

    // 0x1420e344f: imul r10, rdi
    r10 = t131;

    // 0x1420e3453: xor rdx, r10
    rdx = t132;

    // 0x1420e3460: xor rcx, rdx
    rcx = t133;

    // 0x1420e3463: mov r11, rcx
    r11 = v5963;

    // 0x1420e3474: mov rdi, r9
    rdi = v5905;

    // 0x1420e3477: xor rdi, rdx
    rdi = t134;

    // 0x1420e347a: imul rdi, rdx
    rdi = t135;

    // 0x1420e347e: mov rcx, rdi
    rcx = v5994;

    // 0x1420e3481: shr rcx, 0x3c
    rcx = t136;

    // 0x1420e3485: mov r8, rdi
    r8 = v5994;

    // 0x1420e3488: shr r8, 0x20
    r8 = t137;

    // 0x1420e348c: shr r8, cl
    r8 = t138;

    // 0x1420e348f: xor r8, rdi
    r8 = t139;

    // 0x1420e3492: imul r8, rdx
    r8 = t140;

    // 0x1420e3496: xor r8, r10
    r8 = t141;

    // 0x1420e34a3: xor rcx, r8
    rcx = t142;

    // 0x1420e34ac: or rcx, r11
    rcx = t143;

    // 0x1420e34af: sete dil
    rdi = t144;

    // 0x1420e34bd: mov rdx, r9
    rdx = v5905;

    // 0x1420e34c0: xor rdx, r8
    rdx = t145;

    // 0x1420e34c3: imul rdx, r8
    rdx = t146;

    // 0x1420e34c7: mov rcx, rdx
    rcx = v6088;

    // 0x1420e34ca: shr rcx, 0x3c
    rcx = t147;

    // 0x1420e34ce: mov r9, rdx
    r9 = v6088;

    // 0x1420e34d1: mov r11, rdx
    r11 = v6088;

    // 0x1420e34d4: shr r9, 0x20
    r9 = t148;

    // 0x1420e34d8: shr r9, cl
    r9 = t149;

    // 0x1420e34db: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3761;

    // 0x1420e34df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3780;

    // 0x1420e34e7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4930;

    // 0x1420e34eb: lea edx, [rcx + r13]
    rdx = t150;

    // 0x1420e34ef: add edx, 0xfffff800
    rdx = t151;

    // 0x1420e34f5: xor r9, r11
    r9 = t152;

    // 0x1420e34f8: imul r9, r8
    r9 = t153;

    // 0x1420e34fc: xor r9, r10
    r9 = t154;

    // 0x1420e3509: xor rcx, r9
    rcx = t155;

    // 0x1420e3515: sete cl
    rcx = t156;

    // 0x1420e3518: and ecx, edi
    rcx = t157;

    // 0x1420e351a: or ecx, dword ptr [rbp - 0x28]
    rcx = t158;

    // 0x1420e351d: mov rbx, rcx
    rbx = v6193;

    // 0x1420e352e: mov r11, qword ptr [rbp - 0x38]
    r11 = v3026;

    // 0x1420e3532: mov r8, r11
    r8 = v6215;

    // 0x1420e3535: xor r8, rdi
    r8 = t159;

    // 0x1420e3538: imul r8, rdi
    r8 = t160;

    // 0x1420e353c: mov rcx, r8
    rcx = v6226;

    // 0x1420e353f: shr rcx, 0x3c
    rcx = t161;

    // 0x1420e3543: mov rsi, r8
    rsi = v6226;

    // 0x1420e3546: shr rsi, 0x20
    rsi = t162;

    // 0x1420e354a: shr rsi, cl
    rsi = t163;

    // 0x1420e354d: xor rsi, r8
    rsi = t164;

    // 0x1420e355a: mov r10, r11
    r10 = v6215;

    // 0x1420e355d: xor r10, r9
    r10 = t165;

    // 0x1420e3560: imul r10, r9
    r10 = t166;

    // 0x1420e3564: mov rcx, r10
    rcx = v6273;

    // 0x1420e3567: shr rcx, 0x3c
    rcx = t167;

    // 0x1420e356b: mov r8, r10
    r8 = v6273;

    // 0x1420e356e: shr r8, 0x20
    r8 = t168;

    // 0x1420e3572: shr r8, cl
    r8 = t169;

    // 0x1420e3575: imul rsi, rdi
    rsi = t170;

    // 0x1420e3579: xor r8, r10
    r8 = t171;

    // 0x1420e357c: imul r8, r9
    r8 = t172;

    // 0x1420e3580: xor r8, rsi
    r8 = t173;

    // 0x1420e358d: mov r9, r11
    r9 = v6215;

    // 0x1420e3590: xor r9, rdi
    r9 = t174;

    // 0x1420e3593: imul r9, rdi
    r9 = t175;

    // 0x1420e3597: mov rcx, r9
    rcx = v6335;

    // 0x1420e359a: shr rcx, 0x3c
    rcx = t176;

    // 0x1420e359e: mov r10, r9
    r10 = v6335;

    // 0x1420e35a1: shr r10, 0x20
    r10 = t177;

    // 0x1420e35a5: shr r10, cl
    r10 = t178;

    // 0x1420e35b2: xor rcx, r8
    rcx = t179;

    // 0x1420e35b9: xor r10, r9
    r10 = t180;

    // 0x1420e35bc: imul r10, rdi
    r10 = t181;

    // 0x1420e35c0: xor r10, rsi
    r10 = t182;

    // 0x1420e35cd: xor r9, r10
    r9 = t183;

    // 0x1420e35d4: imul rax, rbx
    rax = t184;

    // 0x1420e35d8: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2846;

    // 0x1420e35e2: mov r13, qword ptr [rbp - 0x18]
    r13 = v2905;

    // 0x1420e35fa: sub rdi, rax
    rdi = t185;

    // 0x1420e35fd: imul rdi, r8
    rdi = v6452;

    // 0x1420e3601: or rcx, r9
    rcx = t186;

    // 0x1420e3604: sete bl
    rbx = t187;

    // 0x1420e3611: mov r9, r11
    r9 = v6215;

    // 0x1420e3614: xor r9, r8
    r9 = t188;

    // 0x1420e3617: imul r9, r8
    r9 = t189;

    // 0x1420e361b: mov rcx, r9
    rcx = v6484;

    // 0x1420e361e: shr rcx, 0x3c
    rcx = t190;

    // 0x1420e3622: mov r10, r9
    r10 = v6484;

    // 0x1420e3625: shr r10, 0x20
    r10 = t191;

    // 0x1420e3629: shr r10, cl
    r10 = t192;

    // 0x1420e362c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4884;

    // 0x1420e3630: mov r12, qword ptr [rbp - 0x48]
    r12 = v4905;

    // 0x1420e3639: xor r10, r9
    r10 = t193;

    // 0x1420e363c: imul r10, r8
    r10 = t194;

    // 0x1420e3640: and r13b, bl
    r13 = t195;

    // 0x1420e3643: xor r10, rsi
    r10 = t196;

    // 0x1420e3652: xor rcx, r10
    rcx = t197;

    // 0x1420e3659: sete dl
    rdx = t198;

    // 0x1420e365c: mov r10, rdx
    r10 = v6574;

    // 0x1420e3669: mov r9, r11
    r9 = v6215;

    // 0x1420e366c: xor r9, rdx
    r9 = t199;

    // 0x1420e366f: imul r9, rdx
    r9 = t200;

    // 0x1420e3673: mov rcx, r9
    rcx = v6589;

    // 0x1420e3676: shr rcx, 0x3c
    rcx = t201;

    // 0x1420e367a: mov r8, r9
    r8 = v6589;

    // 0x1420e367d: shr r8, 0x20
    r8 = t202;

    // 0x1420e3681: shr r8, cl
    r8 = t203;

    // 0x1420e3684: movzx ecx, r13b
    rcx = t204;

    // 0x1420e3688: and r10d, ecx
    r10 = t205;

    // 0x1420e368f: xor r8, r9
    r8 = t206;

    // 0x1420e3692: imul r8, rdx
    r8 = t207;

    // 0x1420e3696: xor r8, rsi
    r8 = t208;

    // 0x1420e3699: add rdi, rax
    rdi = t209;

    // 0x1420e369c: sub r8, rdi
    r8 = t210;

    // 0x1420e36a9: add r13, r8
    r13 = t211;

    // 0x1420e36ac: imul r13, r10
    r13 = t212;

    // 0x1420e36c4: add r13, rdi
    r13 = t213;

    // 0x1420e36d1: mov r9, qword ptr [rbp - 0x40]
    r9 = v2818;

    // 0x1420e36d5: mov rsi, r9
    rsi = v6718;

    // 0x1420e36d8: xor rsi, rax
    rsi = t214;

    // 0x1420e36db: imul rsi, rax
    rsi = t215;

    // 0x1420e36df: mov rcx, rsi
    rcx = v6729;

    // 0x1420e36e2: shr rcx, 0x3c
    rcx = t216;

    // 0x1420e36e6: mov rdx, rsi
    rdx = v6729;

    // 0x1420e36e9: shr rdx, 0x20
    rdx = t217;

    // 0x1420e36ed: shr rdx, cl
    rdx = t218;

    // 0x1420e36fa: mov r8, r9
    r8 = v6718;

    // 0x1420e36fd: mov rbx, r9
    rbx = v6718;

    // 0x1420e3700: xor r8, rdi
    r8 = t219;

    // 0x1420e3703: imul r8, rdi
    r8 = t220;

    // 0x1420e3707: mov rcx, r8
    rcx = v6771;

    // 0x1420e370a: shr rcx, 0x3c
    rcx = t221;

    // 0x1420e370e: mov r9, r8
    r9 = v6771;

    // 0x1420e3711: shr r9, 0x20
    r9 = t222;

    // 0x1420e3715: shr r9, cl
    r9 = t223;

    // 0x1420e3718: xor rdx, rsi
    rdx = t224;

    // 0x1420e371b: imul rdx, rax
    rdx = t225;

    // 0x1420e371f: xor r9, r8
    r9 = t226;

    // 0x1420e3722: imul r9, rdi
    r9 = t227;

    // 0x1420e3726: xor r9, rdx
    r9 = t228;

    // 0x1420e3733: xor rax, r9
    rax = t229;

    // 0x1420e3740: mov rdi, rbx
    rdi = v6762;

    // 0x1420e3743: xor rdi, rsi
    rdi = t230;

    // 0x1420e3746: imul rdi, rsi
    rdi = t231;

    // 0x1420e374a: mov rcx, rdi
    rcx = v6849;

    // 0x1420e374d: shr rcx, 0x3c
    rcx = t232;

    // 0x1420e3751: mov r8, rdi
    r8 = v6849;

    // 0x1420e3754: shr r8, 0x20
    r8 = t233;

    // 0x1420e3758: shr r8, cl
    r8 = t234;

    // 0x1420e375b: xor r8, rdi
    r8 = t235;

    // 0x1420e375e: imul r8, rsi
    r8 = t236;

    // 0x1420e3762: xor r8, rdx
    r8 = t237;

    // 0x1420e376f: xor rsi, r8
    rsi = t238;

    // 0x1420e377c: mov r8, rbx
    r8 = v6762;

    // 0x1420e377f: mov r15, rbx
    r15 = v6762;

    // 0x1420e3782: xor r8, rdi
    r8 = t239;

    // 0x1420e3785: imul r8, rdi
    r8 = t240;

    // 0x1420e3789: mov rcx, r8
    rcx = v6918;

    // 0x1420e378c: shr rcx, 0x3c
    rcx = t241;

    // 0x1420e3790: mov r9, r8
    r9 = v6918;

    // 0x1420e3793: shr r9, 0x20
    r9 = t242;

    // 0x1420e3797: shr r9, cl
    r9 = t243;

    // 0x1420e379a: or rsi, rax
    rsi = t244;

    // 0x1420e379d: xor r9, r8
    r9 = t245;

    // 0x1420e37a0: imul r9, rdi
    r9 = t246;

    // 0x1420e37a4: xor r9, rdx
    r9 = t247;

    // 0x1420e37b1: xor rcx, r9
    rcx = t248;

    // 0x1420e37c4: sub rax, r13
    rax = t249;

    // 0x1420e37ce: imul rax, rdi
    rax = v6992;

    // 0x1420e37d4: or rcx, rsi
    rcx = t250;

    // 0x1420e37d7: sete dil
    rdi = t251;

    // 0x1420e37db: and r11d, edi
    r11 = t252;

    // 0x1420e37ec: mov rdi, r15
    rdi = v6909;

    // 0x1420e37ef: xor rdi, rsi
    rdi = t253;

    // 0x1420e37f2: imul rdi, rsi
    rdi = t254;

    // 0x1420e37f6: mov rcx, rdi
    rcx = v7063;

    // 0x1420e37f9: shr rcx, 0x3c
    rcx = t255;

    // 0x1420e37fd: mov r8, rdi
    r8 = v7063;

    // 0x1420e3800: shr r8, 0x20
    r8 = t256;

    // 0x1420e3804: shr r8, cl
    r8 = t257;

    // 0x1420e3807: xor r8, rdi
    r8 = t258;

    // 0x1420e380a: imul r8, rsi
    r8 = t259;

    // 0x1420e380e: xor r8, rdx
    r8 = t260;

    // 0x1420e3815: mov rcx, r8
    rcx = v7103;

    // 0x1420e3818: sub rcx, r13
    rcx = t261;

    // 0x1420e381b: sub rcx, rax
    rcx = t262;

    // 0x1420e3828: add rdx, rcx
    rdx = t263;

    // 0x1420e3835: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2833;

    // 0x1420e383c: mov r9, r15
    r9 = v7151;

    // 0x1420e383f: xor r9, rdi
    r9 = t264;

    // 0x1420e3842: imul r9, rdi
    r9 = t265;

    // 0x1420e3846: mov rcx, r9
    rcx = v7162;

    // 0x1420e3849: shr rcx, 0x3c
    rcx = t266;

    // 0x1420e384d: mov r8, r9
    r8 = v7162;

    // 0x1420e3850: shr r8, 0x20
    r8 = t267;

    // 0x1420e3854: shr r8, cl
    r8 = t268;

    // 0x1420e3861: mov rbx, r15
    rbx = v7151;

    // 0x1420e3864: xor rbx, r10
    rbx = t269;

    // 0x1420e3867: imul rbx, r10
    rbx = t270;

    // 0x1420e386b: mov rcx, rbx
    rcx = v7202;

    // 0x1420e386e: shr rcx, 0x3c
    rcx = t271;

    // 0x1420e3872: mov rsi, rbx
    rsi = v7202;

    // 0x1420e3875: shr rsi, 0x20
    rsi = t272;

    // 0x1420e3879: shr rsi, cl
    rsi = t273;

    // 0x1420e387c: xor r8, r9
    r8 = t274;

    // 0x1420e387f: imul r8, rdi
    r8 = t275;

    // 0x1420e3883: xor rsi, rbx
    rsi = t276;

    // 0x1420e3886: imul rsi, r10
    rsi = t277;

    // 0x1420e388a: xor r8, rsi
    r8 = t278;

    // 0x1420e3897: xor rdi, r8
    rdi = t279;

    // 0x1420e38a4: mov r9, r15
    r9 = v7151;

    // 0x1420e38a7: xor r9, r8
    r9 = t280;

    // 0x1420e38aa: imul r9, r8
    r9 = t281;

    // 0x1420e38ae: mov rcx, r9
    rcx = v7280;

    // 0x1420e38b1: shr rcx, 0x3c
    rcx = t282;

    // 0x1420e38b5: mov r10, r9
    r10 = v7280;

    // 0x1420e38b8: shr r10, 0x20
    r10 = t283;

    // 0x1420e38bc: shr r10, cl
    r10 = t284;

    // 0x1420e38bf: xor r10, r9
    r10 = t285;

    // 0x1420e38c2: imul r10, r8
    r10 = t286;

    // 0x1420e38c6: xor r10, rsi
    r10 = t287;

    // 0x1420e38d3: xor r12, r10
    r12 = t288;

    // 0x1420e38e0: mov r9, r15
    r9 = v7151;

    // 0x1420e38e3: xor r9, r8
    r9 = t289;

    // 0x1420e38e6: imul r9, r8
    r9 = t290;

    // 0x1420e38ea: mov rcx, r9
    rcx = v7347;

    // 0x1420e38ed: shr rcx, 0x3c
    rcx = t291;

    // 0x1420e38f1: mov r10, r9
    r10 = v7347;

    // 0x1420e38f4: shr r10, 0x20
    r10 = t292;

    // 0x1420e38f8: shr r10, cl
    r10 = t293;

    // 0x1420e38fb: or r12, rdi
    r12 = t294;

    // 0x1420e38fe: xor r10, r9
    r10 = t295;

    // 0x1420e3901: imul r10, r8
    r10 = t296;

    // 0x1420e3905: xor r10, rsi
    r10 = t297;

    // 0x1420e3912: xor rcx, r10
    rcx = t298;

    // 0x1420e3915: imul rdx, r11
    rdx = t299;

    // 0x1420e3919: lea r9, [rax + rdx]
    r9 = t300;

    // 0x1420e391d: add r9, r13
    r9 = t301;

    // 0x1420e3920: mov r8, qword ptr [rbp - 0x20]
    r8 = v5150;

    // 0x1420e3927: mov rdi, r14
    rdi = v6426;

    // 0x1420e3937: sub r10, r9
    r10 = t302;

    // 0x1420e393a: add r9, qword ptr [rbp - 0xd8]
    r9 = t303;

    // 0x1420e394c: imul r10, r11
    r10 = v7439;

    // 0x1420e3950: add r9, r10
    r9 = t304;

    // 0x1420e3956: or rcx, r12
    rcx = t305;

    // 0x1420e3959: sete r11b
    r11 = t306;

    // 0x1420e3967: mov r14, r15
    r14 = v7151;

    // 0x1420e396a: xor r14, rbx
    r14 = t307;

    // 0x1420e396d: imul r14, rbx
    r14 = t308;

    // 0x1420e3971: mov rcx, r14
    rcx = v7507;

    // 0x1420e3974: shr rcx, 0x3c
    rcx = t309;

    // 0x1420e3978: mov r12, r14
    r12 = v7507;

    // 0x1420e397b: shr r12, 0x20
    r12 = t310;

    // 0x1420e397f: shr r12, cl
    r12 = t311;

    // 0x1420e3982: and r11d, r8d
    r11 = t312;

    // 0x1420e3989: xor r12, r14
    r12 = t313;

    // 0x1420e398c: imul r12, rbx
    r12 = t314;

    // 0x1420e3990: xor r12, rsi
    r12 = t315;

    // 0x1420e3993: sub r12, r13
    r12 = t316;

    // 0x1420e3996: sub r12, rax
    r12 = t317;

    // 0x1420e3999: sub r12, rdx
    r12 = t318;

    // 0x1420e399c: sub r12, r10
    r12 = t319;

    // 0x1420e39a9: add rax, r12
    rax = t320;

    // 0x1420e39ac: imul rax, r11
    rax = t321;

    // 0x1420e39b0: add rax, r9
    rax = t322;

    // 0x1420e39c2: mov eax, r15d
    rax = t323;

    // 0x1420e39c5: and eax, 0x7376b
    rax = t324;

    // 0x1420e39ca: add eax, eax
    rax = t325;

    // 0x1420e39d1: lea r14d, [r15 + rcx]
    r14 = t326;

    // 0x1420e39da: and r14d, edx
    r14 = t327;

    // 0x1420e39dd: neg eax
    rax = t328;

    // 0x1420e39df: lea edi, [r15 + rax]
    rdi = t329;

    // 0x1420e39e3: add edi, 0x27376b
    rdi = t330;

    // 0x1420e39e9: and edi, edx
    rdi = t331;

    // 0x1420e39f0: mov rsi, r15
    rsi = v7151;

    // 0x1420e39f3: shr rsi, 0x16
    rsi = t332;

    // 0x1420e39f7: mov rdx, r15
    rdx = v7151;

    // 0x1420e39fa: shr rdx, 0x15
    rdx = t333;

    // 0x1420e39fe: and edx, 0x39d79
    rdx = t334;

    // 0x1420e3a0a: setb r10b
    r10 = t335;

    // 0x1420e3a14: seta r9b
    r9 = t336;

    // 0x1420e3a18: mov rax, qword ptr [rbp - 0x98]
    rax = v5052;

    // 0x1420e3a1f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5071;

    // 0x1420e3a26: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3011;

    // 0x1420e3a31: add esi, r10d
    rsi = t337;

    // 0x1420e3a3a: lea r12d, [rsi + r14]
    r12 = t338;

    // 0x1420e3a3e: mov ecx, r12d
    rcx = t338;

    // 0x1420e3a41: and ecx, ebx
    rcx = t339;

    // 0x1420e3a43: sub r12d, edx
    r12 = t340;

    // 0x1420e3a46: sub r12d, r9d
    r12 = t341;

    // 0x1420e3a49: and ebx, r12d
    rbx = t342;

    // 0x1420e3a4c: shl r12, 0x16
    r12 = t343;

    // 0x1420e3a50: or rdi, r12
    rdi = t344;

    // 0x1420e3a53: mov r12, r15
    r12 = v7151;

    // 0x1420e3a56: shr r12, 0x2c
    r12 = t345;

    // 0x1420e3a5a: shr r15, 0x2b
    r15 = t346;

    // 0x1420e3a5e: and r15d, 0x47653
    r15 = t347;

    // 0x1420e3a6d: sete al
    rax = t348;

    // 0x1420e3a70: and eax, r10d
    rax = t349;

    // 0x1420e3a79: setb r8b
    r8 = t350;

    // 0x1420e3a7d: or r8d, eax
    r8 = t351;

    // 0x1420e3a84: seta al
    rax = t352;

    // 0x1420e3a89: add edx, r9d
    rdx = t353;

    // 0x1420e3a8c: sete cl
    rcx = t354;

    // 0x1420e3a8f: and ecx, r9d
    rcx = t355;

    // 0x1420e3a92: or ecx, eax
    rcx = t356;

    // 0x1420e3a94: add ecx, r15d
    rcx = t357;

    // 0x1420e3a97: add r8d, r12d
    r8 = t358;

    // 0x1420e3a9a: sub r8d, ecx
    r8 = t359;

    // 0x1420e3aa7: and rdi, rax
    rdi = t360;

    // 0x1420e3ab1: lea r9d, [r8 + 0xa3b29]
    r9 = t361;

    // 0x1420e3ab8: mov r10, r9
    r10 = v8034;

    // 0x1420e3abb: shl r10, 0x2c
    r10 = t362;

    // 0x1420e3abf: or r10, rdi
    r10 = t363;

    // 0x1420e3ac5: shr r10, cl
    r10 = t364;

    // 0x1420e3ac8: mov rax, qword ptr [rbp - 0xa8]
    rax = v5112;

    // 0x1420e3acf: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5249;

    // 0x1420e3ad6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5761;

    // 0x1420e3ade: add r10, qword ptr [rbp - 0xb8]
    r10 = t365;

    // 0x1420e3ae5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6623;

    // 0x1420e3ae9: or rcx, qword ptr [rbp - 0xf0]
    rcx = t366;

    // 0x1420e3af0: imul r10, qword ptr [rbp - 0x10]
    r10 = t367;

    // 0x1420e3af5: mov r14, qword ptr [rbp - 0x38]
    r14 = v7000;

    // 0x1420e3af9: mov rdx, r14
    rdx = v8099;

    // 0x1420e3afc: mov r12, qword ptr [rbp - 0x30]
    r12 = v7034;

    // 0x1420e3b00: or rdx, r12
    rdx = t368;

    // 0x1420e3b0a: mov rax, rcx
    rax = v8088;

    // 0x1420e3b0d: mov r13, rcx
    r13 = v8088;

    // 0x1420e3b14: or rax, rdx
    rax = t369;

    // 0x1420e3b21: sub rcx, r10
    rcx = t370;

    // 0x1420e3b24: imul rcx, rax
    rcx = t371;

    // 0x1420e3b28: mov rax, qword ptr [rbp - 0x108]
    rax = v3307;

    // 0x1420e3b2f: sub rax, r10
    rax = t372;

    // 0x1420e3b32: add r10, qword ptr [rbp - 0x40]
    r10 = t373;

    // 0x1420e3b36: sub rax, rcx
    rax = t374;

    // 0x1420e3b39: add r10, rcx
    r10 = t375;

    // 0x1420e3b46: add rdx, r10
    rdx = t376;

    // 0x1420e3b49: mov r11, qword ptr [rbp - 0x20]
    r11 = v7537;

    // 0x1420e3b4d: mov r15, r11
    r15 = v8203;

    // 0x1420e3b50: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7455;

    // 0x1420e3b57: or r15, rsi
    r15 = t377;

    // 0x1420e3b5a: imul rax, r15
    rax = t378;

    // 0x1420e3b62: add rdx, rax
    rdx = t379;

    // 0x1420e3b65: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2965;

    // 0x1420e3b6c: mov r10, qword ptr [rbp - 0x118]
    r10 = v3351;

    // 0x1420e3b76: mov rax, qword ptr [rbp - 0x130]
    rax = v2820;

    // 0x1420e3b7d: sub rax, r10
    rax = t380;

    // 0x1420e3b8a: add rbx, rax
    rbx = t381;

    // 0x1420e3b8d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6162;

    // 0x1420e3b91: or rdi, qword ptr [rbp - 0x60]
    rdi = t382;

    // 0x1420e3b95: or rsi, r14
    rsi = v8207;

    // 0x1420e3b9a: or rdi, qword ptr [rbp - 0x80]
    rdi = t383;

    // 0x1420e3b9e: setne al
    rax = t384;

    // 0x1420e3ba4: mov r14, qword ptr [rbp - 0x110]
    r14 = v3477;

    // 0x1420e3bab: or r14, qword ptr [rbp - 0x128]
    r14 = v3397;

    // 0x1420e3bb9: or rsi, r12
    rsi = t385;

    // 0x1420e3bbc: mov r10, r13
    r10 = v8125;

    // 0x1420e3bbf: or r10, rsi
    r10 = t386;

    // 0x1420e3bc2: or r10, r11
    r10 = t387;

    // 0x1420e3bc5: or r10, rax
    r10 = v8344;

    // 0x1420e3bc8: mov rax, qword ptr [rbp - 0x100]
    rax = v3371;

    // 0x1420e3bd2: imul rbx, r10
    rbx = t388;

    // 0x1420e3bd6: add rax, rbx
    rax = t389;

    // 0x1420e3bd9: mov rbx, rax
    rbx = v8372;

    // 0x1420e3bdc: mov rax, qword ptr [rbp - 0xc8]
    rax = v3011;

    // 0x1420e3be3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5703;

    // 0x1420e3bea: sub rdi, rax
    rdi = v8384;

    // 0x1420e3bed: imul rdi, r15
    rdi = t390;

    // 0x1420e3bf1: add rdi, rax
    rdi = v8394;

    // 0x1420e3bf4: or rsi, r11
    rsi = t391;

    // 0x1420e3bf7: mov r12, qword ptr [rbp - 0x50]
    r12 = v6556;

    // 0x1420e3bfb: or r12, qword ptr [rbp - 0x58]
    r12 = t392;

    // 0x1420e3bff: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2846;

    // 0x1420e3c0b: mov r15, qword ptr [rbp - 0x140]
    r15 = v3013;

    // 0x1420e3c12: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3065;

    // 0x1420e3c19: sub r15, rcx
    r15 = t393;

    // 0x1420e3c23: or r12, qword ptr [rbp - 0x70]
    r12 = t394;

    // 0x1420e3c27: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x1420e3c2e: mov r13, qword ptr [rbp - 0x28]
    r13 = v7619;

    // 0x1420e3c48: setne bl
    rbx = t395;

    // 0x1420e3c4b: or bl, r14b
    rbx = t395;

    // 0x1420e3c4e: and bl, al
    rbx = t396;

    // 0x1420e3c50: movzx eax, bl
    rax = t397;

    // 0x1420e3c53: or rax, rsi
    rax = t398;

    // 0x1420e3c56: imul rax, r15
    rax = t399;

    // 0x1420e3c5a: add rax, rcx
    rax = t400;

    // 0x1420e3c65: or r9d, 0xfff
    r9 = t401;

    // 0x1420e3c6c: neg r9d
    r9 = t402;

    // 0x1420e3c6f: lea eax, [r8 + r9]
    rax = t403;

    // 0x1420e3c73: add eax, 0xa4b28
    rax = t404;

    // 0x1420e3c78: shl rax, 0x2c
    rax = t405;

    // 0x1420e3c7c: add rax, qword ptr [rbp - 0xb0]
    rax = t406;

    // 0x1420e3c83: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3052;

    // 0x1420e3c8a: sub rdx, rax
    rdx = t407;

    // 0x1420e3c8d: imul rdx, r10
    rdx = t408;

    // 0x1420e3c91: add rdx, rax
    rdx = t409;

    // 0x1420e3cb6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8105;

    // 0x1420e3cbd: imul rdx, r8
    rdx = t410;

    // 0x1420e3ccb: add rax, rdx
    rax = t411;

    // 0x1420e3ce0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2998;

    // 0x1420e3cea: imul rax, qword ptr [rbp - 0x38]
    rax = v8681;

    // 0x1420e3cef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7103;

    // 0x1420e3cf3: add rcx, r10
    rcx = t412;

    // 0x1420e3cf6: sub rcx, rax
    rcx = t413;

    // 0x1420e3d03: add rdx, rcx
    rdx = t414;

    // 0x1420e3d06: imul rdx, qword ptr [rbp - 0x30]
    rdx = t415;

    // 0x1420e3d1f: add rsi, rdx
    rsi = t416;

    // 0x1420e3d34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6193;

    // 0x1420e3d38: imul rax, rcx
    rax = t417;

    // 0x1420e3d46: imul rdx, rcx
    rdx = t418;

    // 0x1420e3d54: add rsi, rdx
    rsi = t419;

    // 0x1420e3d57: imul rsi, qword ptr [rbp - 0x18]
    rsi = t420;

    // 0x1420e3d5c: sub rdx, rsi
    rdx = t421;

    // 0x1420e3d69: add rdi, rdx
    rdi = t422;

    // 0x1420e3d6c: imul rdi, r8
    rdi = t423;

    // 0x1420e3d70: sub rdx, rdi
    rdx = t424;

    // 0x1420e3d7d: add r8, rdx
    r8 = t425;

    // 0x1420e3d80: imul r8, qword ptr [rbp - 0x40]
    r8 = t426;

    // 0x1420e3d85: add rax, r10
    rax = t427;

    // 0x1420e3d88: add rax, rsi
    rax = t428;

    // 0x1420e3d8b: add rax, rdi
    rax = t429;

    // 0x1420e3d8e: add rax, r8
    rax = t430;

    // 0x1420e3d9b: add rcx, rax
    rcx = t431;

    // 0x1420e3d9e: add rcx, qword ptr [rbp - 0x28]
    rcx = t432;

    // 0x1420e3da9: pop rbp
    rbp = v2057;

    // 0x1403972d3: mov rsp, r12
    rsp = v8456;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8231;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8380;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8398;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8535;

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
    rdx = v8612;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403972e3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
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
    *(uint8_t*)0x7fff001fee77 = t440;
    *(uint8_t*)0x7fff001fee76 = t441;
    *(uint8_t*)0x7fff001fee75 = t442;
    *(uint8_t*)0x7fff001fee74 = t443;
    *(uint8_t*)0x7fff001fee73 = t444;
    *(uint8_t*)0x7fff001fee72 = t445;
    *(uint8_t*)0x7fff001fee71 = t446;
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
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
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
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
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
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t475;
    *(uint8_t*)0x7fff001fef3e = t476;
    *(uint8_t*)0x7fff001fef3d = t477;
    *(uint8_t*)0x7fff001fef3c = t478;
    *(uint8_t*)0x7fff001fef3b = t479;
    *(uint8_t*)0x7fff001fef3a = t480;
    *(uint8_t*)0x7fff001fef39 = t481;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t482;
    *(uint8_t*)0x7fff001fef46 = t483;
    *(uint8_t*)0x7fff001fef45 = t484;
    *(uint8_t*)0x7fff001fef44 = t485;
    *(uint8_t*)0x7fff001fef43 = t486;
    *(uint8_t*)0x7fff001fef42 = t487;
    *(uint8_t*)0x7fff001fef41 = t488;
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
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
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
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t503;
    *(uint8_t*)0x7fff001fef9e = t504;
    *(uint8_t*)0x7fff001fef9d = t505;
    *(uint8_t*)0x7fff001fef9c = t506;
    *(uint8_t*)0x7fff001fef9b = t507;
    *(uint8_t*)0x7fff001fef9a = t508;
    *(uint8_t*)0x7fff001fef99 = t509;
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
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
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

    // 0x1403d1589: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429fdb8d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429fdb9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1429fdbb0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420e2ab7: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420e2ac6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xd7;
    *(uint8_t*)0x7fff001fed5e = 0xe8;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0x70;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0x26;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1420e2ad7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t517;
    *(uint8_t*)0x7fff001fed06 = t518;
    *(uint8_t*)0x7fff001fed05 = t519;
    *(uint8_t*)0x7fff001fed04 = t520;
    *(uint8_t*)0x7fff001fed03 = t521;
    *(uint8_t*)0x7fff001fed02 = t522;
    *(uint8_t*)0x7fff001fed01 = t523;
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x1420e2ae6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t524;
    *(uint8_t*)0x7fff001fed86 = t525;
    *(uint8_t*)0x7fff001fed85 = t526;
    *(uint8_t*)0x7fff001fed84 = t527;
    *(uint8_t*)0x7fff001fed83 = t528;
    *(uint8_t*)0x7fff001fed82 = t529;
    *(uint8_t*)0x7fff001fed81 = t530;
    *(uint64_t*)0x7fff001fed80 = v2833;

    // 0x1420e2b03: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v2850;

    // 0x1420e2b1e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x81b54bf21c3aff57;

    // 0x1420e2b21: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1420e2b32: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x81b54bf21c3aff58;

    // 0x1420e2b39: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2905;

    // 0x1420e2b4e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t538;
    *(uint8_t*)0x7fff001fedf6 = t539;
    *(uint8_t*)0x7fff001fedf5 = t540;
    *(uint8_t*)0x7fff001fedf4 = t541;
    *(uint8_t*)0x7fff001fedf3 = t542;
    *(uint8_t*)0x7fff001fedf2 = t543;
    *(uint8_t*)0x7fff001fedf1 = t544;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x1420e2b75: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2965;

    // 0x1420e2b8e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2998;

    // 0x1420e2ba5: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t545;
    *(uint8_t*)0x7fff001fecf6 = t546;
    *(uint8_t*)0x7fff001fecf5 = t547;
    *(uint8_t*)0x7fff001fecf4 = t548;
    *(uint8_t*)0x7fff001fecf3 = t549;
    *(uint8_t*)0x7fff001fecf2 = t550;
    *(uint8_t*)0x7fff001fecf1 = t551;
    *(uint64_t*)0x7fff001fecf0 = v3013;

    // 0x1420e2bb4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t552;
    *(uint8_t*)0x7fff001fedfe = t553;
    *(uint8_t*)0x7fff001fedfd = t554;
    *(uint8_t*)0x7fff001fedfc = t555;
    *(uint8_t*)0x7fff001fedfb = t556;
    *(uint8_t*)0x7fff001fedfa = t557;
    *(uint8_t*)0x7fff001fedf9 = t558;
    *(uint64_t*)0x7fff001fedf8 = v3026;

    // 0x1420e2bc0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t559;
    *(uint8_t*)0x7fff001fee06 = t560;
    *(uint8_t*)0x7fff001fee05 = t561;
    *(uint8_t*)0x7fff001fee04 = t562;
    *(uint8_t*)0x7fff001fee03 = t563;
    *(uint8_t*)0x7fff001fee02 = t564;
    *(uint8_t*)0x7fff001fee01 = t565;
    *(uint64_t*)0x7fff001fee00 = v3039;

    // 0x1420e2bcc: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t566;
    *(uint8_t*)0x7fff001fecee = t567;
    *(uint8_t*)0x7fff001feced = t568;
    *(uint8_t*)0x7fff001fecec = t569;
    *(uint8_t*)0x7fff001feceb = t570;
    *(uint8_t*)0x7fff001fecea = t571;
    *(uint8_t*)0x7fff001fece9 = t572;
    *(uint64_t*)0x7fff001fece8 = v3052;

    // 0x1420e2bdb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x2;
    *(uint8_t*)0x7fff001fecfe = 0x3a;
    *(uint8_t*)0x7fff001fecfd = 0xec;
    *(uint8_t*)0x7fff001fecfc = 0x93;
    *(uint8_t*)0x7fff001fecfb = 0xb4;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xaf;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x1420e2c93: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3195;

    // 0x1420e2cb4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t573;
    *(uint8_t*)0x7fff001fed7e = t574;
    *(uint8_t*)0x7fff001fed7d = t575;
    *(uint8_t*)0x7fff001fed7c = t576;
    *(uint8_t*)0x7fff001fed7b = t577;
    *(uint8_t*)0x7fff001fed7a = t578;
    *(uint8_t*)0x7fff001fed79 = t579;
    *(uint64_t*)0x7fff001fed78 = v3288;

    // 0x1420e2cbe: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t580;
    *(uint8_t*)0x7fff001fed2e = t581;
    *(uint8_t*)0x7fff001fed2d = t582;
    *(uint8_t*)0x7fff001fed2c = t583;
    *(uint8_t*)0x7fff001fed2b = t584;
    *(uint8_t*)0x7fff001fed2a = t585;
    *(uint8_t*)0x7fff001fed29 = t586;
    *(uint64_t*)0x7fff001fed28 = v3307;

    // 0x1420e2cd2: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3328;

    // 0x1420e2ce6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa9;
    *(uint8_t*)0x7fff001fed1e = 0x2c;
    *(uint8_t*)0x7fff001fed1d = 0xa8;
    *(uint8_t*)0x7fff001fed1c = 0x8e;
    *(uint8_t*)0x7fff001fed1b = 0xf7;
    *(uint8_t*)0x7fff001fed1a = 0x3b;
    *(uint8_t*)0x7fff001fed19 = 0x90;
    *(uint64_t*)0x7fff001fed18 = v3351;

    // 0x1420e2cfa: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x4a;
    *(uint8_t*)0x7fff001fed36 = 0x10;
    *(uint8_t*)0x7fff001fed35 = 0x98;
    *(uint8_t*)0x7fff001fed34 = 0x92;
    *(uint8_t*)0x7fff001fed33 = 0xa5;
    *(uint8_t*)0x7fff001fed32 = 0x59;
    *(uint8_t*)0x7fff001fed31 = 0xa6;
    *(uint64_t*)0x7fff001fed30 = v3371;

    // 0x1420e2d06: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3397;

    // 0x1420e2d4d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3477;

    // 0x1420e2d61: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3499;

    // 0x1420e2d72: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0xca;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0x41;
    *(uint8_t*)0x7fff001fed73 = 0xf5;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0x1e;
    *(uint64_t*)0x7fff001fed70 = v2846;

    // 0x1420e2d89: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3011;

    // 0x1420e2d9e: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3082;

    // 0x1420e2dc1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t587;
    *(uint8_t*)0x7fff001fedce = t588;
    *(uint8_t*)0x7fff001fedcd = t589;
    *(uint8_t*)0x7fff001fedcc = t590;
    *(uint8_t*)0x7fff001fedcb = t591;
    *(uint8_t*)0x7fff001fedca = t592;
    *(uint8_t*)0x7fff001fedc9 = t593;
    *(uint64_t*)0x7fff001fedc8 = v3617;

    // 0x1420e2e2e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3734;

    // 0x1420e2e38: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3761;

    // 0x1420e2e41: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3780;

    // 0x1420e2e4d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3797;

    // 0x1420e2e5d: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1420e2e64: mov r12d, r10d
    *(bytes<0>*)<sym> = t594;

    // 0x1420e2e67: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3716;

    // 0x1420e2e6e: sub r10d, esi
    *(bytes<0>*)<sym> = t595;

    // 0x1420e2e7a: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x2;

    // 0x1420e2e80: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t596;

    // 0x1420e2e85: and edi, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1420e2e87: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint32_t*)0x7fff001feda0 = v3884;

    // 0x1420e2e8d: sub edx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1420e2e8f: add edx, 0x6e65
    *(bytes<0>*)<sym> = t602;

    // 0x1420e2e95: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t603;
    *(uint8_t*)0x7fff001fee26 = t604;
    *(uint8_t*)0x7fff001fee25 = t605;
    *(uint8_t*)0x7fff001fee24 = t606;
    *(uint8_t*)0x7fff001fee23 = t607;
    *(uint8_t*)0x7fff001fee22 = t608;
    *(uint8_t*)0x7fff001fee21 = t609;
    *(uint64_t*)0x7fff001fee20 = v3909;

    // 0x1420e2ea8: mov ebx, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x1420e2eab: and ebx, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x1420e2eba: and r12d, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1420e2ec4: and r9d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1420e2ec9: cmp r12d, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x1420e2ed3: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffffe;

    // 0x1420e2ee0: mov edx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x1420e2ee2: sub edx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1420e2ee6: add r8d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x1420e2eec: and eax, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1420e2ef0: cmp ebx, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1420e2ef7: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t620;

    // 0x1420e2f00: and eax, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1420e2f02: or eax, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x1420e2f08: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x1420e2f19: add eax, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x1420e2f1f: sub eax, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1420e2f26: add r10d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x1420e2f2e: and r10d, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x1420e2f33: cmp r10d, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x1420e2f3a: lea ecx, [r8 + rsi]
    *(bytes<0>*)<sym> = t628;

    // 0x1420e2f40: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t629;

    // 0x1420e2f49: and edx, esi
    *(bytes<0>*)<sym> = t630;

    // 0x1420e2f56: add edi, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x1420e2f59: add edx, eax
    *(bytes<0>*)<sym> = t632;

    // 0x1420e2f5b: shr edx, 0x13
    *(bytes<0>*)<sym> = t633;

    // 0x1420e2f5e: and edx, 1
    *(bytes<0>*)<sym> = t634;

    // 0x1420e2f74: cmp dword ptr [rbp - 0x98], r14d
    *(bytes<0>*)<sym> = t635;

    // 0x1420e2f7f: add ecx, esi
    *(bytes<0>*)<sym> = t636;

    // 0x1420e2f84: and r13d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x1420e2f89: cmp r15d, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x1420e2f92: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t637;

    // 0x1420e2f9c: and r15d, esi
    *(bytes<0>*)<sym> = t639;

    // 0x1420e2f9f: or r15d, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x1420e2fa2: add r15d, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1420e2fa5: shr r15d, 0x13
    *(bytes<0>*)<sym> = t642;

    // 0x1420e2fa9: and r15d, 1
    *(bytes<0>*)<sym> = t643;

    // 0x1420e30bb: lea edi, [rax + r11 + 4]
    *(bytes<0>*)<sym> = t644;

    // 0x1420e30fa: movzx eax, r15b
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1420e3102: imul ecx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x1420e3105: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v4820;

    // 0x1420e3109: imul edi, eax
    *(bytes<0>*)<sym> = t655;

    // 0x1420e310f: shr ecx, 0xb
    *(bytes<0>*)<sym> = t656;

    // 0x1420e3112: add ecx, 0x7e1
    *(bytes<0>*)<sym> = t657;

    // 0x1420e3118: imul ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1420e3137: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4884;

    // 0x1420e3143: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4905;

    // 0x1420e3147: add edi, 0x7fe
    *(bytes<0>*)<sym> = t659;

    // 0x1420e314d: and edi, 0x7ff
    *(bytes<0>*)<sym> = t660;

    // 0x1420e3153: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t661;
    *(uint8_t*)0x7fff001fedde = t662;
    *(uint8_t*)0x7fff001feddd = t663;
    *(uint8_t*)0x7fff001feddc = t664;
    *(uint8_t*)0x7fff001feddb = t665;
    *(uint8_t*)0x7fff001fedda = t666;
    *(uint8_t*)0x7fff001fedd9 = t667;
    *(uint64_t*)0x7fff001fedd8 = v4930;

    // 0x1420e315a: cmp di, 2
    *(bytes<0>*)<sym> = t668;

    // 0x1420e3162: add r13d, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x1420e319f: shl r13d, 0xb
    *(bytes<0>*)<sym> = t670;

    // 0x1420e31b3: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x49;
    *(uint8_t*)0x7fff001fed9e = 0xef;
    *(uint8_t*)0x7fff001fed9d = 0xe3;
    *(uint8_t*)0x7fff001fed9c = 0x4c;
    *(uint8_t*)0x7fff001fed9b = 0xa1;
    *(uint8_t*)0x7fff001fed9a = 0x65;
    *(uint8_t*)0x7fff001fed99 = 0xd6;
    *(uint64_t*)0x7fff001fed98 = v5052;

    // 0x1420e31be: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xb6;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0x9c;
    *(uint8_t*)0x7fff001feda4 = 0xb2;
    *(uint8_t*)0x7fff001feda3 = 0x5e;
    *(uint8_t*)0x7fff001feda2 = 0xba;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v5071;

    // 0x1420e31dc: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xec;
    *(uint64_t*)0x7fff001fed88 = v5112;

    // 0x1420e31ef: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x13f17f8accb6520;

    // 0x1420e31f8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5150;

    // 0x1420e3250: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3;
    *(uint64_t*)0x7fff001fed90 = v5249;

    // 0x1420e32c7: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420e32cf: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420e3313: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420e3322: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420e332e: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420e333e: add esi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1420e3340: add esi, 0xffff919b
    *(bytes<0>*)<sym> = t672;

    // 0x1420e334e: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420e337f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb4;
    *(uint8_t*)0x7fff001fedae = 0x73;
    *(uint8_t*)0x7fff001fedad = 0xee;
    *(uint8_t*)0x7fff001fedac = 0x7a;
    *(uint8_t*)0x7fff001fedab = 0xc7;
    *(uint8_t*)0x7fff001fedaa = 0xc8;
    *(uint8_t*)0x7fff001feda9 = 0xba;
    *(uint64_t*)0x7fff001feda8 = v5703;

    // 0x1420e33b2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xb4;
    *(uint8_t*)0x7fff001fedce = 0x73;
    *(uint8_t*)0x7fff001fedcd = 0xee;
    *(uint8_t*)0x7fff001fedcc = 0x7a;
    *(uint8_t*)0x7fff001fedcb = 0xc7;
    *(uint8_t*)0x7fff001fedca = 0xc8;
    *(uint8_t*)0x7fff001fedc9 = 0xba;
    *(uint64_t*)0x7fff001fedc8 = v5761;

    // 0x1420e3466: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t673;
    *(uint8_t*)0x7fff001fedd6 = t674;
    *(uint8_t*)0x7fff001fedd5 = t675;
    *(uint8_t*)0x7fff001fedd4 = t676;
    *(uint8_t*)0x7fff001fedd3 = t677;
    *(uint8_t*)0x7fff001fedd2 = t678;
    *(uint8_t*)0x7fff001fedd1 = t679;
    *(uint64_t*)0x7fff001fedd0 = v5963;

    // 0x1420e34a6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t680;
    *(uint8_t*)0x7fff001fedb6 = t681;
    *(uint8_t*)0x7fff001fedb5 = t682;
    *(uint8_t*)0x7fff001fedb4 = t683;
    *(uint8_t*)0x7fff001fedb3 = t684;
    *(uint8_t*)0x7fff001fedb2 = t685;
    *(uint8_t*)0x7fff001fedb1 = t686;
    *(uint64_t*)0x7fff001fedb0 = v6043;

    // 0x1420e34e3: mov word ptr [rdx + rcx], si
    *(uint8_t*)0x7fff001fece1 = t687;
    *(uint16_t*)0x7fff001fece0 = t688;

    // 0x1420e34eb: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t689;

    // 0x1420e34ef: add edx, 0xfffff800
    *(bytes<0>*)<sym> = t690;

    // 0x1420e350c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v6162;

    // 0x1420e3518: and ecx, edi
    *(bytes<0>*)<sym> = t698;

    // 0x1420e351a: or ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t699;

    // 0x1420e3520: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t700;
    *(uint8_t*)0x7fff001fee26 = t701;
    *(uint8_t*)0x7fff001fee25 = t702;
    *(uint8_t*)0x7fff001fee24 = t703;
    *(uint8_t*)0x7fff001fee23 = t704;
    *(uint8_t*)0x7fff001fee22 = t705;
    *(uint8_t*)0x7fff001fee21 = t706;
    *(uint64_t*)0x7fff001fee20 = v6193;

    // 0x1420e35b5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t707;
    *(uint8_t*)0x7fff001fedde = t708;
    *(uint8_t*)0x7fff001feddd = t709;
    *(uint8_t*)0x7fff001feddc = t710;
    *(uint8_t*)0x7fff001feddb = t711;
    *(uint8_t*)0x7fff001fedda = t712;
    *(uint8_t*)0x7fff001fedd9 = t713;
    *(uint64_t*)0x7fff001fedd8 = v6366;

    // 0x1420e35d0: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t714;
    *(uint8_t*)0x7fff001fedc6 = t715;
    *(uint8_t*)0x7fff001fedc5 = t716;
    *(uint8_t*)0x7fff001fedc4 = t717;
    *(uint8_t*)0x7fff001fedc3 = t718;
    *(uint8_t*)0x7fff001fedc2 = t719;
    *(uint8_t*)0x7fff001fedc1 = t720;
    *(uint64_t*)0x7fff001fedc0 = v6404;

    // 0x1420e35e9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6432;

    // 0x1420e3634: mov word ptr [r12 + rcx], dx
    *(uint8_t*)0x7fff001fece1 = t721;
    *(uint16_t*)0x7fff001fece0 = t722;

    // 0x1420e3655: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t723;
    *(uint8_t*)0x7fff001fede6 = t724;
    *(uint8_t*)0x7fff001fede5 = t725;
    *(uint8_t*)0x7fff001fede4 = t726;
    *(uint8_t*)0x7fff001fede3 = t727;
    *(uint8_t*)0x7fff001fede2 = t728;
    *(uint8_t*)0x7fff001fede1 = t729;
    *(uint64_t*)0x7fff001fede0 = v6556;

    // 0x1420e3684: movzx ecx, r13b
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x1420e3688: and r10d, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x1420e368b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t733;
    *(uint8_t*)0x7fff001fee1e = t734;
    *(uint8_t*)0x7fff001fee1d = t735;
    *(uint8_t*)0x7fff001fee1c = t736;
    *(uint8_t*)0x7fff001fee1b = t737;
    *(uint8_t*)0x7fff001fee1a = t738;
    *(uint8_t*)0x7fff001fee19 = t739;
    *(uint64_t*)0x7fff001fee18 = v6623;

    // 0x1420e36bd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1c3e20d9f3234ef0;

    // 0x1420e37ca: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7000;

    // 0x1420e37db: and r11d, edi
    *(bytes<0>*)<sym> = t740;

    // 0x1420e37de: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t741;
    *(uint8_t*)0x7fff001fee06 = t742;
    *(uint8_t*)0x7fff001fee05 = t743;
    *(uint8_t*)0x7fff001fee04 = t744;
    *(uint8_t*)0x7fff001fee03 = t745;
    *(uint8_t*)0x7fff001fee02 = t746;
    *(uint8_t*)0x7fff001fee01 = t747;
    *(uint64_t*)0x7fff001fee00 = v7034;

    // 0x1420e3811: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t748;
    *(uint8_t*)0x7fff001fedee = t749;
    *(uint8_t*)0x7fff001feded = t750;
    *(uint8_t*)0x7fff001fedec = t751;
    *(uint8_t*)0x7fff001fedeb = t752;
    *(uint8_t*)0x7fff001fedea = t753;
    *(uint8_t*)0x7fff001fede9 = t754;
    *(uint64_t*)0x7fff001fede8 = v7103;

    // 0x1420e3945: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7455;

    // 0x1420e3982: and r11d, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x1420e3985: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t756;
    *(uint8_t*)0x7fff001fee16 = t757;
    *(uint8_t*)0x7fff001fee15 = t758;
    *(uint8_t*)0x7fff001fee14 = t759;
    *(uint8_t*)0x7fff001fee13 = t760;
    *(uint8_t*)0x7fff001fee12 = t761;
    *(uint8_t*)0x7fff001fee11 = t762;
    *(uint64_t*)0x7fff001fee10 = v7537;

    // 0x1420e39b3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t763;
    *(uint8_t*)0x7fff001fee0e = t764;
    *(uint8_t*)0x7fff001fee0d = t765;
    *(uint8_t*)0x7fff001fee0c = t766;
    *(uint8_t*)0x7fff001fee0b = t767;
    *(uint8_t*)0x7fff001fee0a = t768;
    *(uint8_t*)0x7fff001fee09 = t769;
    *(uint64_t*)0x7fff001fee08 = v7619;

    // 0x1420e39c2: mov eax, r15d
    *(bytes<0>*)<sym> = t770;

    // 0x1420e39c5: and eax, 0x7376b
    *(bytes<0>*)<sym> = t771;

    // 0x1420e39ca: add eax, eax
    *(bytes<0>*)<sym> = t772;

    // 0x1420e39d1: lea r14d, [r15 + rcx]
    *(bytes<0>*)<sym> = t773;

    // 0x1420e39da: and r14d, edx
    *(bytes<0>*)<sym> = t774;

    // 0x1420e39dd: neg eax
    *(bytes<0>*)<sym> = t775;

    // 0x1420e39df: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t776;

    // 0x1420e39e3: add edi, 0x27376b
    *(bytes<0>*)<sym> = t777;

    // 0x1420e39e9: and edi, edx
    *(bytes<0>*)<sym> = t778;

    // 0x1420e39fe: and edx, 0x39d79
    *(bytes<0>*)<sym> = t779;

    // 0x1420e3a07: cmp r14d, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x1420e3a11: cmp edi, r14d
    *(bytes<0>*)<sym> = t781;

    // 0x1420e3a2d: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7785;

    // 0x1420e3a31: add esi, r10d
    *(bytes<0>*)<sym> = t782;

    // 0x1420e3a3a: lea r12d, [rsi + r14]
    *(bytes<0>*)<sym> = t783;

    // 0x1420e3a41: and ecx, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x1420e3a43: sub r12d, edx
    *(bytes<0>*)<sym> = t785;

    // 0x1420e3a46: sub r12d, r9d
    *(bytes<0>*)<sym> = t786;

    // 0x1420e3a49: and ebx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1420e3a5e: and r15d, 0x47653
    *(bytes<0>*)<sym> = t788;

    // 0x1420e3a67: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t789;

    // 0x1420e3a70: and eax, r10d
    *(bytes<0>*)<sym> = t790;

    // 0x1420e3a76: cmp ecx, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x1420e3a7d: or r8d, eax
    *(bytes<0>*)<sym> = t792;

    // 0x1420e3a82: cmp ebx, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x1420e3a89: add edx, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x1420e3a8f: and ecx, r9d
    *(bytes<0>*)<sym> = t795;

    // 0x1420e3a92: or ecx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x1420e3a94: add ecx, r15d
    *(bytes<0>*)<sym> = t797;

    // 0x1420e3a97: add r8d, r12d
    *(bytes<0>*)<sym> = t798;

    // 0x1420e3a9a: sub r8d, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x1420e3aaa: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t800;
    *(uint8_t*)0x7fff001fed86 = t801;
    *(uint8_t*)0x7fff001fed85 = t802;
    *(uint8_t*)0x7fff001fed84 = t803;
    *(uint8_t*)0x7fff001fed83 = t804;
    *(uint8_t*)0x7fff001fed82 = t805;
    *(uint8_t*)0x7fff001fed81 = t806;
    *(uint64_t*)0x7fff001fed80 = v8015;

    // 0x1420e3ab1: lea r9d, [r8 + 0xa3b29]
    *(bytes<0>*)<sym> = t807;

    // 0x1420e3ada: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v8065;

    // 0x1420e3b03: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t808;
    *(uint8_t*)0x7fff001fed7e = t809;
    *(uint8_t*)0x7fff001fed7d = t810;
    *(uint8_t*)0x7fff001fed7c = t811;
    *(uint8_t*)0x7fff001fed7b = t812;
    *(uint8_t*)0x7fff001fed7a = t813;
    *(uint8_t*)0x7fff001fed79 = t814;
    *(uint64_t*)0x7fff001fed78 = v8105;

    // 0x1420e3b10: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t815;
    *(uint8_t*)0x7fff001fee1e = t816;
    *(uint8_t*)0x7fff001fee1d = t817;
    *(uint8_t*)0x7fff001fee1c = t818;
    *(uint8_t*)0x7fff001fee1b = t819;
    *(uint8_t*)0x7fff001fee1a = t820;
    *(uint8_t*)0x7fff001fee19 = t821;
    *(uint64_t*)0x7fff001fee18 = v8088;

    // 0x1420e3b5e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t822;
    *(uint8_t*)0x7fff001fedf6 = t823;
    *(uint8_t*)0x7fff001fedf5 = t824;
    *(uint8_t*)0x7fff001fedf4 = t825;
    *(uint8_t*)0x7fff001fedf3 = t826;
    *(uint8_t*)0x7fff001fedf2 = t827;
    *(uint8_t*)0x7fff001fedf1 = t828;
    *(uint64_t*)0x7fff001fedf0 = v8209;

    // 0x1420e3c32: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t829;
    *(uint8_t*)0x7fff001fee46 = t830;
    *(uint8_t*)0x7fff001fee45 = t831;
    *(uint8_t*)0x7fff001fee44 = t832;
    *(uint8_t*)0x7fff001fee43 = t833;
    *(uint8_t*)0x7fff001fee42 = t834;
    *(uint8_t*)0x7fff001fee41 = t835;
    *(uint64_t*)0x7fff001fee40 = v8458;

    // 0x1420e3c36: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t836;
    *(uint8_t*)0x7fff001fee4e = t837;
    *(uint8_t*)0x7fff001fee4d = t838;
    *(uint8_t*)0x7fff001fee4c = t839;
    *(uint8_t*)0x7fff001fee4b = t840;
    *(uint8_t*)0x7fff001fee4a = t841;
    *(uint8_t*)0x7fff001fee49 = t842;
    *(uint64_t*)0x7fff001fee48 = v8231;

    // 0x1420e3c3b: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t843;
    *(uint8_t*)0x7fff001fee76 = t844;
    *(uint8_t*)0x7fff001fee75 = t845;
    *(uint8_t*)0x7fff001fee74 = t846;
    *(uint8_t*)0x7fff001fee73 = t847;
    *(uint8_t*)0x7fff001fee72 = t848;
    *(uint8_t*)0x7fff001fee71 = t849;
    *(uint64_t*)0x7fff001fee70 = v8380;

    // 0x1420e3c40: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t850;
    *(uint8_t*)0x7fff001fef36 = t851;
    *(uint8_t*)0x7fff001fef35 = t852;
    *(uint8_t*)0x7fff001fef34 = t853;
    *(uint8_t*)0x7fff001fef33 = t854;
    *(uint8_t*)0x7fff001fef32 = t855;
    *(uint8_t*)0x7fff001fef31 = t856;
    *(uint64_t*)0x7fff001fef30 = v8398;

    // 0x1420e3c50: movzx eax, bl
    *(bytes<0>*)<sym> = t857;
    *(bytes<0>*)<sym> = t858;

    // 0x1420e3c5d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t859;
    *(uint8_t*)0x7fff001fef46 = t860;
    *(uint8_t*)0x7fff001fef45 = t861;
    *(uint8_t*)0x7fff001fef44 = t862;
    *(uint8_t*)0x7fff001fef43 = t863;
    *(uint8_t*)0x7fff001fef42 = t864;
    *(uint8_t*)0x7fff001fef41 = t865;
    *(uint64_t*)0x7fff001fef40 = v8535;

    // 0x1420e3c65: or r9d, 0xfff
    *(bytes<0>*)<sym> = t866;

    // 0x1420e3c6c: neg r9d
    *(bytes<0>*)<sym> = t867;

    // 0x1420e3c6f: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t868;

    // 0x1420e3c73: add eax, 0xa4b28
    *(bytes<0>*)<sym> = t869;

    // 0x1420e3c94: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t870;
    *(uint8_t*)0x7fff001fefb6 = t871;
    *(uint8_t*)0x7fff001fefb5 = t872;
    *(uint8_t*)0x7fff001fefb4 = t873;
    *(uint8_t*)0x7fff001fefb3 = t874;
    *(uint8_t*)0x7fff001fefb2 = t875;
    *(uint8_t*)0x7fff001fefb1 = t876;
    *(uint64_t*)0x7fff001fefb0 = v8612;

    // 0x1420e3cce: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t877;
    *(uint8_t*)0x7fff001fefde = t878;
    *(uint8_t*)0x7fff001fefdd = t879;
    *(uint8_t*)0x7fff001fefdc = t880;
    *(uint8_t*)0x7fff001fefdb = t881;
    *(uint8_t*)0x7fff001fefda = t882;
    *(uint8_t*)0x7fff001fefd9 = t883;
    *(uint64_t*)0x7fff001fefd8 = v8658;

    // 0x1420e3d22: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v8743;

    // 0x1403972d6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1403972db;

    // 0x1403972e3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1403972e7;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t891;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t891;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t892;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t892;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t893;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t893;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t894;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t894;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t895;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t895;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t896;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t896;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t897;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t897;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t898;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t898;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t899;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t899;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t900;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t900;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t901;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t901;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t902;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t902;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t903;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t903;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t904;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t904;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t905;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t905;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t906;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t906;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t907;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t907;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t908;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t908;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t909;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t909;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t910;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t910;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t911;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t911;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t912;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t912;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t913;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t913;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t914;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t914;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t915;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t915;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t916;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t916;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t917;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t917;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t918;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t918;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t919;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t919;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t920;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t920;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t921;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t921;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t922;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t922;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t923;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t923;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t924;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t924;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t925;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t925;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t926;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t926;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t927;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t927;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t928;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t928;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t929;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t929;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t930;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t930;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t931;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t931;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t932;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t932;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t933;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t933;
```

# Devirtualized pseudocode — chain driver_1403fddcf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fddcf` |
| seed | `0x23e0e55b080c0816` |
| insns_emulated | `3593` |
| expected_insns | `1071` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1338` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1007 |
| raw mem_writes | 6092 |
| stmts after lifting | 2263 |
| constant-only writes before fold | 1154 |
| constant-only writes after fold  | 1154 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 554 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x133a
```

## CSE common sub-expressions

```
    t1 = (v2971 + v2055)
    t2 = (v3129 & v3127)
    t3 = (0x28 + v3000)
    t4 = (v3149 & v3127)
    t5 = (v3158 >> 0x26)
    t6 = zext<?>(v3175)
    t7 = zext<?>(v3180)
    t8 = (v3181 << 0x26)
    t9 = (v3151 - v2907)
   t10 = (v3196 + v3189)
   t11 = (0x30 + v3000)
   t12 = (v3309 & v3127)
   t13 = zext<?>(v3328)
   t14 = (v3329 << 0x26)
   t15 = (v3311 - v2907)
   t16 = (v3344 + v3337)
   t17 = (v3352 - v3305)
   t18 = (v3371 - v3410)
   t19 = (0x38 + v3000)
   t20 = (v3443 & v3318)
   t21 = zext<?>(v3460)
   t22 = zext<?>(v3474)
   t23 = (v3475 << 0x26)
   t24 = (v3445 - v2907)
   t25 = (v3490 + v3483)
   t26 = zext<?>(v3534)
   t27 = zext<?>(v3539)
   t28 = (v3547 >> 0x1e)
   t29 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3573)
   t31 = (v3582 << 0x1e)
   t32 = (v3540 | v3584)
   t33 = (v3598 >> 0x3c)
   t34 = concat(extract<63:8>(v3574), ((v3623 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, (((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3611)))
   t37 = zext<?>(v3643)
   t38 = (v3644 << 0x3c)
   t39 = (v3591 & v3653)
   t40 = (v3655 | v3646)
   t41 = (v3669 - v3662)
   t42 = (v3679 + v3662)
   t43 = (v3710 - v3683)
   t44 = (v3702 + v3712)
   t45 = (0x40 + v3000)
   t46 = (v3734 & v3318)
   t47 = zext<?>(v3751)
   t48 = zext<?>(v3754)
   t49 = (v3755 << 0x26)
   t50 = (v3736 - v3683)
   t51 = (v3770 + v3763)
   t52 = (v3683 + v3730)
   t53 = (v3778 - v3730)
   t54 = (v2979 - v4340)
   t55 = (v4352 - v4376)
   t56 = (v4368 + v4376)
   t57 = (v4724 ^ v4720)
   t58 = (v4726 * v4720)
   t59 = (v4737 >> 0x3c)
   t60 = (v4746 >> 0x20)
   t61 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t62 = (v4755 ^ v4733)
   t63 = (v4785 * v4720)
   t64 = (v4798 ^ v4796)
   t65 = (v4800 * v4796)
   t66 = (v4811 >> 0x3c)
   t67 = (v4820 >> 0x20)
   t68 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t69 = (v4838 ^ v4836)
   t70 = (v4840 * v4836)
   t71 = (v4851 >> 0x3c)
   t72 = (v4860 >> 0x20)
   t73 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t74 = (v4829 ^ v4807)
   t75 = (v4876 * v4796)
   t76 = (v4869 ^ v4847)
   t77 = (v4887 * v4836)
   t78 = (v4883 ^ v4792)
   t79 = (v4916 + v4898)
   t80 = (v4894 ^ v4792)
   t81 = (v4933 ^ v4926)
   t82 = concat(0x0, ((v4947 == 0) ? 0x1 : 0x0))
   t83 = (v4964 ^ v4962)
   t84 = (v4966 * v4962)
   t85 = (v4977 >> 0x3c)
   t86 = (v4986 >> 0x20)
   t87 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t88 = (v4995 ^ v4973)
   t89 = (v5002 * v4962)
   t90 = (v5009 ^ v4792)
   t91 = (v5020 ^ v5013)
   t92 = concat(0x0, ((v5034 == 0) ? 0x1 : 0x0))
   t93 = (v5029 | v4942)
   t94 = concat(0x0, ((v5061 == 1) ? 0x1 : 0x0))
   t95 = (v5067 ^ v5065)
   t96 = (v5069 * v5065)
   t97 = (v5080 >> 0x3c)
   t98 = (v5089 >> 0x20)
   t99 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
  t100 = (v5098 ^ v5076)
  t101 = (v5105 * v5065)
  t102 = (v5112 ^ v4792)
  t103 = concat(0x0, ((v5145 == 0) ? 0x1 : 0x0))
  t104 = concat(0x0, ((v5145 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5206)
  t106 = (v4918 * v5207)
  t107 = (v5418 - v5394)
  t108 = (v5428 + v5394)
  t109 = (v5638 - v5630)
  t110 = (v5648 + v5640)
  t111 = (v5672 ^ v5670)
  t112 = (v5674 * v5670)
  t113 = (v5685 >> 0x3c)
  t114 = (v5694 >> 0x20)
  t115 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
  t116 = (v5703 ^ v5681)
  t117 = (v5719 ^ v5717)
  t118 = (v5721 * v5717)
  t119 = (v5732 >> 0x3c)
  t120 = (v5741 >> 0x20)
  t121 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
  t122 = (v5710 * v5670)
  t123 = (v5750 ^ v5728)
  t124 = (v5761 * v5717)
  t125 = (v5768 ^ v5757)
  t126 = (v5781 ^ v5779)
  t127 = (v5783 * v5779)
  t128 = (v5794 >> 0x3c)
  t129 = (v5803 >> 0x20)
  t130 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
  t131 = (v5819 ^ v5772)
  t132 = (v5812 ^ v5790)
  t133 = (v5828 * v5779)
  t134 = (v5835 ^ v5757)
  t135 = (v5846 ^ v5839)
  t136 = (v5848 | v5821)
  t137 = (v5864 ^ v5862)
  t138 = (v5866 * v5862)
  t139 = (v5877 >> 0x3c)
  t140 = (v5886 >> 0x20)
  t141 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
  t142 = (v5895 ^ v5873)
  t143 = (v5902 * v5862)
  t144 = (v5909 ^ v5757)
  t145 = (v5920 ^ v5913)
  t146 = (v5953 - v5662)
  t147 = (v5922 | v5855)
  t148 = concat(0x0, ((v5985 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5991)
  t150 = (v4722 ^ v5999)
  t151 = (v6001 * v5999)
  t152 = (v6012 >> 0x3c)
  t153 = (v6021 >> 0x20)
  t154 = (v6023 >> (zext<64>(extract<7:0>(v6014)) & 0x3f))
  t155 = (v6030 ^ v6008)
  t156 = (v6037 * v5999)
  t157 = (v6044 ^ v5757)
  t158 = (v6048 - v5662)
  t159 = (v6055 - v5976)
  t160 = (v6111 + v6063)
  t161 = (v6113 * v5992)
  t162 = (v5976 + v6185)
  t163 = (v6200 + v5662)
  t164 = (v6210 - v6202)
  t165 = (v6486 - v5662)
  t166 = (v6493 - v5976)
  t167 = (v6501 - v6185)
  t168 = (v6525 + v6517)
  t169 = (v6202 + v2792)
  t170 = (v6551 + v6543)
  t171 = (v6627 * v5207)
  t172 = (v5992 | v5963)
  t173 = -(v6639)
  t174 = (v6712 - v6639)
  t175 = (v6719 - v6706)
  t176 = (v6735 + v6727)
  t177 = (v6749 & v6745)
  t178 = (v6751 + v6751)
  t179 = (v6747 + v6745)
  t180 = (v6766 - v6758)
  t181 = (v6737 * v6647)
  t182 = (v6639 + v6706)
  t183 = (v6782 + v6778)
  t184 = (v6768 & v6801)
  t185 = (v6810 >> 0x26)
  t186 = (v6747 >> 0x25)
  t187 = zext<?>(v6826)
  t188 = (v6770 & v6801)
  t189 = concat(0x0, (((~(v6852) & ~(v6856)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6860)
  t191 = zext<?>(v6876)
  t192 = zext<?>(v6885)
  t193 = (v6836 - v6639)
  t194 = zext<?>(v6902)
  t195 = (v6903 << 0x26)
  t196 = (v6894 + v6911)
  t197 = (v6918 - v6706)
  t198 = (v6926 - v6778)
  t199 = (v6956 - v6963)
  t200 = (v6973 + v6965)
  t201 = (v6975 * v6647)
  t202 = (v6998 - v6963)
  t203 = (v7000 - v6994)
  t204 = (v7031 + v6963)
  t205 = (v7071 - v7073)
  t206 = concat(extract<63:8>(v6994), 0x0)
  t207 = concat(extract<63:8>(v6861), 0x1)
  t208 = concat(extract<63:8>(v6861), 0x0)
  t209 = (v7126 * v7075)
  t210 = (v7133 + v7073)
  t211 = zext<?>(v7151)
  t212 = zext<?>(v7159)
  t213 = zext<?>(v7164)
  t214 = zext<?>(v7184)
  t215 = zext<?>(v7192)
  t216 = (v7202 >> 0x1e)
  t217 = zext<?>(v7233)
  t218 = zext<?>(v7236)
  t219 = concat(0x0, (((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7278)
  t222 = zext<?>(v7289)
  t223 = zext<?>(v7297)
  t224 = zext<?>(v7306)
  t225 = zext<?>(v7315)
  t226 = (v7307 << 0x1e)
  t227 = (v7193 | v7323)
  t228 = (v7344 >> 0x3c)
  t229 = concat(0x0, extract<7:0>(v7346))
  t230 = zext<?>(v7395)
  t231 = concat(extract<63:8>(v7396), ((v7409 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7368) & ~(v7372)) == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v7461), (((~(v7429) & ~(v7433)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7487)
  t236 = zext<?>(v7496)
  t237 = concat(extract<63:8>(v6946), ((v7510 == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, (extract<7:0>(v7346) + (((((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7368) & ~(v7372)) == 1) ? 0x1 : 0x0))))
  t239 = concat(0x0, ((((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0) & ((v7510 == 1) ? 0x1 : 0x0)))
  t240 = concat(0x0, (((((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0) & ((v7510 == 1) ? 0x1 : 0x0)) | (((~(v7429) & ~(v7433)) == 1) ? 0x1 : 0x0)))
  t241 = concat(0x0, ((((((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0) & ((v7510 == 1) ? 0x1 : 0x0)) | (((~(v7429) & ~(v7433)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7346)))
  t242 = concat(0x0, ((extract<7:0>(v7346) + (((((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7368) & ~(v7372)) == 1) ? 0x1 : 0x0))) - ((((((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0) & ((v7510 == 1) ? 0x1 : 0x0)) | (((~(v7429) & ~(v7433)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7346))))
  t243 = (v7330 & v7560)
  t244 = zext<?>(v7570)
  t245 = (v7571 << 0x3c)
  t246 = (v7562 | v7573)
  t247 = (v7589 | v7591)
  t248 = (v7587 + v7591)
  t249 = (v7600 - v7593)
  t250 = (v7602 & v7614)
  t251 = (v7591 >> 0x25)
  t252 = zext<?>(v7646)
  t253 = zext<?>(v7662)
  t254 = (v7604 & v7614)
  t255 = zext<?>(v7686)
  t256 = (v7687 << 0x25)
  t257 = (v7695 | v7671)
  t258 = (v7702 - v7580)
  t259 = (v7719 + v7580)
  t260 = (v7733 - v7723)
  t261 = (v7735 * v7743)
  t262 = (v7749 - v7723)
  t263 = (v7723 + v7745)
  t264 = (v7751 - v7745)
  t265 = (v7838 * v7743)
  t266 = (v7820 - v7846)
  t267 = (v7850 - v7816)
  t268 = (v7846 + v7828)
  t269 = (0x90 + v7731)
  t270 = (v7888 & v7890)
  t271 = zext<?>(v7909)
  t272 = (v7910 << 0x26)
  t273 = (v7929 | v7892)
  t274 = (v7943 - v7945)
  t275 = (v7978 | v5147)
  t276 = (v7987 | v7980)
  t277 = (v7989 | v7717)
  t278 = -(v8003)
  t279 = (v7996 * v8007)
  t280 = (v8015 + v8003)
  t281 = (v8027 - v8019)
  t282 = (v8029 * v7743)
  t283 = (v7936 - v8019)
  t284 = (v8041 - v8037)
  t285 = (v8037 + v8019)
  t286 = (v8090 - v8088)
  t287 = (v8100 + v8092)
  t288 = (v8088 + v2792)
  t289 = (v8120 + v8118)
  t290 = (v8155 * v8157)
  t291 = (v8163 * v8157)
  t292 = (v8169 + v8165)
  t293 = (v8165 - v8179)
  t294 = (v8191 + v8183)
  t295 = (v8213 + v8205)
  t296 = (v8215 * v7743)
  t297 = (v8205 - v8223)
  t298 = (v8235 + v8227)
  t299 = (v8257 + v8249)
  t300 = (v8159 + v2820)
  t301 = (v8271 + v8179)
  t302 = (v8287 + v8223)
  t303 = (v8319 + v8311)
  t304 = (v8321 + v7437)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v2805)
  t390 = extract<55:48>(v2805)
  t391 = extract<47:40>(v2805)
  t392 = extract<39:32>(v2805)
  t393 = extract<31:24>(v2805)
  t394 = extract<23:16>(v2805)
  t395 = extract<15:8>(v2805)
  t396 = extract<63:56>(v2987)
  t397 = extract<55:48>(v2987)
  t398 = extract<47:40>(v2987)
  t399 = extract<39:32>(v2987)
  t400 = extract<31:24>(v2987)
  t401 = extract<23:16>(v2987)
  t402 = extract<15:8>(v2987)
  t403 = extract<63:56>(v3002)
  t404 = extract<55:48>(v3002)
  t405 = extract<47:40>(v3002)
  t406 = extract<39:32>(v3002)
  t407 = extract<31:24>(v3002)
  t408 = extract<23:16>(v3002)
  t409 = extract<15:8>(v3002)
  t410 = extract<63:56>(v3015)
  t411 = extract<55:48>(v3015)
  t412 = extract<47:40>(v3015)
  t413 = extract<39:32>(v3015)
  t414 = extract<31:24>(v3015)
  t415 = extract<23:16>(v3015)
  t416 = extract<15:8>(v3015)
  t417 = extract<63:56>(v3041)
  t418 = extract<55:48>(v3041)
  t419 = extract<47:40>(v3041)
  t420 = extract<39:32>(v3041)
  t421 = extract<31:24>(v3041)
  t422 = extract<23:16>(v3041)
  t423 = extract<15:8>(v3041)
  t424 = extract<63:56>(v3054)
  t425 = extract<55:48>(v3054)
  t426 = extract<47:40>(v3054)
  t427 = extract<39:32>(v3054)
  t428 = extract<31:24>(v3054)
  t429 = extract<23:16>(v3054)
  t430 = extract<15:8>(v3054)
  t431 = extract<63:56>(v3067)
  t432 = extract<55:48>(v3067)
  t433 = extract<47:40>(v3067)
  t434 = extract<39:32>(v3067)
  t435 = extract<31:24>(v3067)
  t436 = extract<23:16>(v3067)
  t437 = extract<15:8>(v3067)
  t438 = extract<63:56>(v3080)
  t439 = extract<55:48>(v3080)
  t440 = extract<47:40>(v3080)
  t441 = extract<39:32>(v3080)
  t442 = extract<31:24>(v3080)
  t443 = extract<23:16>(v3080)
  t444 = extract<15:8>(v3080)
  t445 = extract<63:56>(v3131)
  t446 = extract<55:48>(v3131)
  t447 = extract<47:40>(v3131)
  t448 = extract<39:32>(v3131)
  t449 = extract<31:24>(v3131)
  t450 = extract<23:16>(v3131)
  t451 = extract<15:8>(v3131)
  t452 = (v3151 - v3131)
  t453 = extract<31:0>(v3160)
  t454 = (v3175 + zext<?>(v3169))
  t455 = (v3311 - 0x30)
  t456 = (extract<31:0>(v3160) + zext<?>(v3322))
  t457 = extract<63:56>(v3424)
  t458 = extract<55:48>(v3424)
  t459 = extract<47:40>(v3424)
  t460 = extract<39:32>(v3424)
  t461 = extract<31:24>(v3424)
  t462 = extract<23:16>(v3424)
  t463 = extract<15:8>(v3424)
  t464 = (v3445 - 0x38)
  t465 = extract<31:0>(v3178)
  t466 = extract<63:56>(v3178)
  t467 = extract<55:48>(v3178)
  t468 = extract<47:40>(v3178)
  t469 = extract<39:32>(v3178)
  t470 = extract<31:24>(v3178)
  t471 = extract<23:16>(v3178)
  t472 = extract<15:8>(v3178)
  t473 = (v3460 + zext<?>(v3454))
  t474 = extract<31:0>((0x48 + v3000))
  t475 = (v3534 & 0x3fffffff)
  t476 = (v3539 - 0x48)
  t477 = (extract<31:0>(v3549) + extract<31:0>(v3571))
  t478 = extract<63:56>(v3000)
  t479 = extract<55:48>(v3000)
  t480 = extract<47:40>(v3000)
  t481 = extract<39:32>(v3000)
  t482 = extract<31:24>(v3000)
  t483 = extract<23:16>(v3000)
  t484 = extract<15:8>(v3000)
  t485 = (v3573 & 0x3fffffff)
  t486 = ((((v3565 == 1) ? 0x1 : 0x0) & ((v3623 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3611))
  t487 = zext<?>(v3642)
  t488 = (v3736 - v3131)
  t489 = (v3751 + zext<?>(v3745))
  t490 = extract<63:56>(v4898)
  t491 = extract<55:48>(v4898)
  t492 = extract<47:40>(v4898)
  t493 = extract<39:32>(v4898)
  t494 = extract<31:24>(v4898)
  t495 = extract<23:16>(v4898)
  t496 = extract<15:8>(v4898)
  t497 = (v5116 - v5123)
  t498 = (extract<31:0>(v5162) & extract<31:0>(v5063))
  t499 = extract<63:56>(v5207)
  t500 = extract<55:48>(v5207)
  t501 = extract<47:40>(v5207)
  t502 = extract<39:32>(v5207)
  t503 = extract<31:24>(v5206)
  t504 = extract<23:16>(v5206)
  t505 = extract<15:8>(v5206)
  t506 = (extract<31:0>(v5989) & 0x1)
  t507 = extract<63:56>(v6576)
  t508 = extract<55:48>(v6576)
  t509 = extract<47:40>(v6576)
  t510 = extract<39:32>(v6576)
  t511 = extract<31:24>(v6576)
  t512 = extract<23:16>(v6576)
  t513 = extract<15:8>(v6576)
  t514 = (extract<31:0>(v6819) & 0x11d7ae4)
  t515 = (v6836 - v6803)
  t516 = (extract<31:0>(v6858) | v6826)
  t517 = (v6803 - v6745)
  t518 = (extract<31:0>(v6812) + zext<?>(v6870))
  t519 = (v6876 - v6860)
  t520 = (v6885 + 0x28ebd72)
  t521 = extract<63:56>(v6647)
  t522 = extract<55:48>(v6647)
  t523 = extract<47:40>(v6647)
  t524 = extract<39:32>(v6647)
  t525 = extract<31:24>(v6647)
  t526 = extract<23:16>(v6647)
  t527 = extract<15:8>(v6647)
  t528 = extract<63:56>(v7039)
  t529 = extract<55:48>(v7039)
  t530 = extract<47:40>(v7039)
  t531 = extract<39:32>(v7039)
  t532 = extract<31:24>(v7039)
  t533 = extract<23:16>(v7039)
  t534 = extract<15:8>(v7039)
  t535 = (0xf0b15c3a | extract<31:0>(v7149))
  t536 = extract<31:0>((v7145 + v7149))
  t537 = (v7159 - v7151)
  t538 = (v7159 & 0x3fffffff)
  t539 = (v7164 & 0x3fffffff)
  t540 = extract<31:0>((v7217 + v7206))
  t541 = (0x3 | extract<31:0>(v7206))
  t542 = (0x30b15c3a - v7184)
  t543 = (v7192 - v7184)
  t544 = (v7233 + extract<31:0>(v7259))
  t545 = (v7278 & 0x3fffffff)
  t546 = (v7278 - v7236)
  t547 = (v7297 - extract<31:0>(v7276))
  t548 = (0x3fffffff & v7306)
  t549 = extract<7:0>(v7346)
  t550 = (0x3 - v7289)
  t551 = (extract<31:0>(v7206) + extract<31:0>(v7259))
  t552 = (v7395 & 0x3fffffff)
  t553 = (v7315 - v7289)
  t554 = extract<63:56>(v7437)
  t555 = extract<55:48>(v7437)
  t556 = extract<47:40>(v7437)
  t557 = extract<39:32>(v7437)
  t558 = extract<31:24>(v7437)
  t559 = extract<23:16>(v7437)
  t560 = extract<15:8>(v7437)
  t561 = extract<63:56>(v6946)
  t562 = extract<55:48>(v6946)
  t563 = extract<47:40>(v6946)
  t564 = extract<39:32>(v6946)
  t565 = extract<31:24>(v6946)
  t566 = extract<23:16>(v6946)
  t567 = extract<15:8>(v6946)
  t568 = extract<63:56>(v7461)
  t569 = extract<55:48>(v7461)
  t570 = extract<47:40>(v7461)
  t571 = extract<39:32>(v7461)
  t572 = extract<31:24>(v7461)
  t573 = extract<23:16>(v7461)
  t574 = extract<15:8>(v7461)
  t575 = extract<63:56>(v7137)
  t576 = extract<55:48>(v7137)
  t577 = extract<47:40>(v7137)
  t578 = extract<39:32>(v7137)
  t579 = extract<31:24>(v7137)
  t580 = extract<23:16>(v7137)
  t581 = extract<15:8>(v7137)
  t582 = (v7236 + extract<31:0>(v7276))
  t583 = -(v7487)
  t584 = (v7496 & 0x3fffffff)
  t585 = ((extract<7:0>(v7346) + (((((~(v7253) & ~(v7257)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7368) & ~(v7372)) == 1) ? 0x1 : 0x0))) - ((((((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0) & ((v7510 == 1) ? 0x1 : 0x0)) | (((~(v7429) & ~(v7433)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7346)))
  t586 = zext<?>(v7569)
  t587 = extract<31:0>(v7637)
  t588 = (v7623 - v7616)
  t589 = (extract<31:0>(v7637) + zext<?>(v7656))
  t590 = (v7623 - v7671)
  t591 = (v7662 - (v7646 + zext<?>(v7680)))
  t592 = extract<63:56>(v7781)
  t593 = extract<55:48>(v7781)
  t594 = extract<47:40>(v7781)
  t595 = extract<39:32>(v7781)
  t596 = extract<31:24>(v7781)
  t597 = extract<23:16>(v7781)
  t598 = extract<15:8>(v7781)
  t599 = (v7892 - v3131)
  t600 = (extract<31:0>(v7907) + zext<?>(v7901))
  t601 = extract<63:56>(v7886)
  t602 = extract<55:48>(v7886)
  t603 = extract<47:40>(v7886)
  t604 = extract<39:32>(v7886)
  t605 = extract<31:24>(v7886)
  t606 = extract<23:16>(v7886)
  t607 = extract<15:8>(v7886)
  t608 = extract<63:56>(v7959)
  t609 = extract<55:48>(v7959)
  t610 = extract<47:40>(v7959)
  t611 = extract<39:32>(v7959)
  t612 = extract<31:24>(v7959)
  t613 = extract<23:16>(v7959)
  t614 = extract<15:8>(v7959)
  t615 = extract<63:56>(v8069)
  t616 = extract<55:48>(v8069)
  t617 = extract<47:40>(v8069)
  t618 = extract<39:32>(v8069)
  t619 = extract<31:24>(v8069)
  t620 = extract<23:16>(v8069)
  t621 = extract<15:8>(v8069)
  t622 = extract<63:56>(v8136)
  t623 = extract<55:48>(v8136)
  t624 = extract<47:40>(v8136)
  t625 = extract<39:32>(v8136)
  t626 = extract<31:24>(v8136)
  t627 = extract<23:16>(v8136)
  t628 = extract<15:8>(v8136)
  t629 = extract<7:0>(v8395)
  t630 = (0x2 * extract<7:0>(v8395))
  t631 = (0x3 * extract<7:0>(v8395))
  t632 = (0x4 * extract<7:0>(v8395))
  t633 = (0x5 * extract<7:0>(v8395))
  t634 = (0x6 * extract<7:0>(v8395))
  t635 = (0x7 * extract<7:0>(v8395))
  t636 = (0x8 * extract<7:0>(v8395))
  t637 = (0x9 * extract<7:0>(v8395))
  t638 = (0xa * extract<7:0>(v8395))
  t639 = (0xb * extract<7:0>(v8395))
  t640 = (0xc * extract<7:0>(v8395))
  t641 = (0xd * extract<7:0>(v8395))
  t642 = (0xe * extract<7:0>(v8395))
  t643 = (0xf * extract<7:0>(v8395))
  t644 = (0x10 * extract<7:0>(v8395))
  t645 = (0x11 * extract<7:0>(v8395))
  t646 = (0x12 * extract<7:0>(v8395))
  t647 = (0x13 * extract<7:0>(v8395))
  t648 = (0x14 * extract<7:0>(v8395))
  t649 = (0x15 * extract<7:0>(v8395))
  t650 = (0x16 * extract<7:0>(v8395))
  t651 = (0x17 * extract<7:0>(v8395))
  t652 = (0x18 * extract<7:0>(v8395))
  t653 = (0x19 * extract<7:0>(v8395))
  t654 = (0x1a * extract<7:0>(v8395))
  t655 = (0x1b * extract<7:0>(v8395))
  t656 = (0x1c * extract<7:0>(v8395))
  t657 = (0x1d * extract<7:0>(v8395))
  t658 = (0x1e * extract<7:0>(v8395))
  t659 = (0x1f * extract<7:0>(v8395))
  t660 = (0x20 * extract<7:0>(v8395))
  t661 = (0x21 * extract<7:0>(v8395))
  t662 = (0x22 * extract<7:0>(v8395))
  t663 = (0x23 * extract<7:0>(v8395))
  t664 = (0x24 * extract<7:0>(v8395))
  t665 = (0x25 * extract<7:0>(v8395))
  t666 = (0x26 * extract<7:0>(v8395))
  t667 = (0x27 * extract<7:0>(v8395))
  t668 = (0x28 * extract<7:0>(v8395))
  t669 = (0x29 * extract<7:0>(v8395))
  t670 = (0x2a * extract<7:0>(v8395))
  t671 = (0x2b * extract<7:0>(v8395))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022755f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ff5b54: mov rbp, rsp
    rbp = v2770;

    // 0x140ff5b5e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ff5b69: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ff5b72: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ff5b7a: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140ff5b86: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140ff5bd1: mov rcx, r11
    rcx = v2907;

    // 0x140ff5be4: imul rdx, rsi
    rdx = v2921;

    // 0x140ff5c0c: add r13, qword ptr [r12 + 0x100]
    r13 = t1;

    // 0x140ff5c14: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ff5c1d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140ff5c22: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ff5c31: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140ff5c40: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ff5c4c: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140ff5c5b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140ff5c67: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140ff5c73: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140ff5cb1: mov rsi, rdi
    rsi = v3000;

    // 0x140ff5cb4: and rsi, rbx
    rsi = t2;

    // 0x140ff5cbe: lea rax, [rdi + 0x28]
    rax = t3;

    // 0x140ff5cc2: and rax, rbx
    rax = t4;

    // 0x140ff5cc5: mov rdx, rdi
    rdx = v3000;

    // 0x140ff5cc8: shr rdx, 0x26
    rdx = t5;

    // 0x140ff5ccf: mov ecx, edx
    rcx = t6;

    // 0x140ff5cd1: mov r14, rdx
    r14 = v3160;

    // 0x140ff5cd4: adc ecx, 0
    rcx = t7;

    // 0x140ff5cd7: shl rcx, 0x26
    rcx = t8;

    // 0x140ff5cdb: sub rax, r11
    rax = t9;

    // 0x140ff5cde: add rax, rcx
    rax = t10;

    // 0x140ff5d2e: imul rsi, rcx
    rsi = v3297;

    // 0x140ff5d32: lea rax, [rdi + 0x30]
    rax = t11;

    // 0x140ff5d36: and rax, rbx
    rax = t12;

    // 0x140ff5d39: mov r10, rbx
    r10 = v3127;

    // 0x140ff5d40: adc edx, 0
    rdx = t13;

    // 0x140ff5d43: shl rdx, 0x26
    rdx = t14;

    // 0x140ff5d47: sub rax, r11
    rax = t15;

    // 0x140ff5d4a: add rax, rdx
    rax = t16;

    // 0x140ff5d6e: sub rax, rsi
    rax = t17;

    // 0x140ff5d78: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3041;

    // 0x140ff5d7f: sub rcx, rbx
    rcx = t18;

    // 0x140ff5d86: add rcx, rbx
    rcx = v3410;

    // 0x140ff5d8d: lea rax, [rdi + 0x38]
    rax = t19;

    // 0x140ff5d91: and rax, r10
    rax = t20;

    // 0x140ff5d98: mov ecx, r14d
    rcx = t21;

    // 0x140ff5da2: adc ecx, 0
    rcx = t22;

    // 0x140ff5da5: shl rcx, 0x26
    rcx = t23;

    // 0x140ff5da9: sub rax, r11
    rax = t24;

    // 0x140ff5dac: add rax, rcx
    rax = t25;

    // 0x140ff5dc6: lea eax, [rdi + 0x48]
    rax = t26;

    // 0x140ff5dce: and eax, ecx
    rax = t27;

    // 0x140ff5dd0: mov rcx, rdi
    rcx = v3000;

    // 0x140ff5dd3: shr rcx, 0x1e
    rcx = t28;

    // 0x140ff5ddc: setb dl
    rdx = t29;

    // 0x140ff5ddf: add ecx, edx
    rcx = t30;

    // 0x140ff5de1: mov rsi, rcx
    rsi = v3574;

    // 0x140ff5de4: shl rsi, 0x1e
    rsi = t31;

    // 0x140ff5de8: or rax, rsi
    rax = t32;

    // 0x140ff5deb: mov rsi, rdi
    rsi = v3000;

    // 0x140ff5df2: shr rsi, 0x3c
    rsi = t33;

    // 0x140ff5dfc: sete cl
    rcx = t34;

    // 0x140ff5dff: and dl, cl
    rdx = t35;

    // 0x140ff5e01: add dl, sil
    rdx = t36;

    // 0x140ff5e04: movzx ecx, dl
    rcx = t37;

    // 0x140ff5e07: shl rcx, 0x3c
    rcx = t38;

    // 0x140ff5e15: and rax, rdx
    rax = t39;

    // 0x140ff5e18: or rax, rcx
    rax = t40;

    // 0x140ff5e1b: mov rcx, r11
    rcx = v2907;

    // 0x140ff5e1e: sub rcx, rax
    rcx = t41;

    // 0x140ff5e21: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3671;

    // 0x140ff5e26: add rcx, rax
    rcx = t42;

    // 0x140ff5e43: mov rax, qword ptr [rbp - 0x20]
    rax = v2818;

    // 0x140ff5e47: sub rax, rcx
    rax = t43;

    // 0x140ff5e4a: add rdx, rax
    rdx = t44;

    // 0x140ff5e4d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3257;

    // 0x140ff5e51: imul rdx, rsi
    rdx = v3720;

    // 0x140ff5e55: lea rbx, [rdi + 0x40]
    rbx = t45;

    // 0x140ff5e59: and rbx, r10
    rbx = t46;

    // 0x140ff5e63: mov eax, r14d
    rax = t47;

    // 0x140ff5e66: adc eax, 0
    rax = t48;

    // 0x140ff5e69: shl rax, 0x26
    rax = t49;

    // 0x140ff5e6d: sub rbx, rcx
    rbx = t50;

    // 0x140ff5e70: add rbx, rax
    rbx = t51;

    // 0x140ff5e73: lea r14, [rcx + rdx]
    r14 = t52;

    // 0x140ff5e77: sub rbx, rdx
    rbx = t53;

    // 0x140ff5e82: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3095;

    // 0x140ff5eb7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3028;

    // 0x140ff5ebb: mov rcx, rdi
    rcx = v3891;

    // 0x140ff5ecc: mov rax, rcx
    rax = v3895;

    // 0x140ff5ed2: mov rsi, rax
    rsi = v3906;

    // 0x140ff5ef8: add rax, rsi
    rax = v3911;

    // 0x140ff5f0b: lea rcx, [rax + rdi]
    rcx = v3968;

    // 0x140ff5f12: add rdi, rdi
    rdi = v3972;

    // 0x140ff5f15: mov rsi, rcx
    rsi = v3970;

    // 0x140ff5f18: sub rcx, rdi
    rcx = v3970;

    // 0x140ff5f1b: mov rdi, rax
    rdi = v3945;

    // 0x140ff5f3d: mov rdi, rsi
    rdi = v4022;

    // 0x140ff5f6d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3257;

    // 0x140ff5f74: mov rax, r11
    rax = v2907;

    // 0x140ff5f7a: mov rdi, rdx
    rdi = v4122;

    // 0x140ff5f87: imul rax, rcx
    rax = v4142;

    // 0x140ff5fb5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2875;

    // 0x140ff5fb9: imul rsi, r12
    rsi = v4197;

    // 0x140ff5fbd: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2820;

    // 0x140ff5fc4: mov rdx, r11
    rdx = v4213;

    // 0x140ff5fe0: imul r10, r14
    r10 = v4241;

    // 0x140ff6025: imul rcx, r12
    rcx = v4324;

    // 0x140ff6029: sub r13, rcx
    r13 = t54;

    // 0x140ff6035: imul r13, r14
    r13 = v4344;

    // 0x140ff6039: sub r11, r13
    r11 = t55;

    // 0x140ff603c: add r15, r13
    r15 = t56;

    // 0x140ff6043: add r15, r11
    r15 = v4388;

    // 0x140ff6085: imul rdi, r12
    rdi = v4451;

    // 0x140ff60a9: imul rcx, r14
    rcx = v4490;

    // 0x140ff60d8: mov r10, r8
    r10 = v3125;

    // 0x140ff60df: add rdi, rdx
    rdi = v4545;

    // 0x140ff60f3: mov r13, r9
    r13 = v2833;

    // 0x140ff6116: imul rdx, r12
    rdx = v4619;

    // 0x140ff6121: mov rcx, rsi
    rcx = v4410;

    // 0x140ff6144: imul rsi, r14
    rsi = v4653;

    // 0x140ff6168: mov r8, rax
    r8 = v4710;

    // 0x140ff6175: mov r14, qword ptr [rbp - 0x58]
    r14 = v3000;

    // 0x140ff6179: mov rdi, r14
    rdi = v4722;

    // 0x140ff617c: xor rdi, rax
    rdi = t57;

    // 0x140ff617f: imul rdi, rax
    rdi = t58;

    // 0x140ff6183: mov rcx, rdi
    rcx = v4733;

    // 0x140ff6186: shr rcx, 0x3c
    rcx = t59;

    // 0x140ff618a: mov rsi, rdi
    rsi = v4733;

    // 0x140ff618d: shr rsi, 0x20
    rsi = t60;

    // 0x140ff6191: shr rsi, cl
    rsi = t61;

    // 0x140ff6198: add r8, rdx
    r8 = v4762;

    // 0x140ff61a2: xor rsi, rdi
    rsi = t62;

    // 0x140ff61a5: imul rsi, rax
    rsi = t63;

    // 0x140ff61b3: mov rdx, r14
    rdx = v4722;

    // 0x140ff61b6: xor rdx, rax
    rdx = t64;

    // 0x140ff61b9: imul rdx, rax
    rdx = t65;

    // 0x140ff61bd: mov rcx, rdx
    rcx = v4807;

    // 0x140ff61c0: shr rcx, 0x3c
    rcx = t66;

    // 0x140ff61c4: mov r8, rdx
    r8 = v4807;

    // 0x140ff61c7: shr r8, 0x20
    r8 = t67;

    // 0x140ff61cb: shr r8, cl
    r8 = t68;

    // 0x140ff61d8: mov r10, r14
    r10 = v4722;

    // 0x140ff61db: xor r10, rdi
    r10 = t69;

    // 0x140ff61de: imul r10, rdi
    r10 = t70;

    // 0x140ff61e2: mov rcx, r10
    rcx = v4847;

    // 0x140ff61e5: shr rcx, 0x3c
    rcx = t71;

    // 0x140ff61e9: mov r11, r10
    r11 = v4847;

    // 0x140ff61ec: shr r11, 0x20
    r11 = t72;

    // 0x140ff61f0: shr r11, cl
    r11 = t73;

    // 0x140ff61f3: xor r8, rdx
    r8 = t74;

    // 0x140ff61f6: imul r8, rax
    r8 = t75;

    // 0x140ff61fa: xor r11, r10
    r11 = t76;

    // 0x140ff61fd: imul r11, rdi
    r11 = t77;

    // 0x140ff6201: xor r8, rsi
    r8 = t78;

    // 0x140ff6215: add rax, r8
    rax = t79;

    // 0x140ff6218: xor r11, rsi
    r11 = t80;

    // 0x140ff6227: xor rdi, r11
    rdi = t81;

    // 0x140ff622a: setne cl
    rcx = t82;

    // 0x140ff623e: mov r10, r14
    r10 = v4722;

    // 0x140ff6241: xor r10, rdx
    r10 = t83;

    // 0x140ff6244: imul r10, rdx
    r10 = t84;

    // 0x140ff6248: mov rcx, r10
    rcx = v4973;

    // 0x140ff624b: shr rcx, 0x3c
    rcx = t85;

    // 0x140ff624f: mov r11, r10
    r11 = v4973;

    // 0x140ff6252: shr r11, 0x20
    r11 = t86;

    // 0x140ff6256: shr r11, cl
    r11 = t87;

    // 0x140ff6259: xor r11, r10
    r11 = t88;

    // 0x140ff625c: imul r11, rdx
    r11 = t89;

    // 0x140ff6260: xor r11, rsi
    r11 = t90;

    // 0x140ff626f: xor rcx, r11
    rcx = t91;

    // 0x140ff6272: setne dl
    rdx = t92;

    // 0x140ff627e: or rcx, rdi
    rcx = t93;

    // 0x140ff6281: sete dl
    rdx = t94;

    // 0x140ff628e: mov r10, r14
    r10 = v4722;

    // 0x140ff6291: xor r10, rdi
    r10 = t95;

    // 0x140ff6294: imul r10, rdi
    r10 = t96;

    // 0x140ff6298: mov rcx, r10
    rcx = v5076;

    // 0x140ff629b: shr rcx, 0x3c
    rcx = t97;

    // 0x140ff629f: mov r11, r10
    r11 = v5076;

    // 0x140ff62a2: shr r11, 0x20
    r11 = t98;

    // 0x140ff62a6: shr r11, cl
    r11 = t99;

    // 0x140ff62a9: xor r11, r10
    r11 = t100;

    // 0x140ff62ac: imul r11, rdi
    r11 = t101;

    // 0x140ff62b0: xor r11, rsi
    r11 = t102;

    // 0x140ff62c4: setne dil
    rdi = t103;

    // 0x140ff62cf: sete sil
    rsi = t104;

    // 0x140ff62d3: mov r8, rsi
    r8 = v5160;

    // 0x140ff62e0: mov r15, qword ptr [rbp - 0x50]
    r15 = v3028;

    // 0x140ff62e4: mov r10, r15
    r10 = v5166;

    // 0x140ff62e7: xor r10, rdi
    r10 = v5164;

    // 0x140ff62ee: mov rcx, r10
    rcx = v5177;

    // 0x140ff62f5: mov rsi, r10
    rsi = v5177;

    // 0x140ff62ff: and r8d, edx
    r8 = t105;

    // 0x140ff6317: mov r10, r15
    r10 = v5166;

    // 0x140ff631a: xor r10, rdi
    r10 = v5236;

    // 0x140ff6321: mov rcx, r10
    rcx = v5247;

    // 0x140ff6328: mov rdx, r10
    rdx = v5247;

    // 0x140ff6346: mov r10, r15
    r10 = v5166;

    // 0x140ff6349: xor r10, rdi
    r10 = v5294;

    // 0x140ff6350: mov rcx, r10
    rcx = v5305;

    // 0x140ff6357: mov r11, r10
    r11 = v5305;

    // 0x140ff636e: mov rbx, rcx
    rbx = v5336;

    // 0x140ff6396: imul rax, r8
    rax = t106;

    // 0x140ff63ae: sub rdi, rax
    rdi = t107;

    // 0x140ff63b1: imul rdi, rcx
    rdi = v5420;

    // 0x140ff63b5: mov rcx, rbx
    rcx = v5343;

    // 0x140ff63c8: mov r10, r15
    r10 = v5166;

    // 0x140ff63cb: xor r10, rsi
    r10 = v5443;

    // 0x140ff63d2: mov rcx, r10
    rcx = v5454;

    // 0x140ff63d9: mov r11, r10
    r11 = v5454;

    // 0x140ff63ea: mov rsi, r12
    rsi = v4205;

    // 0x140ff640c: mov r11, rcx
    r11 = v5537;

    // 0x140ff641d: mov r10, r15
    r10 = v5166;

    // 0x140ff6420: xor r10, r8
    r10 = v5543;

    // 0x140ff6427: mov rcx, r10
    rcx = v5554;

    // 0x140ff642e: mov rbx, r10
    rbx = v5554;

    // 0x140ff6435: shr rbx, cl
    rbx = v5569;

    // 0x140ff6450: add rdi, rax
    rdi = t108;

    // 0x140ff6453: mov rax, rbx
    rax = v5612;

    // 0x140ff6456: sub rax, rdi
    rax = t109;

    // 0x140ff6463: add r9, rax
    r9 = t110;

    // 0x140ff646a: add r9, rdi
    r9 = v5630;

    // 0x140ff6477: mov rdx, r14
    rdx = v4722;

    // 0x140ff647a: xor rdx, rax
    rdx = t111;

    // 0x140ff647d: imul rdx, rax
    rdx = t112;

    // 0x140ff6481: mov rcx, rdx
    rcx = v5681;

    // 0x140ff6484: shr rcx, 0x3c
    rcx = t113;

    // 0x140ff6488: mov rdi, rdx
    rdi = v5681;

    // 0x140ff648b: shr rdi, 0x20
    rdi = t114;

    // 0x140ff648f: shr rdi, cl
    rdi = t115;

    // 0x140ff6492: xor rdi, rdx
    rdi = t116;

    // 0x140ff649f: mov r10, r14
    r10 = v4722;

    // 0x140ff64a2: xor r10, rsi
    r10 = t117;

    // 0x140ff64a5: imul r10, rsi
    r10 = t118;

    // 0x140ff64a9: mov rcx, r10
    rcx = v5728;

    // 0x140ff64ac: shr rcx, 0x3c
    rcx = t119;

    // 0x140ff64b0: mov rdx, r10
    rdx = v5728;

    // 0x140ff64b3: shr rdx, 0x20
    rdx = t120;

    // 0x140ff64b7: shr rdx, cl
    rdx = t121;

    // 0x140ff64ba: imul rdi, rax
    rdi = t122;

    // 0x140ff64be: xor rdx, r10
    rdx = t123;

    // 0x140ff64c1: imul rdx, rsi
    rdx = t124;

    // 0x140ff64c5: xor rdx, rdi
    rdx = t125;

    // 0x140ff64d2: mov rsi, r14
    rsi = v4722;

    // 0x140ff64d5: xor rsi, rax
    rsi = t126;

    // 0x140ff64d8: imul rsi, rax
    rsi = t127;

    // 0x140ff64dc: mov rcx, rsi
    rcx = v5790;

    // 0x140ff64df: shr rcx, 0x3c
    rcx = t128;

    // 0x140ff64e3: mov r10, rsi
    r10 = v5790;

    // 0x140ff64e6: shr r10, 0x20
    r10 = t129;

    // 0x140ff64ea: shr r10, cl
    r10 = t130;

    // 0x140ff64f7: xor rcx, rdx
    rcx = t131;

    // 0x140ff64fa: xor r10, rsi
    r10 = t132;

    // 0x140ff64fd: imul r10, rax
    r10 = t133;

    // 0x140ff6501: xor r10, rdi
    r10 = t134;

    // 0x140ff650e: xor rax, r10
    rax = t135;

    // 0x140ff6511: or rax, rcx
    rax = t136;

    // 0x140ff651e: mov rsi, r14
    rsi = v4722;

    // 0x140ff6521: xor rsi, rdx
    rsi = t137;

    // 0x140ff6524: imul rsi, rdx
    rsi = t138;

    // 0x140ff6528: mov rcx, rsi
    rcx = v5873;

    // 0x140ff652b: shr rcx, 0x3c
    rcx = t139;

    // 0x140ff652f: mov r10, rsi
    r10 = v5873;

    // 0x140ff6532: shr r10, 0x20
    r10 = t140;

    // 0x140ff6536: shr r10, cl
    r10 = t141;

    // 0x140ff6539: xor r10, rsi
    r10 = t142;

    // 0x140ff653c: imul r10, rdx
    r10 = t143;

    // 0x140ff6540: xor r10, rdi
    r10 = t144;

    // 0x140ff654d: xor rcx, r10
    rcx = t145;

    // 0x140ff6550: mov r8, r13
    r8 = v4591;

    // 0x140ff655d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3257;

    // 0x140ff656e: sub rbx, r9
    rbx = t146;

    // 0x140ff6578: imul rbx, rdx
    rbx = v5955;

    // 0x140ff657c: or rcx, rax
    rcx = t147;

    // 0x140ff6585: sete r12b
    r12 = t148;

    // 0x140ff6589: and r12d, esi
    r12 = t149;

    // 0x140ff6596: xor r14, rdx
    r14 = t150;

    // 0x140ff6599: imul r14, rdx
    r14 = t151;

    // 0x140ff659d: mov rcx, r14
    rcx = v6008;

    // 0x140ff65a0: shr rcx, 0x3c
    rcx = t152;

    // 0x140ff65a4: mov rax, r14
    rax = v6008;

    // 0x140ff65a7: shr rax, 0x20
    rax = t153;

    // 0x140ff65ab: shr rax, cl
    rax = t154;

    // 0x140ff65ae: xor rax, r14
    rax = t155;

    // 0x140ff65b1: imul rax, rdx
    rax = t156;

    // 0x140ff65b5: xor rax, rdi
    rax = t157;

    // 0x140ff65b8: sub rax, r9
    rax = t158;

    // 0x140ff65bb: sub rax, rbx
    rax = t159;

    // 0x140ff65c8: mov rsi, r15
    rsi = v5166;

    // 0x140ff65cb: xor rsi, rdx
    rsi = v6071;

    // 0x140ff65d2: mov rcx, rsi
    rcx = v6082;

    // 0x140ff65d9: mov rdi, rsi
    rdi = v6082;

    // 0x140ff65ed: add r13, rax
    r13 = t160;

    // 0x140ff6601: mov rsi, r15
    rsi = v5166;

    // 0x140ff6604: mov r11, r15
    r11 = v5166;

    // 0x140ff6607: xor rsi, rdx
    rsi = v6132;

    // 0x140ff660e: mov rcx, rsi
    rcx = v6145;

    // 0x140ff6615: mov rax, rsi
    rax = v6145;

    // 0x140ff6626: imul r13, r12
    r13 = t161;

    // 0x140ff662a: mov r15, qword ptr [rbp - 0x38]
    r15 = v3125;

    // 0x140ff6634: lea r14, [rbx + r13]
    r14 = t162;

    // 0x140ff6638: add r14, r9
    r14 = t163;

    // 0x140ff6645: sub r8, r14
    r8 = t164;

    // 0x140ff6673: mov r10, r11
    r10 = v6136;

    // 0x140ff6676: mov rdx, r11
    rdx = v6136;

    // 0x140ff6679: xor r10, rdi
    r10 = v6263;

    // 0x140ff6680: mov rcx, r10
    rcx = v6276;

    // 0x140ff6687: mov r11, r10
    r11 = v6276;

    // 0x140ff66bb: mov r11, rdx
    r11 = v6267;

    // 0x140ff66be: xor r11, r10
    r11 = v6349;

    // 0x140ff66c5: mov rcx, r11
    rcx = v6360;

    // 0x140ff66cc: mov r15, r11
    r15 = v6360;

    // 0x140ff66f7: mov r15, rcx
    r15 = v6421;

    // 0x140ff6704: xor rdx, rdi
    rdx = v6430;

    // 0x140ff670b: mov rcx, rdx
    rcx = v6439;

    // 0x140ff6712: mov r11, rdx
    r11 = v6439;

    // 0x140ff6729: sub r11, r9
    r11 = t165;

    // 0x140ff672c: sub r11, rbx
    r11 = t166;

    // 0x140ff672f: sub r11, r13
    r11 = t167;

    // 0x140ff6732: sub r11, r8
    r11 = v6509;

    // 0x140ff673f: add rax, r11
    rax = t168;

    // 0x140ff6742: add r14, qword ptr [rbp - 0x98]
    r14 = t169;

    // 0x140ff6749: add r14, r8
    r14 = v6535;

    // 0x140ff6756: add rcx, r14
    rcx = t170;

    // 0x140ff6761: add rcx, rax
    rcx = v6553;

    // 0x140ff676b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4591;

    // 0x140ff677b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4292;

    // 0x140ff677f: mov rax, rdx
    rax = v6614;

    // 0x140ff6785: mov r14, qword ptr [rbp - 0x40]
    r14 = v2805;

    // 0x140ff6789: sub r14, rax
    r14 = v6625;

    // 0x140ff678c: imul r14, qword ptr [rbp - 0x28]
    r14 = t171;

    // 0x140ff6791: add r14, rax
    r14 = v6635;

    // 0x140ff6794: or r12, qword ptr [rbp - 0x30]
    r12 = t172;

    // 0x140ff67a4: mov rax, qword ptr [rbp - 0x18]
    rax = v5583;

    // 0x140ff67a8: or rax, qword ptr [rbp - 0x20]
    rax = v5400;

    // 0x140ff67b0: sub rdx, r14
    rdx = t173;

    // 0x140ff67b3: imul rdx, rax
    rdx = v6698;

    // 0x140ff67c4: sub rax, r14
    rax = t174;

    // 0x140ff67c7: sub rax, rdx
    rax = t175;

    // 0x140ff67d4: add rsi, rax
    rsi = t176;

    // 0x140ff67e1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3002;

    // 0x140ff67e8: mov rax, rbx
    rax = v6747;

    // 0x140ff67eb: and rax, rdi
    rax = t177;

    // 0x140ff67ee: add rax, rax
    rax = t178;

    // 0x140ff67f1: lea rcx, [rbx + rdi]
    rcx = t179;

    // 0x140ff67f5: mov r10, rcx
    r10 = v6766;

    // 0x140ff67f8: sub rcx, rax
    rcx = t180;

    // 0x140ff67fb: imul rsi, r12
    rsi = t181;

    // 0x140ff67ff: lea rax, [r14 + rdx]
    rax = t182;

    // 0x140ff6803: add rax, rsi
    rax = t183;

    // 0x140ff6806: mov r9, r15
    r9 = v6468;

    // 0x140ff6809: or r9, qword ptr [rbp - 0x10]
    r9 = v6220;

    // 0x140ff6817: and r10, r11
    r10 = t184;

    // 0x140ff681a: mov r8, rbx
    r8 = v6747;

    // 0x140ff681d: shr r8, 0x26
    r8 = t185;

    // 0x140ff6821: shr rbx, 0x25
    rbx = t186;

    // 0x140ff6825: and ebx, 0x11d7ae4
    rbx = t187;

    // 0x140ff682b: mov r15, rbx
    r15 = v6827;

    // 0x140ff682e: and rcx, r11
    rcx = t188;

    // 0x140ff6836: seta bl
    rbx = t189;

    // 0x140ff6839: or ebx, r15d
    rbx = t190;

    // 0x140ff683f: adc r8d, 0
    r8 = t191;

    // 0x140ff6843: sub r8d, ebx
    r8 = t192;

    // 0x140ff6846: sub rcx, r14
    rcx = t193;

    // 0x140ff6849: add r8d, 0x28ebd72
    r8 = t194;

    // 0x140ff6850: shl r8, 0x26
    r8 = t195;

    // 0x140ff6854: add rcx, r8
    rcx = t196;

    // 0x140ff6857: sub rcx, rdx
    rcx = t197;

    // 0x140ff685a: sub rcx, rsi
    rcx = t198;

    // 0x140ff6861: add rcx, rax
    rcx = v6784;

    // 0x140ff6871: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3054;

    // 0x140ff6875: sub rax, rdi
    rax = t199;

    // 0x140ff6882: add rdx, rax
    rdx = t200;

    // 0x140ff688c: imul rdx, r12
    rdx = t201;

    // 0x140ff6890: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2987;

    // 0x140ff6894: sub rsi, rdi
    rsi = t202;

    // 0x140ff6897: sub rsi, rdx
    rsi = t203;

    // 0x140ff68a2: add rsi, rdx
    rsi = v6994;

    // 0x140ff68a5: add rsi, rdi
    rsi = t204;

    // 0x140ff68ac: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5519;

    // 0x140ff68bf: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3000;

    // 0x140ff68c3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4277;

    // 0x140ff68ca: sub rsi, rdi
    rsi = t205;

    // 0x140ff68cd: mov dl, byte ptr [rbp - 1]
    rdx = t206;

    // 0x140ff68d9: setne bl
    rbx = t207;

    // 0x140ff68dc: or bl, dl
    rbx = t207;

    // 0x140ff68de: and bl, al
    rbx = t208;

    // 0x140ff68e0: mov rdx, r12
    rdx = v6647;

    // 0x140ff68e3: or rdx, r9
    rdx = v7115;

    // 0x140ff68e9: or rdx, rax
    rdx = v7117;

    // 0x140ff68ec: imul rdx, rsi
    rdx = t209;

    // 0x140ff68f0: add rdx, rdi
    rdx = t210;

    // 0x140ff68f3: mov r12, qword ptr [rbp - 0x60]
    r12 = v4292;

    // 0x140ff68fa: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3067;

    // 0x140ff68fe: or eax, esi
    rax = t211;

    // 0x140ff6900: lea r8d, [r12 + rsi]
    r8 = t212;

    // 0x140ff6904: mov edi, r8d
    rdi = t212;

    // 0x140ff6907: sub r8d, eax
    r8 = t213;

    // 0x140ff6914: and edi, eax
    rdi = t214;

    // 0x140ff6916: and r8d, eax
    r8 = t215;

    // 0x140ff691f: mov rax, rsi
    rax = v7149;

    // 0x140ff6922: mov r13, rsi
    r13 = v7149;

    // 0x140ff6925: shr rax, 0x1e
    rax = t216;

    // 0x140ff6929: mov r9, r12
    r9 = v7145;

    // 0x140ff692c: mov r14, r12
    r14 = v7145;

    // 0x140ff6939: lea r10d, [r9 + rax]
    r10 = t217;

    // 0x140ff693d: or r9d, eax
    r9 = t218;

    // 0x140ff6944: seta sil
    rsi = t219;

    // 0x140ff694d: seta bl
    rbx = t220;

    // 0x140ff6950: add r10d, esi
    r10 = t221;

    // 0x140ff6953: mov edi, r10d
    rdi = t221;

    // 0x140ff6956: and edi, r11d
    rdi = t222;

    // 0x140ff6959: sub r10d, r9d
    r10 = t223;

    // 0x140ff695c: sub r10d, ebx
    r10 = t224;

    // 0x140ff695f: and r11d, r10d
    r11 = t225;

    // 0x140ff6962: shl r10, 0x1e
    r10 = t226;

    // 0x140ff6966: or r8, r10
    r8 = t227;

    // 0x140ff696d: mov r10, r13
    r10 = v7204;

    // 0x140ff6970: shr r10, 0x3c
    r10 = t228;

    // 0x140ff6977: or r12b, r10b
    r12 = t229;

    // 0x140ff698f: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4570;

    // 0x140ff6996: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4766;

    // 0x140ff69a2: add eax, esi
    rax = t230;

    // 0x140ff69a9: sete al
    rax = t231;

    // 0x140ff69ac: and sil, al
    rsi = t232;

    // 0x140ff69af: or sil, byte ptr [rbp - 0x48]
    rsi = t233;

    // 0x140ff69b6: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x140ff69bd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6576;

    // 0x140ff69cd: mov rax, qword ptr [rbp - 0x68]
    rax = v7039;

    // 0x140ff69d6: seta al
    rax = t234;

    // 0x140ff69de: add r9d, ebx
    r9 = t235;

    // 0x140ff69e1: neg r9d
    r9 = t236;

    // 0x140ff69eb: sete cl
    rcx = t237;

    // 0x140ff69ee: add r14b, r10b
    r14 = t229;

    // 0x140ff69f1: add r14b, sil
    r14 = t238;

    // 0x140ff69f4: and bl, cl
    rbx = t239;

    // 0x140ff69f6: or bl, al
    rbx = t240;

    // 0x140ff69f8: add bl, byte ptr [rbp - 1]
    rbx = t241;

    // 0x140ff69fb: sub r14b, bl
    r14 = t242;

    // 0x140ff6a08: and r8, rax
    r8 = t243;

    // 0x140ff6a0b: movzx eax, r14b
    rax = t244;

    // 0x140ff6a0f: shl rax, 0x3c
    rax = t245;

    // 0x140ff6a13: or r8, rax
    r8 = t246;

    // 0x140ff6a16: mov r10, qword ptr [rbp - 0x60]
    r10 = v4292;

    // 0x140ff6a1a: mov rax, r10
    rax = v7587;

    // 0x140ff6a1d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3067;

    // 0x140ff6a21: or rax, rdi
    rax = t247;

    // 0x140ff6a24: lea rcx, [r10 + rdi]
    rcx = t248;

    // 0x140ff6a28: mov rdx, rcx
    rdx = v7600;

    // 0x140ff6a2b: sub rcx, rax
    rcx = t249;

    // 0x140ff6a2e: mov rax, r10
    rax = v7587;

    // 0x140ff6a3e: and rdx, r9
    rdx = t250;

    // 0x140ff6a45: shr rdi, 0x25
    rdi = t251;

    // 0x140ff6a4c: or esi, edi
    rsi = t252;

    // 0x140ff6a51: adc r10d, edi
    r10 = t253;

    // 0x140ff6a54: and rcx, r9
    rcx = t254;

    // 0x140ff6a5a: sbb r10d, esi
    r10 = t255;

    // 0x140ff6a5d: shl r10, 0x25
    r10 = t256;

    // 0x140ff6a61: or r10, rcx
    r10 = t257;

    // 0x140ff6a64: sub r10, r8
    r10 = t258;

    // 0x140ff6a67: mov r9, qword ptr [rbp - 0x40]
    r9 = v6680;

    // 0x140ff6a6b: imul r10, r9
    r10 = v7709;

    // 0x140ff6a6f: add r10, r8
    r10 = t259;

    // 0x140ff6a72: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3000;

    // 0x140ff6a76: mov rax, rdi
    rax = v7731;

    // 0x140ff6a79: sub rax, r10
    rax = t260;

    // 0x140ff6a7c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6647;

    // 0x140ff6a83: imul rax, r8
    rax = t261;

    // 0x140ff6a87: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3015;

    // 0x140ff6a8e: sub rcx, r10
    rcx = t262;

    // 0x140ff6a91: add r10, rax
    r10 = t263;

    // 0x140ff6a94: sub rcx, rax
    rcx = t264;

    // 0x140ff6a97: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6794;

    // 0x140ff6a9f: add rcx, r10
    rcx = v7759;

    // 0x140ff6aaa: mov rax, qword ptr [rbp - 0x78]
    rax = v3095;

    // 0x140ff6aae: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4122;

    // 0x140ff6ab5: sub rcx, rax
    rcx = v7802;

    // 0x140ff6ab8: imul rcx, r9
    rcx = v7804;

    // 0x140ff6abc: mov rsi, rcx
    rsi = v7812;

    // 0x140ff6abf: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3371;

    // 0x140ff6ac6: sub rdx, rax
    rdx = v7818;

    // 0x140ff6ac9: add rax, rcx
    rax = v7812;

    // 0x140ff6acc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3028;

    // 0x140ff6ad3: imul rcx, r8
    rcx = t265;

    // 0x140ff6ad7: sub rdx, rcx
    rdx = t266;

    // 0x140ff6ada: sub rdx, rsi
    rdx = t267;

    // 0x140ff6add: add rcx, rax
    rcx = t268;

    // 0x140ff6ae4: add rcx, rdx
    rcx = v7866;

    // 0x140ff6ae7: mov rdx, rcx
    rdx = v7878;

    // 0x140ff6aea: lea rax, [rdi + 0x90]
    rax = t269;

    // 0x140ff6afb: and rax, rcx
    rax = t270;

    // 0x140ff6b05: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3178;

    // 0x140ff6b0c: adc ecx, 0
    rcx = t271;

    // 0x140ff6b17: shl rcx, 0x26
    rcx = t272;

    // 0x140ff6b1b: or rcx, rax
    rcx = t273;

    // 0x140ff6b1e: mov rax, rcx
    rax = v7936;

    // 0x140ff6b21: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3041;

    // 0x140ff6b28: sub rax, rdx
    rax = t274;

    // 0x140ff6b2f: add rax, rdx
    rax = v7945;

    // 0x140ff6b3a: mov rax, qword ptr [rbp - 0xf8]
    rax = v5036;

    // 0x140ff6b41: or rax, qword ptr [rbp - 0xe0]
    rax = t275;

    // 0x140ff6b48: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4949;

    // 0x140ff6b4f: or rsi, rax
    rsi = t276;

    // 0x140ff6b52: or rsi, r9
    rsi = t277;

    // 0x140ff6b55: mov rax, qword ptr [rbp - 0x148]
    rax = v3080;

    // 0x140ff6b5c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4410;

    // 0x140ff6b63: sub rdx, rax
    rdx = t278;

    // 0x140ff6b66: imul rsi, rdx
    rsi = t279;

    // 0x140ff6b6a: add rsi, rax
    rsi = t280;

    // 0x140ff6b6d: mov rax, rdi
    rax = v7731;

    // 0x140ff6b70: sub rax, rsi
    rax = t281;

    // 0x140ff6b73: imul rax, r8
    rax = t282;

    // 0x140ff6b77: sub rcx, rsi
    rcx = t283;

    // 0x140ff6b7a: sub rcx, rax
    rcx = t284;

    // 0x140ff6b81: add rax, rsi
    rax = t285;

    // 0x140ff6b84: add rax, rcx
    rax = v8061;

    // 0x140ff6b8f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4898;

    // 0x140ff6b96: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5612;

    // 0x140ff6b9d: sub rdx, rcx
    rdx = t286;

    // 0x140ff6baa: add rax, rdx
    rax = t287;

    // 0x140ff6bad: add rcx, qword ptr [rbp - 0x98]
    rcx = t288;

    // 0x140ff6bb4: mov rdx, rcx
    rdx = v8110;

    // 0x140ff6bc1: add rcx, rdx
    rcx = t289;

    // 0x140ff6bc4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5583;

    // 0x140ff6bcc: add rcx, rax
    rcx = v8122;

    // 0x140ff6be1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5207;

    // 0x140ff6be5: imul rax, rcx
    rax = t290;

    // 0x140ff6bf3: imul rdx, rcx
    rdx = t291;

    // 0x140ff6c01: add rcx, rdx
    rcx = t292;

    // 0x140ff6c04: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8171;

    // 0x140ff6c09: sub rdx, rcx
    rdx = t293;

    // 0x140ff6c16: add rsi, rdx
    rsi = t294;

    // 0x140ff6c1d: sub rdx, rsi
    rdx = v8183;

    // 0x140ff6c2a: add rdi, rdx
    rdi = t295;

    // 0x140ff6c2d: imul rdi, r8
    rdi = t296;

    // 0x140ff6c31: sub rdx, rdi
    rdx = t297;

    // 0x140ff6c3e: add r8, rdx
    r8 = t298;

    // 0x140ff6c46: sub rdx, r8
    rdx = v8227;

    // 0x140ff6c53: add r9, rdx
    r9 = t299;

    // 0x140ff6c5b: add rax, qword ptr [rbp - 0x70]
    rax = t300;

    // 0x140ff6c5f: add rax, rcx
    rax = t301;

    // 0x140ff6c62: add rax, rsi
    rax = v8279;

    // 0x140ff6c65: add rax, rdi
    rax = t302;

    // 0x140ff6c68: add rax, r8
    rax = v8295;

    // 0x140ff6c6b: add rax, r9
    rax = v8303;

    // 0x140ff6c78: add rcx, rax
    rcx = t303;

    // 0x140ff6c7b: add rcx, r11
    rcx = t304;

    // 0x140ff6c85: pop rbp
    rbp = v2057;

    // 0x1404236a9: mov rsp, r12
    rsp = v7435;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6946;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7461;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7137;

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
    r9 = v7781;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7886;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7959;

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
    rdx = v8069;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404236b9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x1403fdde6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140227570: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140227581: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ff5b53: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ff5b62: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0x46;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0x8b;
    *(uint8_t*)0x7fff001fed9b = 0x1e;
    *(uint8_t*)0x7fff001fed9a = 0x2c;
    *(uint8_t*)0x7fff001fed99 = 0x28;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x140ff5b6e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t389;
    *(uint8_t*)0x7fff001fedf6 = t390;
    *(uint8_t*)0x7fff001fedf5 = t391;
    *(uint8_t*)0x7fff001fedf4 = t392;
    *(uint8_t*)0x7fff001fedf3 = t393;
    *(uint8_t*)0x7fff001fedf2 = t394;
    *(uint8_t*)0x7fff001fedf1 = t395;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140ff5b82: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x140ff5ba5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x51e9492532b9c827;

    // 0x140ff5bb8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x51e9492532b9c828;

    // 0x140ff5bbf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x140ff5bc6: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x140ff5c05: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2952;

    // 0x140ff5c19: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t396;
    *(uint8_t*)0x7fff001fedce = t397;
    *(uint8_t*)0x7fff001fedcd = t398;
    *(uint8_t*)0x7fff001fedcc = t399;
    *(uint8_t*)0x7fff001fedcb = t400;
    *(uint8_t*)0x7fff001fedca = t401;
    *(uint8_t*)0x7fff001fedc9 = t402;
    *(uint64_t*)0x7fff001fedc8 = v2987;

    // 0x140ff5c2a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t403;
    *(uint8_t*)0x7fff001fed0e = t404;
    *(uint8_t*)0x7fff001fed0d = t405;
    *(uint8_t*)0x7fff001fed0c = t406;
    *(uint8_t*)0x7fff001fed0b = t407;
    *(uint8_t*)0x7fff001fed0a = t408;
    *(uint8_t*)0x7fff001fed09 = t409;
    *(uint64_t*)0x7fff001fed08 = v3002;

    // 0x140ff5c39: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t410;
    *(uint8_t*)0x7fff001fecf6 = t411;
    *(uint8_t*)0x7fff001fecf5 = t412;
    *(uint8_t*)0x7fff001fecf4 = t413;
    *(uint8_t*)0x7fff001fecf3 = t414;
    *(uint8_t*)0x7fff001fecf2 = t415;
    *(uint8_t*)0x7fff001fecf1 = t416;
    *(uint64_t*)0x7fff001fecf0 = v3015;

    // 0x140ff5c48: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3028;

    // 0x140ff5c54: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t417;
    *(uint8_t*)0x7fff001feda6 = t418;
    *(uint8_t*)0x7fff001feda5 = t419;
    *(uint8_t*)0x7fff001feda4 = t420;
    *(uint8_t*)0x7fff001feda3 = t421;
    *(uint8_t*)0x7fff001feda2 = t422;
    *(uint8_t*)0x7fff001feda1 = t423;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x140ff5c63: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t424;
    *(uint8_t*)0x7fff001fedee = t425;
    *(uint8_t*)0x7fff001feded = t426;
    *(uint8_t*)0x7fff001fedec = t427;
    *(uint8_t*)0x7fff001fedeb = t428;
    *(uint8_t*)0x7fff001fedea = t429;
    *(uint8_t*)0x7fff001fede9 = t430;
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x140ff5c6f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t431;
    *(uint8_t*)0x7fff001fedb6 = t432;
    *(uint8_t*)0x7fff001fedb5 = t433;
    *(uint8_t*)0x7fff001fedb4 = t434;
    *(uint8_t*)0x7fff001fedb3 = t435;
    *(uint8_t*)0x7fff001fedb2 = t436;
    *(uint8_t*)0x7fff001fedb1 = t437;
    *(uint64_t*)0x7fff001fedb0 = v3067;

    // 0x140ff5c7b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t438;
    *(uint8_t*)0x7fff001fecee = t439;
    *(uint8_t*)0x7fff001feced = t440;
    *(uint8_t*)0x7fff001fecec = t441;
    *(uint8_t*)0x7fff001feceb = t442;
    *(uint8_t*)0x7fff001fecea = t443;
    *(uint8_t*)0x7fff001fece9 = t444;
    *(uint64_t*)0x7fff001fece8 = v3080;

    // 0x140ff5c8f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x140ff5ca0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc1c1eb828a4ba6f4;

    // 0x140ff5cb7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t445;
    *(uint8_t*)0x7fff001fedae = t446;
    *(uint8_t*)0x7fff001fedad = t447;
    *(uint8_t*)0x7fff001fedac = t448;
    *(uint8_t*)0x7fff001fedab = t449;
    *(uint8_t*)0x7fff001fedaa = t450;
    *(uint8_t*)0x7fff001feda9 = t451;
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x140ff5ccc: cmp rax, rsi
    *(bytes<0>*)<sym> = t452;

    // 0x140ff5ccf: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x140ff5cd4: adc ecx, 0
    *(bytes<0>*)<sym> = t454;

    // 0x140ff5d04: cmp r9, rax
    *(bytes<0>*)<sym> = 0x30ddf691a249fd04;

    // 0x140ff5d0a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x140ff5d3c: cmp rax, 0x30
    *(bytes<0>*)<sym> = t455;

    // 0x140ff5d40: adc edx, 0
    *(bytes<0>*)<sym> = t456;

    // 0x140ff5d67: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x41;
    *(uint8_t*)0x7fff001fecfe = 0x75;
    *(uint8_t*)0x7fff001fecfd = 0x18;
    *(uint8_t*)0x7fff001fecfc = 0xa9;
    *(uint8_t*)0x7fff001fecfb = 0x12;
    *(uint8_t*)0x7fff001fecfa = 0xc2;
    *(uint8_t*)0x7fff001fecf9 = 0xa4;
    *(uint64_t*)0x7fff001fecf8 = v3371;

    // 0x140ff5d89: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff02f = t457;
    *(uint8_t*)0x7fff001ff02e = t458;
    *(uint8_t*)0x7fff001ff02d = t459;
    *(uint8_t*)0x7fff001ff02c = t460;
    *(uint8_t*)0x7fff001ff02b = t461;
    *(uint8_t*)0x7fff001ff02a = t462;
    *(uint8_t*)0x7fff001ff029 = t463;
    *(uint64_t*)0x7fff001ff028 = v3424;

    // 0x140ff5d94: cmp rax, 0x38
    *(bytes<0>*)<sym> = t464;

    // 0x140ff5d98: mov ecx, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x140ff5d9b: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t466;
    *(uint8_t*)0x7fff001fed06 = t467;
    *(uint8_t*)0x7fff001fed05 = t468;
    *(uint8_t*)0x7fff001fed04 = t469;
    *(uint8_t*)0x7fff001fed03 = t470;
    *(uint8_t*)0x7fff001fed02 = t471;
    *(uint8_t*)0x7fff001fed01 = t472;
    *(uint64_t*)0x7fff001fed00 = v3178;

    // 0x140ff5da2: adc ecx, 0
    *(bytes<0>*)<sym> = t473;

    // 0x140ff5dc2: mov dword ptr [rax + r11], ecx
    *(uint8_t*)0x7fff001fece3 = 0xf0;
    *(uint8_t*)0x7fff001fece2 = 0xb1;
    *(uint8_t*)0x7fff001fece1 = 0x5c;
    *(uint8_t*)0x7fff001fece0 = 0x3a;
    *(uint32_t*)0x7fff001fece0 = 0xf0b15c3a;

    // 0x140ff5dc6: lea eax, [rdi + 0x48]
    *(bytes<0>*)<sym> = t474;

    // 0x140ff5dce: and eax, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x140ff5dd9: cmp eax, 0x48
    *(bytes<0>*)<sym> = t476;

    // 0x140ff5ddf: add ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x140ff5dee: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t478;
    *(uint8_t*)0x7fff001fedde = t479;
    *(uint8_t*)0x7fff001feddd = t480;
    *(uint8_t*)0x7fff001feddc = t481;
    *(uint8_t*)0x7fff001feddb = t482;
    *(uint8_t*)0x7fff001fedda = t483;
    *(uint8_t*)0x7fff001fedd9 = t484;
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x140ff5df6: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t485;

    // 0x140ff5e04: movzx ecx, dl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x140ff5e5c: cmp rbx, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t488;

    // 0x140ff5e63: mov eax, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x140ff5e66: adc eax, 0
    *(bytes<0>*)<sym> = t489;

    // 0x140ff5e90: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140ff5efd: mov dword ptr [rbx + r14], r12d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x10;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x1000;

    // 0x140ff5f49: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ff5f51: cmp rdi, 0x7a982c1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ff5f7d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0xa;
    *(uint8_t*)0x7fff001fed1d = 0x4b;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xa9;
    *(uint8_t*)0x7fff001fed1a = 0x82;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v4122;

    // 0x140ff5feb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xf0;
    *(uint8_t*)0x7fff001fed4a = 0xb1;
    *(uint8_t*)0x7fff001fed49 = 0x5c;
    *(uint64_t*)0x7fff001fed48 = v4277;

    // 0x140ff6000: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xf0;
    *(uint8_t*)0x7fff001fedd2 = 0xb1;
    *(uint8_t*)0x7fff001fedd1 = 0x5c;
    *(uint64_t*)0x7fff001fedd0 = v4292;

    // 0x140ff6054: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4410;

    // 0x140ff60db: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3125;

    // 0x140ff60e2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x62;
    *(uint8_t*)0x7fff001fed46 = 0xbd;
    *(uint8_t*)0x7fff001fed45 = 0xf4;
    *(uint8_t*)0x7fff001fed44 = 0x31;
    *(uint8_t*)0x7fff001fed43 = 0xa8;
    *(uint8_t*)0x7fff001fed42 = 0x76;
    *(uint8_t*)0x7fff001fed41 = 0xf8;
    *(uint64_t*)0x7fff001fed40 = v4570;

    // 0x140ff619b: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4766;

    // 0x140ff6204: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t490;
    *(uint8_t*)0x7fff001fed2e = t491;
    *(uint8_t*)0x7fff001fed2d = t492;
    *(uint8_t*)0x7fff001fed2c = t493;
    *(uint8_t*)0x7fff001fed2b = t494;
    *(uint8_t*)0x7fff001fed2a = t495;
    *(uint8_t*)0x7fff001fed29 = t496;
    *(uint64_t*)0x7fff001fed28 = v4898;

    // 0x140ff622d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4949;

    // 0x140ff6275: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5036;

    // 0x140ff62c1: cmp r11, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x140ff62c8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5147;

    // 0x140ff62ff: and r8d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140ff6302: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t499;
    *(uint8_t*)0x7fff001fee0e = t500;
    *(uint8_t*)0x7fff001fee0d = t501;
    *(uint8_t*)0x7fff001fee0c = t502;
    *(uint8_t*)0x7fff001fee0b = t503;
    *(uint8_t*)0x7fff001fee0a = t504;
    *(uint8_t*)0x7fff001fee09 = t505;
    *(uint64_t*)0x7fff001fee08 = v5207;

    // 0x140ff6371: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe1;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0x1a;
    *(uint8_t*)0x7fff001fed74 = 0xb2;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0x28;
    *(uint64_t*)0x7fff001fed70 = v5336;

    // 0x140ff638f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0xeb;
    *(uint8_t*)0x7fff001fed6d = 0xac;
    *(uint8_t*)0x7fff001fed6c = 0xfd;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0xc8;
    *(uint64_t*)0x7fff001fed68 = v5376;

    // 0x140ff63a0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5400;

    // 0x140ff6402: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xa1;
    *(uint8_t*)0x7fff001fed7e = 0x68;
    *(uint8_t*)0x7fff001fed7d = 0xf0;
    *(uint8_t*)0x7fff001fed7c = 0x3a;
    *(uint8_t*)0x7fff001fed7b = 0xa1;
    *(uint8_t*)0x7fff001fed7a = 0xc7;
    *(uint8_t*)0x7fff001fed79 = 0x8e;
    *(uint64_t*)0x7fff001fed78 = v5519;

    // 0x140ff643b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5583;

    // 0x140ff6449: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xc6;
    *(uint8_t*)0x7fff001fed66 = 0xe6;
    *(uint8_t*)0x7fff001fed65 = 0x61;
    *(uint8_t*)0x7fff001fed64 = 0xd8;
    *(uint8_t*)0x7fff001fed63 = 0xde;
    *(uint8_t*)0x7fff001fed62 = 0x5e;
    *(uint8_t*)0x7fff001fed61 = 0x35;
    *(uint64_t*)0x7fff001fed60 = v5612;

    // 0x140ff6553: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x9c;
    *(uint8_t*)0x7fff001fed96 = 0x27;
    *(uint8_t*)0x7fff001fed95 = 0xeb;
    *(uint8_t*)0x7fff001fed94 = 0xc8;
    *(uint8_t*)0x7fff001fed93 = 0x17;
    *(uint8_t*)0x7fff001fed92 = 0x5b;
    *(uint8_t*)0x7fff001fed91 = 0x1e;
    *(uint64_t*)0x7fff001fed90 = v4591;

    // 0x140ff6574: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5963;

    // 0x140ff6589: and r12d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x140ff664b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6220;

    // 0x140ff6662: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xdb265d20171c1ddc;

    // 0x140ff66aa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xef6f55d4035269b5;

    // 0x140ff66ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x946d7496c5134cb1;

    // 0x140ff675d: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6468;

    // 0x140ff6764: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t507;
    *(uint8_t*)0x7fff001fed86 = t508;
    *(uint8_t*)0x7fff001fed85 = t509;
    *(uint8_t*)0x7fff001fed84 = t510;
    *(uint8_t*)0x7fff001fed83 = t511;
    *(uint8_t*)0x7fff001fed82 = t512;
    *(uint8_t*)0x7fff001fed81 = t513;
    *(uint64_t*)0x7fff001fed80 = v6576;

    // 0x140ff67ac: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6680;

    // 0x140ff6825: and ebx, 0x11d7ae4
    *(bytes<0>*)<sym> = t514;

    // 0x140ff6833: cmp rcx, r10
    *(bytes<0>*)<sym> = t515;

    // 0x140ff6839: or ebx, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x140ff683c: cmp r10, rdi
    *(bytes<0>*)<sym> = t517;

    // 0x140ff683f: adc r8d, 0
    *(bytes<0>*)<sym> = t518;

    // 0x140ff6843: sub r8d, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x140ff6849: add r8d, 0x28ebd72
    *(bytes<0>*)<sym> = t520;

    // 0x140ff6885: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t521;
    *(uint8_t*)0x7fff001fed8e = t522;
    *(uint8_t*)0x7fff001fed8d = t523;
    *(uint8_t*)0x7fff001fed8c = t524;
    *(uint8_t*)0x7fff001fed8b = t525;
    *(uint8_t*)0x7fff001fed8a = t526;
    *(uint8_t*)0x7fff001fed89 = t527;
    *(uint64_t*)0x7fff001fed88 = v6647;

    // 0x140ff689e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6794;

    // 0x140ff68a8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t528;
    *(uint8_t*)0x7fff001fedce = t529;
    *(uint8_t*)0x7fff001fedcd = t530;
    *(uint8_t*)0x7fff001fedcc = t531;
    *(uint8_t*)0x7fff001fedcb = t532;
    *(uint8_t*)0x7fff001fedca = t533;
    *(uint8_t*)0x7fff001fedc9 = t534;
    *(uint64_t*)0x7fff001fedc8 = v7039;

    // 0x140ff68fe: or eax, esi
    *(bytes<0>*)<sym> = t535;

    // 0x140ff6900: lea r8d, [r12 + rsi]
    *(bytes<0>*)<sym> = t536;

    // 0x140ff6907: sub r8d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x140ff6914: and edi, eax
    *(bytes<0>*)<sym> = t538;

    // 0x140ff6916: and r8d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x140ff6939: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t540;

    // 0x140ff693d: or r9d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140ff6942: cmp ebx, edi
    *(bytes<0>*)<sym> = t542;

    // 0x140ff694a: cmp r8d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x140ff6950: add r10d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x140ff6956: and edi, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x140ff6959: sub r10d, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140ff695c: sub r10d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x140ff695f: and r11d, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x140ff697a: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t549;
    *(uint8_t*)0x7fff001fee2f = t549;

    // 0x140ff697e: cmp r15d, edi
    *(bytes<0>*)<sym> = t550;

    // 0x140ff699d: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7382;

    // 0x140ff69a2: add eax, esi
    *(bytes<0>*)<sym> = t551;

    // 0x140ff69a4: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t552;

    // 0x140ff69b3: cmp r11d, edi
    *(bytes<0>*)<sym> = t553;

    // 0x140ff69c4: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v7437;

    // 0x140ff69c8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v6946;

    // 0x140ff69d1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v7461;

    // 0x140ff69d9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t575;
    *(uint8_t*)0x7fff001fee96 = t576;
    *(uint8_t*)0x7fff001fee95 = t577;
    *(uint8_t*)0x7fff001fee94 = t578;
    *(uint8_t*)0x7fff001fee93 = t579;
    *(uint8_t*)0x7fff001fee92 = t580;
    *(uint8_t*)0x7fff001fee91 = t581;
    *(uint64_t*)0x7fff001fee90 = v7137;

    // 0x140ff69de: add r9d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x140ff69e1: neg r9d
    *(bytes<0>*)<sym> = t583;

    // 0x140ff69e4: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t584;

    // 0x140ff6a0b: movzx eax, r14b
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x140ff6a4c: or esi, edi
    *(bytes<0>*)<sym> = t587;

    // 0x140ff6a4e: cmp rdx, rax
    *(bytes<0>*)<sym> = t588;

    // 0x140ff6a51: adc r10d, edi
    *(bytes<0>*)<sym> = t589;

    // 0x140ff6a57: cmp rdx, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x140ff6a5a: sbb r10d, esi
    *(bytes<0>*)<sym> = t591;

    // 0x140ff6aa2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v7781;

    // 0x140ff6afe: cmp rax, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t599;

    // 0x140ff6b0c: adc ecx, 0
    *(bytes<0>*)<sym> = t600;

    // 0x140ff6b0f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v7886;

    // 0x140ff6b32: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t608;
    *(uint8_t*)0x7fff001fef66 = t609;
    *(uint8_t*)0x7fff001fef65 = t610;
    *(uint8_t*)0x7fff001fef64 = t611;
    *(uint8_t*)0x7fff001fef63 = t612;
    *(uint8_t*)0x7fff001fef62 = t613;
    *(uint8_t*)0x7fff001fef61 = t614;
    *(uint64_t*)0x7fff001fef60 = v7959;

    // 0x140ff6b87: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t615;
    *(uint8_t*)0x7fff001fefb6 = t616;
    *(uint8_t*)0x7fff001fefb5 = t617;
    *(uint8_t*)0x7fff001fefb4 = t618;
    *(uint8_t*)0x7fff001fefb3 = t619;
    *(uint8_t*)0x7fff001fefb2 = t620;
    *(uint8_t*)0x7fff001fefb1 = t621;
    *(uint64_t*)0x7fff001fefb0 = v8069;

    // 0x140ff6bcf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v8136;

    // 0x1404236ac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1404236b1;

    // 0x1404236b9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1404236bd;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;
```
